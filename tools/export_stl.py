"""Export Z-up, millimetre snapshots for GitHub's STL viewer. Requires MuJoCo and NumPy."""

import struct
import xml.etree.ElementTree as ET

import mujoco as mj
import numpy as np

from build_models import MODELS, POSE, ROOT


def revolve(profile, sides):
    """Rotate an ordered sequence of (radius, z) pairs from bottom to top."""
    angles = np.arange(sides) * (2 * np.pi / sides)
    ring = np.column_stack((np.cos(angles), np.sin(angles), np.zeros(sides)))
    rows = [radius * ring + [0, 0, height] for radius, height in profile]
    faces = []
    for a, b in zip(rows, rows[1:]):
        u, v = np.roll(a, -1, axis=0), np.roll(b, -1, axis=0)
        if not np.array_equal(a, u):  # Skip degenerate triangles at the poles.
            faces.append(np.stack((a, u, v), axis=1))
        if not np.array_equal(b, v):
            faces.append(np.stack((a, v, b), axis=1))
    return np.concatenate(faces)


def triangles(kind, size):
    if kind == mj.mjtGeom.mjGEOM_BOX:
        corners = np.array([[-1, -1, -1], [1, -1, -1], [1, 1, -1], [-1, 1, -1],
                            [-1, -1, 1], [1, -1, 1], [1, 1, 1], [-1, 1, 1]]) * size
        quads = np.array([[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4],
                          [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
        return corners[quads[:, [0, 1, 2, 0, 2, 3]].reshape(-1, 3)]
    if kind == mj.mjtGeom.mjGEOM_CYLINDER:
        r, h = size[:2]  # MuJoCo stores half-height.
        return revolve([(0, -h), (r, -h), (r, h), (0, h)], 48)
    if kind == mj.mjtGeom.mjGEOM_SPHERE:
        r = size[0]
        lat = np.linspace(-np.pi / 2, np.pi / 2, 11)[1:-1]
        rings = zip(r * np.cos(lat), r * np.sin(lat))
        return revolve([(0, -r), *rings, (0, r)], 24)
    raise ValueError(f"Unsupported geometry: {kind}")


def snapshot(path):
    model = mj.MjModel.from_xml_path(str(path))
    data = mj.MjData(model)
    for i in range(model.njnt):
        part = model.joint(i).name.split("_")[1]
        data.qpos[model.jnt_qposadr[i]] = POSE[part]
    mj.mj_forward(model, data)
    visuals = np.flatnonzero(model.geom_group == 1)
    if len(visuals) != len(ET.parse(path).findall("link/visual")):
        raise ValueError(f"{path.name}: unexpected visual group")
    pieces = []
    for i in visuals:
        faces = triangles(model.geom_type[i], model.geom_size[i])
        rotation = data.geom_xmat[i].reshape(3, 3)
        pieces.append(faces @ rotation.T + data.geom_xpos[i])
    mesh = np.concatenate(pieces) * 1000
    mesh[:, :, 2] -= mesh[:, :, 2].min()
    return mesh.astype("<f4")


def export(model):
    mesh = snapshot(ROOT / "models" / f"{model}.urdf")
    normals = np.cross(mesh[:, 1] - mesh[:, 0], mesh[:, 2] - mesh[:, 0])
    lengths = np.linalg.norm(normals, axis=1, keepdims=True)
    if not np.isfinite(mesh).all() or np.any(lengths == 0):
        raise ValueError(f"{model}: invalid triangle")
    normals /= lengths
    target = ROOT / "previews" / f"{model}.stl"
    target.parent.mkdir(exist_ok=True)
    title = f"Galileo {model} | Simplified URDF visual snapshot | mm | Z up"
    with target.open("wb") as stream:
        stream.write(struct.pack("<80sI", title.encode("ascii"), len(mesh)))
        for n, face in zip(normals, mesh):
            stream.write(struct.pack("<12fH", *n, *face.ravel(), 0))
    print(f"{target.name}: {len(mesh)} triangles")


if __name__ == "__main__":
    for name in MODELS:
        export(name)
