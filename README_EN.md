# Galileo Simulation Models

[简体中文](README.md) | [Download the offline 3D viewer](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/viewer.html) | [Download all models](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/archive/refs/heads/main.zip)

## 1. Repository Overview

This repository provides URDF simulation models for the **Galileo C1 and E1 quadrupeds** and the **C1-W and E1-W wheeled-legged robots**. Each robot comes with its original URDF and a standalone version that requires no external meshes. Use the models to explore the joint structure, adjust the pose, and inspect collision geometry.

## 2. Model Previews

Select an image to rotate the STL snapshot of the robot's standing pose on GitHub.

| C1 · Quadruped | C1-W · Wheeled-legged |
| :---: | :---: |
| [![C1 standing pose](previews/C1.png)](previews/C1.stl) | [![C1-W standing pose](previews/C1-W.png)](previews/C1-W.stl) |
| **E1 · Quadruped** | **E1-W · Wheeled-legged** |
| [![E1 standing pose](previews/E1.png)](previews/E1.stl) | [![E1-W standing pose](previews/E1-W.png)](previews/E1-W.stl) |

To adjust the pose, download [viewer.html](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/viewer.html), open it in a browser, and select **English**. The viewer works offline.

- Drag to rotate, scroll or pinch to zoom, or select the front, side, or top view.
- Under **Leg pose**, adjust hip abduction, thigh, and calf angles for all four legs together. Select **Reset** to restore the example pose.
- Switch between **Visual** and **Collision** to compare each link's appearance with its collision shapes.

## 3. Supported Models and URDF Downloads

Start with a **standalone URDF** when importing a robot into a simulator. To download a single file, select its name and then choose **Download raw file** on GitHub.

| Model | Type | Revolute joints | Standalone URDF | Original URDF |
| :--- | :--- | ---: | :--- | :--- |
| **C1** | Quadruped | 12 | [C1.urdf](models/C1.urdf) | [Original](originals/C1/C1.urdf) |
| **C1-W** | Wheeled-legged | 16 | [C1-W.urdf](models/C1-W.urdf) | [Original](originals/C1-W/C1-W.urdf) |
| **E1** | Quadruped | 12 | [E1.urdf](models/E1.urdf) | [Original](originals/E1/E1.urdf) |
| **E1-W** | Wheeled-legged | 16 | [E1-W.urdf](models/E1-W.urdf) | [Original](originals/E1-W/E1-W.urdf) |

All four models use `base_link` as the root link and have three revolute joints per leg. The C1-W and E1-W each have four additional wheel joints.

**Geometry notes**  
The original C1 and E1 URDFs reference meshes under `meshes/meshes_simplify/` that are not included in this repository. Their standalone versions use the corresponding collision shapes to approximate the body and legs. Both wheeled-legged models already use geometric primitives. All four standalone URDFs use a consistent color scheme and add cylinders to illustrate the hip connections. They preserve the original joints, limits, inertial properties, and collision geometry.

## 4. Directory Structure

```text
.
├── models/          # Standalone URDFs
├── originals/       # Original URDFs grouped by robot model
├── previews/        # PNG images and STL snapshots of the standing pose
├── tools/           # Scripts to build URDFs, refresh the viewer, and export STLs
├── viewer.html      # Offline 3D viewer
├── README.md        # Chinese README
└── README_EN.md     # English README
```

## 5. Load a Model in MuJoCo

This example requires Python and MuJoCo. From the repository root, run `python -m pip install mujoco`, then start Python in the same directory and run the following code.

```python
import mujoco

model = mujoco.MjModel.from_xml_path("models/C1.urdf")
data = mujoco.MjData(model)

for leg in ("FL", "FR", "RL", "RR"):
    data.joint(f"{leg}_thigh_joint").qpos[0] = 0.7
    data.joint(f"{leg}_calf_joint").qpos[0] = -1.4

mujoco.mj_forward(model, data)
print(model.njnt, data.body("FL_calf").xpos)
```

The example prints the number of revolute joints and the world coordinates of the front left calf link's origin. Replace `models/C1.urdf` to load another model. The example pose sets the hip, thigh, and calf angles to `0`, `0.7`, and `-1.4` radians, respectively. Wheel angles remain at `0`. Zero lies outside the calf joint limits on all four models.

The viewer provides a kinematic preview. Gait and balance controllers are outside the scope of this repository. For motion control and telemetry on physical robots, see the [Galileo Motion SDK](https://github.com/GalileoRoboticsHQ/galileo-motion-sdk/blob/main/README_EN.md).
