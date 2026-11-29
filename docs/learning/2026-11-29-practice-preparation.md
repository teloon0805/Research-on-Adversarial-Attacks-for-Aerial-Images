# 实践准备与环境核对

学习日期为 2026-11-29。入门流程已介绍，当前开始准备干净图像检测实验。

## 干净基线确认

对于第一组干净图像检测是否应放置补丁的问题，用户回答为“不应该”。当前能够确认干净基线输入为原始照片。

## 本机检查结果

以下内容来自本次实际环境查询，属于准备工作记录。

| 项目 | 检查结果 |
| --- | --- |
| 显卡 | NVIDIA GeForce RTX 4060 Laptop GPU |
| 显存 | 8188 MiB，约 8GB |
| NVIDIA 驱动 | 566.24 |
| VS Code 终端中的 Conda | 26.1.1，已由用户截图确认 |
| 本课题环境 | aerial-attack 已创建并在 VS Code 终端激活，截图确认 Python 3.10.22 |
| 当前默认 Python | 3.13.0，Anaconda 默认解释器 |
| 当前 PyTorch | 2.11.0+cpu |
| 当前 torchvision | 0.26.0+cpu |
| PyTorch CUDA 构建 | None |
| 当前解释器的 CUDA 可用性 | False |
| NumPy、Pillow、PyYAML、OpenCV | 当前解释器可发现对应模块 |
| Ultralytics | 当前解释器尚缺少该模块 |

显卡硬件与当前 Python 环境中的深度学习库分别核对。当前检查到的 PyTorch 为 CPU 构建，后续准备与研究方法匹配、能够调用显卡的专用环境。

在当前毕设工作区的文件检查中，尚未发现 `.pt`、`.pth`、`.weights` 或 `.onnx` 格式的模型权重。具体检测器、权重来源与版本匹配情况继续核对。

## 实践目标与当前状态

第一项检测实验的目标是读取一张干净航拍图，使用已加载权重的检测器输出检测框、类别和分数，并保存结果。当前阶段完成了硬件与默认 Python 环境检查，真实检测结果待生成。

后续按以下顺序推进。

1. 按用户使用的 VS Code 核对所选解释器，选择适合本课题的独立环境。
2. 核对检测器、依赖和经授权使用的模型权重。
3. 读取本地航拍样例，完成一次干净图像检测并保存输出。
4. 再进入本地补丁实验和公平对照。

受限源码、修改与实验继续按 [源码保密规则](../security/source-policy.md)管理。

## 操作工具与算力选择

用户回复日常使用 VS Code，同时表示可以租用云算力，并询问本地是否够用。

依据已核对的 RTX 4060 Laptop、约 8GB 显存，首轮建议采用本地小规模预跑。此处属于资源安排判断，实际峰值显存、速度和可运行配置待运行后记录。

| 任务 | 初步安排 |
| --- | --- |
| 图像与标注检查、单张干净检测 | 本地开始 |
| 轻量检测器上的补丁优化 | 从小批量开始预跑，记录显存与耗时 |
| 大模型、高分辨率、多模型或大量对比 | 根据预跑结果评估云算力与更大显存 |

可先以 YOLOv5n 或 YOLOv5s 一类轻量模型作为候选，从批量为 1 的预跑开始。具体模型与输入尺寸在确定研究配置后冻结。补丁优化需要通过检测器反向传播，显存占用还受到模型、图像尺寸和变换实现影响。

若预跑显存不足或耗时影响进度，再评估 24GB 显存级别的云 GPU，具体资源按实际任务选择。云端运行涉及向第三方机器传输研究材料，AP-PA 源码仍按既有本地保密要求管理，云端使用范围与源码传输授权单独确认。

当前查询到的是默认 Anaconda 解释器，VS Code 为本项目实际选择的解释器仍需确认。GPU 版 PyTorch 的选择同时核对研究方法依赖、Python 版本和驱动兼容性。

## VS Code 解释器确认

用户通过截图询问是否已打开正确界面。截图显示已进入选择解释器列表，顶部所选解释器为 `d:\Anaconda\python.exe`，对应列表中的 `base（Python 3.13.0）`。该路径与本次已检查的默认 Anaconda 解释器一致。

下一步在 VS Code 中打开新终端，运行 `conda --version`，确认该终端能够调用 Conda，再准备本课题的独立环境。

## VS Code 终端检查

用户截图显示已打开 PowerShell 终端，提示符带有 `base` 环境。实际输入为 `conda -version`，Conda 返回参数帮助和 `the following arguments are required: COMMAND`。当前已确认终端可以调用 Conda，版本查询参数应使用两个英文短横线的 `conda --version`。

用户重新执行 `conda --version` 后，截图显示 `conda 26.1.1`，确认该终端中的版本查询成功。

## 准备独立环境

已按以下命令创建名为 `aerial-attack`、使用 Python 3.10 的独立环境，作为后续研究依赖兼容性验证的起点。GPU 版 PyTorch 和其他研究依赖的具体组合在后续步骤核对。

```powershell
conda create -n aerial-attack python=3.10 -y
```

该命令用于创建环境并下载相应基础软件包，`-y` 表示自动确认本次创建操作。用户截图显示创建过程完成，并给出 `conda activate aerial-attack` 的激活提示，确认环境已创建。

截图中还出现 Anaconda 主渠道对 Python 3.10 后续包构建的维护通知，具体依赖组合在后续兼容性验证中核对。

用户后续提供的终端文本包含 Python 3.10.22 的安装记录，创建结束后提示符仍为 `base`。本机直接调用 `aerial-attack` 环境的解释器执行版本查询，输出为 `Python 3.10.22`，确认该环境的 Python 已安装。

## 激活环境与核对版本

创建结束后的早期截图显示 `base`。随后在同一个终端激活本课题环境，再核对实际 Python 版本。

```powershell
conda activate aerial-attack
python --version
```

后续截图显示提示符已变为 `(aerial-attack)`，`python --version` 输出 `Python 3.10.22`，确认 VS Code 当前终端已成功激活该环境。VS Code 编辑器所选解释器还需单独核对，GPU 依赖尚未配置或验收。

## 阶段性资料同步

用户提出在继续实践前将当前学习进度同步到 GitHub。本阶段整理基础问答、数据与标注、评价指标、AP-PA 概念流程和环境准备记录，同时完善首页入口与源码发布保护。

公开材料与本地研究源码分别管理，发布前检查待提交文件及分支完整可达历史。原始数据、模型权重、用户终端附件及 AP-PA 源码保留在本地。当前尚未生成真实检测或攻击指标，实验结果保持待开展状态。

## 后续安排

本日同时评审用户提供的研究指导方案，整理了 [研究方向](../research/scope.md)、[阶段验收](../research/roadmap.md)及 [决策记录](../research/decisions.md)。用户要求详细同步目标等内容并持续更新 GitHub，已将该要求纳入项目协作约定。方案整理不改变当前实验状态，GPU 环境、干净检测和补丁训练继续按步骤推进。

终端激活与版本核对已完成。当前开始 [AP-PA 标题与摘要导读](../research/appa.md#阅读进度)，先理解研究问题，再继续 GPU 环境与干净检测准备。

## 资源安排参考

- [YOLOv5 官方训练建议](https://docs.ultralytics.com/yolov5/tutorials/tips-for-best-training-results)
- [PyTorch 官方本地安装指引](https://pytorch.org/get-started/locally/)
- [Conda 官方环境管理指引](https://docs.conda.io/projects/conda/en/stable/user-guide/tasks/manage-environments.html)
