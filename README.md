# 航拍图像的对抗攻击研究

本项目研究航拍图像目标检测中的对抗补丁攻击，以 AP-PA 为参考，分析局部补丁对目标检出率的影响。

首轮实验拟采用公开航拍数据集中的飞机图像和 YOLO 系列检测器，比较干净图像、随机补丁与优化补丁的检测结果，重点考察尺度变化及跨模型迁移效果。

![对抗补丁研究流程原创示意](docs/assets/attack-workflow.svg)

## 项目文档

| 入口 | 内容 |
| --- | --- |
| [研究方案](docs/research/scope.md) | 研究目标、对象与范围 |
| [技术路线](docs/research/roadmap.md) | 实验阶段及验收要求 |
| [项目进度](docs/project-status.md) | 当前状态与近期安排 |
| [实验设计](docs/experiments/protocol.md) | 对照设置、数据划分与评价指标 |
| [AP-PA 阅读笔记](docs/research/appa.md) | 方法原理与论文实验 |
| [文献阅读方法](docs/research/reading-method.md) | 图表阅读、问题记录与精读模板 |
| [实验记录](experiments/README.md) | 运行配置与结果归档 |
| [研究笔记](docs/learning/README.md) | 基础概念、数据样例与环境配置 |
| [论文资料](docs/thesis/outline.md) | 章节安排与任务书 |
| [开题报告](docs/thesis/opening-report.md) | 立题依据、研究内容、方案、进度与参考文献 |
| [参考文献](references/README.md) | 论文与数据集来源 |

## 研究内容

- 建立飞机目标的干净检测基线，核对数据划分、标注和模型输出。
- 在固定检测器参数的条件下优化补丁，比较随机图案与优化图案的攻击效果。
- 分析补丁效果随尺度条件变化的规律，结合失败案例检查可能原因。
- 在另一检测器上评估补丁迁移效果，报告类别 AP、召回率和漏检型攻击成功率。

尺度稳定性目前是研究线索，具体改进方案将根据基线结果和相关文献确定。

```mermaid
flowchart LR
    A[环境与数据核对] --> B[干净检测基线]
    B --> C[补丁训练与三组对照]
    C --> D[重点因素与失败案例]
    D --> E[跨模型迁移验证]
    E --> F[结果分析]
```

## 置信度阈值演示

下载仓库后，用浏览器打开 [web/index.html](web/index.html)，调整阈值查看检测框的筛选变化。页面采用示意图和预设分数，仅演示阈值规则，不包含模型推理结果。

也可以在仓库根目录运行 Python 自带的静态服务器。

```bash
python -m http.server 8000 --bind 127.0.0.1
```

然后访问 [本地演示](http://127.0.0.1:8000/web/)。

## 当前进度

| 工作 | 进度 |
| --- | --- |
| 文献与实验方案 | 已建立 AP-PA 笔记及对照实验设计 |
| 数据准备 | 已检查 DOTA 样例，正式数据集与划分待确定 |
| 环境配置 | 已创建 Python 3.10.22 独立环境，GPU 依赖待配置 |
| 干净检测基线 | 待运行 |
| 补丁训练与攻击评估 | 待开展 |

目前处于环境准备阶段，尚无真实检测或攻击评估结果。

## 仓库结构

```text
.
├── docs/
│   ├── assets/
│   ├── experiments/protocol.md
│   ├── learning/
│   ├── project-status.md
│   ├── research/
│   └── thesis/
├── experiments/
│   ├── README.md
│   └── run-template.json
├── references/
│   ├── README.md
│   └── references.bib
└── web/
    ├── index.html
    ├── styles.css
    └── lab.js
```
