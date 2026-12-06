# 参考来源

开题报告使用的条目见 [开题参考文献](opening-report.bib)，来源与版本核对记录见 [文献来源记录](../docs/assets/opening-report-sources.json)。正文引用编号与 [开题报告](../docs/thesis/opening-report.md)第五栏一致。

开题报告保留 10 篇经核实的学术文献，以 AP-PA 为首要参考；逐篇核验依据和版本区别见 [核验说明](opening-report-verification.md)。报告采用无表格、无链接的填写格式。软件仓库资料单独用于实现来源与版本记录，不列入本次开题报告的主要参考文献。

## AP-PA

Jiawei Lian, Shaohui Mei, Shun Zhang, Mingyang Ma. Benchmarking Adversarial Patch Against Aerial Detection. IEEE Transactions on Geoscience and Remote Sensing, 60, 2022.

- [期刊 DOI](https://doi.org/10.1109/TGRS.2022.3225306)
- [arXiv 论文记录](https://arxiv.org/abs/2210.16765)
- [作者代码仓库](https://github.com/JiaweiLian/AP-PA)
- [BibTeX](references.bib)

论文阅读笔记见 [AP-PA 方法](../docs/research/appa.md)。具体复现时记录代码提交与引用版本。

## 目标检测基础

- [You Only Look Once](https://arxiv.org/abs/1506.02640)：初代 YOLO 原论文，用于理解整体检测思路。
- [YOLOv5 官方 v7.0](https://github.com/ultralytics/yolov5/tree/v7.0)：当前建议的源码学习参照，具体结构与损失以该版本为准。
- [Faster R-CNN 原论文](https://arxiv.org/abs/1506.01497)：候选区域与两阶段检测的原始来源。
- [Torchvision Faster R-CNN](https://docs.pytorch.org/vision/stable/models/faster_rcnn.html)：后续对照官方实现，实际安装版本另行记录。

学习路线见 [目标检测原理与源码](../docs/learning/2026-11-29-detector-foundations.md)。源码阅读版本不自动作为 AP-PA 复现版本，具体实现与依赖需要匹配。

论文与实现按首页标题和方法版本对应。Faster R-CNN 论文与 YOLOv5 仓库属于不同方法；初代 YOLO 论文也不能作为 YOLOv5 结构与损失的逐项依据。[资料对应关系](../docs/learning/2026-11-29-detector-foundations.md#论文与代码的对应关系)记录了本地材料的核对结果。

## 候选数据集

- [RSOD 官方发布仓库](https://github.com/RSIA-LIESMARS-WHU/RSOD-Dataset-)
- [DOTA 官方项目页](https://captain-whu.github.io/DOTA/)
- [DOTA 官方开发工具的图像与标签示例](https://github.com/CAPTAIN-WHU/DOTA_devkit/tree/master/example)
- [DOTA 图像来源、用途与标注格式](https://captain-whu.github.io/DOTA/dataset.html)

数据获取、版本、许可和实际使用的标注形式在选定数据后补充。

## 图片与素材来源

- `docs/assets/attack-workflow.svg` 是本仓库原创的研究流程示意。
- `web/index.html` 中的飞机、机场和补丁均为原创教学示意。
- 教学演示使用人工设定的检测分数。
- 数据与标注单元引用 DOTA 官方 `P1088` 示例，来源与文件校验记录见 [样本记录](../docs/assets/dota-p1088-source.json)。
- 后续真实检测图保存数据来源和运行编号，文献图片保留作者、图号与出处。

文献引用优先采用原论文与官方项目页，结果转述保持原文的评价口径和实验范围。
