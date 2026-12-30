# Galileo Simulation Models

[简体中文](README.md) | [Download all files](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/archive/refs/heads/main.zip) | [Download URDF Viewer for Windows](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/URDF-Viewer.zip)

## 1. Robot Models

This repository provides the original URDF files for Galileo quadruped and wheeled-legged robots.

| C1 · Quadruped | C1-W · Wheeled-legged |
| :---: | :---: |
| [![C1 standing pose](previews/C1.png)](previews/C1.png) | [![C1-W standing pose](previews/C1-W.png)](previews/C1-W.png) |
| **E1 · Quadruped** | **E1-W · Wheeled-legged** |
| [![E1 standing pose](previews/E1.png)](previews/E1.png) | [![E1-W standing pose](previews/E1-W.png)](previews/E1-W.png) |

The previews show simplified standing poses. Select an image to enlarge it.

| Model | Type | View file | Download |
| :--- | :--- | :--- | :--- |
| C1 | Quadruped | [C1.urdf](models/C1.urdf) | [Download](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/models/C1.urdf) |
| C1-W | Wheeled-legged | [C1-W.urdf](models/C1-W.urdf) | [Download](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/models/C1-W.urdf) |
| E1 | Quadruped | [E1.urdf](models/E1.urdf) | [Download](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/models/E1.urdf) |
| E1-W | Wheeled-legged | [E1-W.urdf](models/E1-W.urdf) | [Download](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/models/E1-W.urdf) |

The C1 and E1 require additional STL meshes to display their full appearance. These meshes are not included in this repository.

## 2. Using URDF Viewer

1. Download and extract the entire [URDF-Viewer.zip](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/URDF-Viewer.zip) archive. The viewer uses the Python environment bundled with FreeCAD 1.1. See `README.txt` in the archive for path settings.
2. Double-click `URDF-Viewer.cmd`. Select **打开 URDF** (Open URDF) in the upper right and choose a file from the table, or drag the downloaded file into the window.

The viewer opens a demo model by default. Load the corresponding Galileo URDF to see the robot's parameters.
