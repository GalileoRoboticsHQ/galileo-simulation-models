# Galileo Simulation Models

[English](README_EN.md) | [下载离线 3D 查看器](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/viewer.html) | [下载完整模型包](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/archive/refs/heads/main.zip)

## 1. 仓库概述

本仓库提供 Galileo **C1、E1 四足机器人**和 **C1-W、E1-W 轮足机器人**的 URDF 仿真模型。每款机型都提供原始文件和无需外部网格的独立版，可用于查看关节结构、调整姿态和检查碰撞几何。

## 2. 模型预览

点击图片，在 GitHub 中旋转查看对应机型的 STL 站姿快照。

| C1 · 四足 | C1-W · 轮足 |
| :---: | :---: |
| [![C1 站姿](previews/C1.png)](previews/C1.stl) | [![C1-W 站姿](previews/C1-W.png)](previews/C1-W.stl) |
| **E1 · 四足** | **E1-W · 轮足** |
| [![E1 站姿](previews/E1.png)](previews/E1.stl) | [![E1-W 站姿](previews/E1-W.png)](previews/E1-W.stl) |

要调整姿态，请下载 [viewer.html](https://github.com/GalileoRoboticsHQ/galileo-simulation-models/raw/refs/heads/main/viewer.html) 并用浏览器打开。查看器支持中英文，可离线使用。

- 拖动模型旋转视角，用滚轮或双指缩放，也可切换到正视、侧视或俯视。
- 在**四腿联动**下调节髋部外展、大腿和小腿关节。点击**重置**恢复示例站姿。
- 切换**外观模型**和**碰撞几何**，对照各连杆的可见形状和碰撞范围。

## 3. 机型与 URDF 下载

在仿真软件中加载模型时，建议从**独立版**开始。点击文件名后，可在 GitHub 文件页选择 **Download raw file** 下载单个文件。

| 机型 | 类型 | 转动关节数 | 独立版 | 原始 URDF |
| :--- | :--- | ---: | :--- | :--- |
| **C1** | 四足 | 12 | [C1.urdf](models/C1.urdf) | [原始文件](originals/C1/C1.urdf) |
| **C1-W** | 轮足 | 16 | [C1-W.urdf](models/C1-W.urdf) | [原始文件](originals/C1-W/C1-W.urdf) |
| **E1** | 四足 | 12 | [E1.urdf](models/E1.urdf) | [原始文件](originals/E1/E1.urdf) |
| **E1-W** | 轮足 | 16 | [E1-W.urdf](models/E1-W.urdf) | [原始文件](originals/E1-W/E1-W.urdf) |

四款模型都以 `base_link` 为根连杆，每条腿有 3 个转动关节。C1-W 和 E1-W 各增加 4 个车轮关节。

**几何说明**  
C1 和 E1 的原始 URDF 引用了未随文件提供的 `meshes/meshes_simplify/` 网格。独立版用对应连杆的碰撞体近似机身和腿部外观。两款轮足机型的原始文件已使用基本几何体。四款独立版统一了配色，并添加了仅用于显示的髋部连接圆柱，保留原始关节、限位、惯性和碰撞几何。

## 4. 目录结构

```text
.
├── models/          # 可单独加载的 URDF
├── originals/       # 按机型存放的原始 URDF
├── previews/        # PNG 预览图和 STL 站姿快照
├── tools/           # 生成独立版、更新查看器和导出 STL 的脚本
├── viewer.html      # 离线 3D 查看器
├── README.md        # 中文说明
└── README_EN.md     # 英文说明
```

## 5. 使用 MuJoCo 加载模型

以下示例需要 Python 和 MuJoCo。在仓库根目录运行 `python -m pip install mujoco`，然后在同一目录启动 Python，执行以下代码。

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

示例输出转动关节数和左前腿小腿连杆原点的世界坐标。替换 `models/C1.urdf` 即可加载其他机型。示例站姿的髋部、大腿、小腿关节角分别为 `0`、`0.7`、`-1.4` 弧度，车轮角为 `0` 弧度。四款机型的小腿关节限位均不包含零点。

查看器只做运动学预览。仓库未提供步态或平衡控制器。实机运动控制与状态读取请参阅 [Galileo Motion SDK](https://github.com/GalileoRoboticsHQ/galileo-motion-sdk)。
