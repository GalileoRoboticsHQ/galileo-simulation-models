# Galileo Simulation Models

[简体中文](README.md) | [Download all files](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/archive/refs/heads/main.zip) | [Download offline 3D viewer (ZIP)](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/Galileo-3D-Viewer.zip) | [Download URDF Viewer for Windows](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/URDF-Viewer.zip)

## 1. Robot Models

This repository provides the original URDF files for Galileo quadruped and wheeled-legged robots.

| C1 · Quadruped | C1-W · Wheeled-legged |
| :---: | :---: |
| [![C1 standing pose](previews/C1.png)](previews/C1.png) | [![C1-W standing pose](previews/C1-W.png)](previews/C1-W.png) |
| **E1 · Quadruped** | **E1-W · Wheeled-legged** |
| [![E1 standing pose](previews/E1.png)](previews/E1.png) | [![E1-W standing pose](previews/E1-W.png)](previews/E1-W.png) |

The previews show simplified standing poses. Select an image to enlarge it.

| Model | View file | Download |
| :--- | :--- | :--- |
| C1 | [C1.urdf](models/C1.urdf) | [Download](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/models/C1.urdf) |
| C1-W | [C1-W.urdf](models/C1-W.urdf) | [Download](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/models/C1-W.urdf) |
| E1 | [E1.urdf](models/E1.urdf) | [Download](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/models/E1.urdf) |
| E1-W | [E1-W.urdf](models/E1-W.urdf) | [Download](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/models/E1-W.urdf) |

The C1 and E1 require additional STL meshes to display their full appearance. These meshes are not included in this repository.

## 2. Offline 3D Viewer

[Download Galileo-3D-Viewer.zip](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/Galileo-3D-Viewer.zip), extract it, and open `viewer.html` in a browser. Select **English** to switch languages. No installation or internet connection is required after download.

1. Choose a robot. Click a leg on the model or select it under **Leg controls**.
2. Adjust the selected leg’s hip, thigh, and calf independently of the other legs. On the C1-W and E1-W, you can also adjust each wheel’s angle.
3. **Reset leg** restores only the selected leg. **Reset all** restores the current model’s four legs and default view.

Drag to rotate and scroll or pinch to zoom. The viewer includes four simplified models. To open original URDF files, use the Windows viewer below.

## 3. URDF Viewer for Windows

1. Download and extract the entire [URDF-Viewer.zip](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/URDF-Viewer.zip) archive. The viewer uses the Python environment bundled with FreeCAD 1.1. See `README.txt` in the archive for path settings.
2. Double-click `URDF-Viewer.cmd`. Select **打开 URDF** (Open URDF) in the upper right and choose a file from the table, or drag the downloaded file into the window.

The viewer opens a demo model by default. Load the corresponding Galileo URDF to see the robot's parameters.
