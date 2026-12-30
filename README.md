# Galileo Simulation Models

[English](README_EN.md) | [下载全部文件](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/archive/refs/heads/main.zip) | [下载 URDF Viewer（Windows）](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/URDF-Viewer.zip)

## 1. 机器人模型

本仓库提供 Galileo 四足和轮足机器人的原始 URDF 文件。

| C1 · 四足 | C1-W · 轮足 |
| :---: | :---: |
| [![C1 站姿示意图](previews/C1.png)](previews/C1.png) | [![C1-W 站姿示意图](previews/C1-W.png)](previews/C1-W.png) |
| **E1 · 四足** | **E1-W · 轮足** |
| [![E1 站姿示意图](previews/E1.png)](previews/E1.png) | [![E1-W 站姿示意图](previews/E1-W.png)](previews/E1-W.png) |

以上为简化站姿示意图，点击图片可查看大图。

| 机型 | 类型 | 查看文件 | 下载 |
| :--- | :--- | :--- | :--- |
| C1 | 四足 | [C1.urdf](models/C1.urdf) | [下载](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/models/C1.urdf) |
| C1-W | 轮足 | [C1-W.urdf](models/C1-W.urdf) | [下载](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/models/C1-W.urdf) |
| E1 | 四足 | [E1.urdf](models/E1.urdf) | [下载](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/models/E1.urdf) |
| E1-W | 轮足 | [E1-W.urdf](models/E1-W.urdf) | [下载](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/models/E1-W.urdf) |

C1 和 E1 的完整外观需要配套的 STL 网格文件，仓库未包含这些文件。

## 2. 使用 URDF Viewer

1. 下载并完整解压 [URDF-Viewer.zip](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/URDF-Viewer.zip)。查看器使用 FreeCAD 1.1 的 Python 环境，路径配置见包内的 `README.txt`。
2. 双击 `URDF-Viewer.cmd`，点击右上角的「打开 URDF」，选择上表中下载的模型文件。也可以直接将文件拖入窗口。

启动时显示的是查看器自带的示例模型。请打开对应机型的 URDF 查看实际参数。
