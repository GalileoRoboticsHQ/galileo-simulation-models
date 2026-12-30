# Galileo Simulation Models

[English](README_EN.md) | [下载全部文件](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/archive/refs/heads/main.zip) | [下载离线 3D 查看器](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/viewer.html) | [下载 URDF Viewer（Windows）](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/URDF-Viewer.zip)

## 1. 机器人模型

本仓库提供 Galileo 四足和轮足机器人的原始 URDF 文件。

| C1 · 四足 | C1-W · 轮足 |
| :---: | :---: |
| [![C1 站姿示意图](previews/C1.png)](previews/C1.png) | [![C1-W 站姿示意图](previews/C1-W.png)](previews/C1-W.png) |
| **E1 · 四足** | **E1-W · 轮足** |
| [![E1 站姿示意图](previews/E1.png)](previews/E1.png) | [![E1-W 站姿示意图](previews/E1-W.png)](previews/E1-W.png) |

以上为简化站姿示意图，点击图片可查看大图。

| 机型 | 查看文件 | 下载 |
| :--- | :--- | :--- |
| C1 | [C1.urdf](models/C1.urdf) | [下载](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/models/C1.urdf) |
| C1-W | [C1-W.urdf](models/C1-W.urdf) | [下载](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/models/C1-W.urdf) |
| E1 | [E1.urdf](models/E1.urdf) | [下载](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/models/E1.urdf) |
| E1-W | [E1-W.urdf](models/E1-W.urdf) | [下载](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/models/E1-W.urdf) |

## 2. 离线 3D 查看器（浏览器）

下载 [viewer.html](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/viewer.html)，双击用浏览器打开，无需安装软件，下载后可离线使用。

选择机型后，可拖动旋转、滚轮缩放、调节腿部关节，也可切换「外观模型」和「碰撞几何」。此查看器仅展示内置的四款简化模型。如需打开原始 URDF 文件，请使用下方的 Windows 版查看器。

## 3. URDF Viewer（Windows）

1. 下载并完整解压 [URDF-Viewer.zip](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/URDF-Viewer.zip)。查看器使用 FreeCAD 1.1 的 Python 环境，路径配置见包内的 `README.txt`。
2. 双击 `URDF-Viewer.cmd`，点击右上角的「打开 URDF」，选择上表中下载的模型文件。也可以直接将文件拖入窗口。

启动时显示的是查看器自带的示例模型。请打开对应机型的 URDF 查看实际参数。
