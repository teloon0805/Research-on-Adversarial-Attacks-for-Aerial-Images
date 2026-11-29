# 目标检测原理与源码学习

## 学习起点

已有学习涉及漏检、置信度、控制变量、补丁优化与评价指标，尚未完整走通检测器的原理、推理、训练和源码。接下来先补齐这一环节，再深入 AP-PA 的损失与补丁实现。

目前掌握情况以已有问答为准。检测器家族、卷积特征、张量形状及源码阅读均待实际学习与操作确认。

## 建议采用的主线

以 YOLOv5s 学习单阶段检测器的推理与训练代码，以 Faster R-CNN 对照理解两阶段检测。AP-PA 期刊版第六页及后续实验包含这两类检测器，学习内容可与参考论文衔接。[AP-PA 原论文](https://arxiv.org/abs/2210.16765)

YOLOv5 的源码阅读暂以官方 `v7.0` 标签为参照，便于统一文件位置。它是当前建议的学习版本，不代表已经确认 AP-PA 所用版本，也不冻结正式攻击模型。实际安装、权重和依赖须在预跑前核对。

## 论文与代码的对应关系

本地名为 `yolo.pdf` 的文件经首页核对，实际为《Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks》，共 14 页，版本标记为 `arXiv:1506.01497v3`。文件名不能作为论文方法的判断依据。

| 资料 | 实际内容 | 对应关系 |
| --- | --- | --- |
| 本地 `yolo.pdf` | Faster R-CNN 论文 | 用于两阶段检测原理学习，与 YOLOv5 仓库不配套 |
| `ultralytics/yolov5` 仓库 | YOLOv5 的实现 | 用于当前建议的单阶段检测学习主线 |
| 《You Only Look Once: Unified, Real-Time Object Detection》 | 初代 YOLO 论文 | 用于理解基本思想，具体结构与损失不能直接对应为 YOLOv5 |

YOLOv5 学习以选定版本的官方源码为准。[官方架构概述](https://docs.ultralytics.com/yolov5/tutorials/architecture-description)可作辅助，该页面注明面向 v6.0/6.1，细节仍需与当前建议的 v7.0 源码核对。Faster R-CNN 可另参考 [Torchvision 实现说明](https://docs.pytorch.org/vision/stable/models/faster_rcnn.html)，其现代变体与原论文配置也应分别记录。

## 内容与完成标志

| 步骤 | 内容 | 完成标志 |
| --- | --- | --- |
| 1 | 图像分类、目标检测与检测输出 | 能解释类别、位置和分数，区分只判断类别与同时定位目标 |
| 2 | 图片张量、卷积与特征图 | 能说明图片如何转成数值，并追踪必要的张量形状 |
| 3 | 单阶段与两阶段检测 | 能说明 YOLO 与 Faster R-CNN 的主要处理思路及候选区域的作用 |
| 4 | 单张图像推理 | 实际运行检测器，保存输入、预测和可视化，核对类别与坐标 |
| 5 | 按数据流阅读源码 | 能定位读取、预处理、前向预测、框解码、阈值与 NMS、输出保存 |
| 6 | 训练与评价 | 理解分类、位置等损失的作用，完成小规模训练或微调及验证 |
| 7 | 返回 AP-PA | 对应固定检测器、可微输出、攻击损失与补丁像素更新 |

每次围绕一个概念或一个函数展开。先深入一个检测器，再扩展其他模型。研究中需要的知识按实验进度补充。

## 源码阅读顺序

以下均为独立官方 YOLOv5 项目的文件入口，公开笔记保留原理说明与上游链接。

| 入口 | 阅读目的 |
| --- | --- |
| [detect.py](https://github.com/ultralytics/yolov5/blob/v7.0/detect.py) | 先跟踪单图推理的整体调用顺序 |
| [utils/dataloaders.py](https://github.com/ultralytics/yolov5/blob/v7.0/utils/dataloaders.py) | 查看图像读取、预处理和数据组织 |
| [models/yolo.py](https://github.com/ultralytics/yolov5/blob/v7.0/models/yolo.py) | 查看模型构建、检测头和预测输出 |
| [models/common.py](https://github.com/ultralytics/yolov5/blob/v7.0/models/common.py) | 配合数据流理解网络模块与模型加载 |
| [utils/general.py](https://github.com/ultralytics/yolov5/blob/v7.0/utils/general.py) | 查看坐标处理、阈值筛选与 NMS |
| [train.py](https://github.com/ultralytics/yolov5/blob/v7.0/train.py)和 [utils/loss.py](https://github.com/ultralytics/yolov5/blob/v7.0/utils/loss.py) | 在推理流程理解后学习训练循环和损失 |
| [val.py](https://github.com/ultralytics/yolov5/blob/v7.0/val.py) | 对应预测、标注匹配与评价结果 |

推理入口中的梯度关闭设置与补丁优化的梯度需求需要区分，后续攻击训练不能直接照搬推理模式。通用样例推理仅用于理解流程，航拍性能还需在正式数据与适配权重上验证。

## 源码获取记录

2026-11-29，首次完整克隆时连接中断，终端出现 `RPC failed`、`early EOF` 和 `invalid index-pack output`。检查目标目录不存在后，使用浅克隆获取指定学习版本，下载成功。

以下命令在公开资料仓库之外的独立学习目录执行。

```powershell
git -c http.version=HTTP/1.1 clone --depth 1 --branch v7.0 --single-branch https://github.com/ultralytics/yolov5.git yolov5
```

| 项目 | 核对结果 |
| --- | --- |
| 来源 | 官方 `ultralytics/yolov5` 仓库 |
| 标签 | `v7.0` |
| 提交 | `915bbf294bb74c859f0b41f1c23bc395014ea679` |
| 工作区 | 干净，按标签检出 |
| 文件 | `detect.py`、`train.py`、`val.py`、`models/yolo.py`、`utils/loss.py`、`requirements.txt` 均存在 |

本次仅获取独立官方源码，未执行依赖安装、权重下载或模型推理。源码保存在公开资料仓库之外，公开记录保留来源、版本和获取过程。

## 当前状态与问题

学习路线已建立，尚未运行上述检测器或完成源码学习。当前问题：若模型只回答“这张图里有飞机”，却没有给出飞机位置，是否已经完成目标检测？回答待补充。

此前 AP-PA 摘要导读的问题仍未得到回答，保留在 [论文阅读记录](../research/appa.md#阅读进度)，后续返回原文时继续。

## 原始资料

- [YOLO 初代论文](https://arxiv.org/abs/1506.02640)：认识直接预测位置与类别的整体思路，具体结构与训练细节不能直接套用为 YOLOv5。
- [YOLOv5 官方 v7.0 项目](https://github.com/ultralytics/yolov5/tree/v7.0)：本轮建议的源码学习参照。
- [Faster R-CNN 原论文](https://arxiv.org/abs/1506.01497)：理解候选区域与后续检测的关系。
- [Torchvision Faster R-CNN](https://docs.pytorch.org/vision/stable/models/faster_rcnn.html)：后续查阅官方实现，安装时另行冻结实际版本。
