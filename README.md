# Galileo 机器人仿真模型

Galileo C1、C1-W、E1 和 E1-W 的 URDF 模型。点击图片，在 GitHub 中旋转查看对应机型的简化站姿。

[**下载离线 3D 查看器**](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/viewer.html) · [下载完整模型包](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/archive/refs/heads/main.zip)

| C1 · 四足 | C1-W · 轮足 |
| :---: | :---: |
| [![C1](previews/C1.png)](previews/C1.stl) | [![C1-W](previews/C1-W.png)](previews/C1-W.stl) |
| **E1 · 四足** | **E1-W · 轮足** |
| [![E1](previews/E1.png)](previews/E1.stl) | [![E1-W](previews/E1-W.png)](previews/E1-W.stl) |

下载后用浏览器打开 `viewer.html`，可以切换机型、旋转缩放、调节腿部关节角度，以及对照外观和碰撞几何。查看器支持中英文，无需安装软件。图中的 STL 是静态展示快照，仿真请使用下面的 URDF 文件。

## 下载 URDF

| 型号 | 类型 | 转动关节 | 独立版 | 原始文件 |
| --- | --- | ---: | --- | --- |
| **C1** | 四足 | 12 | [C1.urdf](models/C1.urdf) | [原始 URDF](originals/C1/C1.urdf) |
| **C1-W** | 轮足 | 16 | [C1-W.urdf](models/C1-W.urdf) | [原始 URDF](originals/C1-W/C1-W.urdf) |
| **E1** | 四足 | 12 | [E1.urdf](models/E1.urdf) | [原始 URDF](originals/E1/E1.urdf) |
| **E1-W** | 轮足 | 16 | [E1-W.urdf](models/E1-W.urdf) | [原始 URDF](originals/E1-W/E1-W.urdf) |

## 模型说明

- [models](models/) 中的独立版保留原始关节、限位、惯性和碰撞几何。C1 和 E1 使用碰撞几何近似缺失的外观网格。四款机型均补充了仅用于显示的髋部连接圆柱，并统一配色。
- [originals](originals/) 保留四份原始 URDF。C1 和 E1 引用的 `meshes/meshes_simplify/` 目录及其 STL 文件未随模型提供。两款轮足原件使用基本几何体。
- 示例站姿下，每条腿的 `hip`、`thigh`、`calf` 关节角分别为 `0`、`0.7`、`-1.4` 弧度。轮足机型的 `foot` 角为 `0`。所有机型的根连杆均为 `base_link`。

## Galileo simulation models

Click a model image above to open its 3D snapshot on GitHub. Download [viewer.html](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/viewer.html) and open it locally to adjust the pose and compare visual and collision geometry offline.

Choose a standalone URDF in the fourth column for a self-contained model. The last column links to the unmodified source files. C1 and E1 use collision shapes in place of missing visual meshes. All four standalone models include simplified hip visuals and preserve the original joint, inertia and collision data.
