"""Refresh the offline model data in viewer.html from the standalone URDFs."""

import argparse
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "viewer.html"


def vector(value):
    return [float(n) for n in value.split()]


def frame(node):
    origin = node.find("origin")
    attrs = origin.attrib if origin is not None else {}
    return [vector(attrs.get(key, "0 0 0")) for key in ("xyz", "rpy")]


def shape(node):
    geom, = node.find("geometry")
    if geom.tag == "box":
        size = vector(geom.attrib["size"])
    elif geom.tag == "sphere":
        size = [float(geom.attrib["radius"])]
    elif geom.tag == "cylinder":
        size = [float(geom.attrib[k]) for k in ("radius", "length")]
    else:
        raise ValueError(f"Unexpected {geom.tag} in a standalone model")
    color = node.find("material/color")
    rgb = vector(color.attrib["rgba"])[:3] if color is not None else None
    return [*frame(node), geom.tag, size, rgb]


def extract(path):
    robot = ET.parse(path).getroot()
    parts = {}
    for link in robot.findall("link"):
        parts[link.attrib["name"]] = {
            k: [shape(item) for item in link.findall(k)] for k in ("visual", "collision")
        }
    dof = 0
    for joint in robot.findall("joint"):
        child = joint.find("child").attrib["link"]
        parent = joint.find("parent").attrib["link"]
        parts[child].update(parent=parent, frame=frame(joint))
        if joint.attrib["type"] == "revolute":
            limits = joint.find("limit").attrib
            parts[child].update(axis=vector(joint.find("axis").attrib["xyz"]),
                                limit=[float(limits[k]) for k in ("lower", "upper")])
            dof += 1
        elif joint.attrib["type"] != "fixed":
            raise ValueError(f"Unsupported joint in {path}")
    return dict(name=robot.attrib["name"], dof=dof, parts=parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify data without writing")
    args = parser.parse_args()
    models = {key: extract(ROOT / "models" / f"{key}.urdf")
              for key in ("C1", "C1-W", "E1", "E1-W")}
    page = PAGE.read_text(encoding="utf-8")
    marker = '<script type="application/json" id="models">'
    start = page.index(marker) + len(marker)
    end = page.index("</script>", start)
    data = json.dumps(models, separators=(",", ":"), allow_nan=False).replace("<", "\\u003c")
    if args.check:
        if page[start:end] != data:
            raise SystemExit("Stale viewer data. Run python tools/build_viewer.py")
    else:
        PAGE.write_bytes((page[:start] + data + page[end:]).encode("utf-8"))
    print("Viewer data OK:", ", ".join(models))


if __name__ == "__main__":
    main()
