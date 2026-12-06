# 航拍图像的对抗攻击研究：开题报告

## 一、立题依据

航拍图像目标检测通过识别图像中的目标类别及其位置，为地表目标调查、交通观测和设施巡检等任务提供信息。在常用检测方法中，[Faster R-CNN](https://doi.org/10.1109/TPAMI.2016.2577031) 先生成候选区域，再进行分类与位置调整；[YOLO](https://doi.org/10.1109/CVPR.2016.91) 则从图像中直接预测目标位置和类别，两者形成了不同的检测思路[1-2]。但航拍图像中的目标尺度、朝向和分布方式与普通地面图像存在差异，检测方法需要结合具体数据与成像条件进行适配。[DOTA](https://arxiv.org/abs/1711.10398) 等公开数据集为这类研究提供了具有多尺度、多方向特征的图像与标注[3]。

检测模型在常规测试集上表现良好，并不意味着面对人为设计的输入干扰时仍然可靠。[Goodfellow 等](https://research.google/pubs/explaining-and-harnessing-adversarial-examples/)研究了神经网络对对抗样本的敏感性，并提出快速生成对抗样本的方法[4]。在局部攻击方面，[Brown 等](https://arxiv.org/abs/1712.09665v2)提出对抗补丁，通过优化一块可放置于不同场景中的图案影响分类模型的输出[5]。[Thys 等](https://openaccess.thecvf.com/content_CVPRW_2019/papers/CV-COPS/Thys_Fooling_Automated_Surveillance_Cameras_Adversarial_Patches_to_Attack_Person_Detection_CVPRW_2019_paper.pdf)进一步研究了面向行人检测的可打印补丁，说明局部图案能够影响检测器对真实目标的检出[6]。这些工作使对抗攻击研究从整幅图像的扰动拓展到具有位置和面积约束的局部图案，也促使研究者关注补丁在图像变换和实际拍摄条件下的有效性。

面向航拍检测，Lian 等提出 [AP-PA](https://arxiv.org/abs/2210.16765) 方法，将尺度变化和物理条件变化纳入补丁优化，并比较了目标内、目标外放置补丁及不同检测器之间的攻击表现[7]。[Tang 等](https://www.sciencedirect.com/science/article/pii/S0925231223002989)利用模型中间输出设计补丁优化目标，研究了航拍检测中的攻击效果与优化效率[8]。后续研究还涉及诱导检测器产生[虚假目标的补丁攻击](https://www.sciencedirect.com/science/article/abs/pii/S0925231224002029)[9]，以及面向遥感目标检测的[伪装涂层攻击](https://doi.org/10.1109/TGRS.2025.3584972)[10]。相关研究表明，攻击目标、扰动形式和模型访问条件会影响实验设计，不能仅以单张图像中检测框的变化概括方法的整体效果。

本课题以增加飞机目标漏检为主要研究目标，重点评价数字域局部补丁对航拍检测性能的影响。已有方法已考虑尺度适应和跨模型迁移，因此本研究将先建立可靠的检测与攻击基线，再分析具体条件下的有效性与失效原因。实验中特别关注补丁图案分辨率、实际覆盖比例和目标尺度的区别，并通过随机补丁对照，考察普通局部覆盖与优化图案产生的影响。

开展本课题，有助于认识航拍目标检测模型在局部干扰下的性能边界，为后续鲁棒性改进提供可核查的实验依据。同时，研究过程能够将目标检测原理、梯度优化、数据处理和实验评价贯通起来，提高模型复现、实验设计与证据分析能力。

## 二、研究的主要内容及预期目标

研究对象拟选取公开航拍数据集中的飞机图像及标注，以一种 YOLO 系列检测器为主要攻击对象，参考 AP-PA 开展数字域对抗补丁实验。首轮工作集中于一个主数据集和一个主模型，在基础实验稳定后开展跨模型验证。

研究内容包括四个方面。

1. 学习经典目标检测方法并建立检测基线。结合 [YOLOv5 官方实现](https://github.com/ultralytics/yolov5/tree/v7.0)学习图像预处理、网络预测、检测框筛选与训练评价流程[11]，以 Faster R-CNN 作为原理对照。核对数据、类别和权重的适配关系，按需要训练或微调检测器，保存干净图像的检测输出与评价结果。
2. 实现局部对抗补丁的生成与测试。在固定检测器参数的条件下，根据检测输出计算攻击损失，通过反向传播更新补丁像素。记录补丁变换、面积预算、放置位置和优化设置，形成能够重复运行的训练与评价流程。
3. 分析攻击效果及主要影响因素。在统一条件下比较干净图像、随机补丁和优化补丁。优先围绕尺度条件开展系统分析，其他因素采用明确的固定设置或必要的核查实验，结合方法组成安排消融与失败案例分析。
4. 评价跨模型迁移能力。将源模型上生成的补丁固定后用于另一检测器，在目标模型上重新建立干净基线，分析攻击效果随检测器变化的情况。

预期形成一套包含数据划分、环境配置、模型权重记录、补丁训练、检测输出和指标计算的实验流程，获得三组基本对照及重点因素、迁移实验的定量结果，明确所研究补丁在选定条件下的有效性与局限。在此基础上完成毕业论文，并整理相应的实验配置、图表和结果记录。研究结论以独立测试为依据，重点说明有效条件、失效情形及其证据。

## 三、研究方案（思路）

研究按照“检测器基础与数据准备—干净基线—补丁优化—验证分析—配置冻结与最终测试”的顺序展开。

首先，结合论文图表和官方代码理解目标检测的主要过程，重点掌握输入图像、预测框、类别分数和后处理之间的关系。以 YOLOv5s 作为首轮学习与实现的候选，核对其版本与 AP-PA 参考流程的兼容性，再确定正式实验配置。数据从 RSOD、DOTA 等公开数据集中选择，检查图像、类别与标注，统一坐标和评价形式。训练、验证、测试按原始图像或场景划分，裁剪样本继承原图划分。检测器训练与补丁优化分别记录样本用途，避免测试信息进入参数选择过程。

其次，建立能够正常检测飞机的干净基线。核对预训练权重与目标类别的对应关系，按数据适配需要开展训练或微调。先检查单张图像中的标注与预测是否一致，再在验证集上评价模型，记录权重、输入尺寸、置信度阈值、非极大值抑制设置和标注匹配规则。若基线存在明显异常，优先排查数据与模型适配问题，再进入攻击分析。

在补丁生成阶段，主实验采用可访问源检测器结构与参数的白盒设置，依据参考方法配置攻击损失及相关约束。优化中固定检测器参数，保持补丁到检测输出的可微计算路径，更新跨图像使用的共享补丁。训练中加入缩放、旋转和亮度等变换，记录补丁原始分辨率、实际覆盖大小及位置规则。补丁面积比例注明所用分母，模型、输入和补丁设置的调整均保存为独立配置，并说明与参考方法的差异。

攻击评价采用干净图像、随机补丁和优化补丁三组对照。随机与优化补丁保持相同的覆盖预算、位置规则和评价变换，三组采用共同的数据、权重、预处理与评价口径，按统一类别及 IoU 条件进行一对一匹配。主要指标为飞机类别平均精度（AP）、固定阈值下的召回率和漏检型攻击成功率。攻击成功率统计干净条件下正确检出的目标中，加入补丁后发生漏检的比例，分母为零时标记为无法计算。AP 所用的候选分数范围、匹配 IoU 阈值与固定阈值可视化设置分别说明，避免筛选条件混杂。

尺度分析明确每项实验的自变量与固定量。目标尺度分组时固定检测器输入设置、补丁覆盖比例和位置规则，比较不同大小目标上的攻击表现。图像缩放实验记录模型预处理后目标与补丁的像素大小，区分最终尺度变化和重采样造成的细节变化。若多个条件同时改变，将其作为综合条件报告，并通过补充对照检查可能原因。对关键结果采用多个随机种子重复验证，保留波动和失败记录；对于稳定出现的失效现象，结合文献提出可检验解释，并检查其成立条件。

迁移评价固定源模型生成的补丁，目标模型不向补丁选择或优化提供反馈，并依据目标模型的干净检测结果重新确定攻击成功率的统计集合。开发、调参与候选解释筛选使用训练和验证材料，最终测试在方法、配置和预定分析冻结后统一进行。论文图表由保存的原始输出生成，结论限定于实际采用的数据、模型和数字域评价条件。

运行预算依据本地小批量预跑确定，记录显存峰值和耗时，再设置输入尺寸、批量大小与训练预算。若进度受环境或模型适配影响，优先压缩非核心扩展配置，保留基本对照、重点因素和独立测试，具体任务范围调整与导师确认。

## 四、论文进度安排

拟自开题后按 16 周组织研究，具体起止日期根据学校后续安排调整。文献笔记、方法说明和实验记录随研究同步整理。

| 阶段 | 主要工作与阶段成果 |
| --- | --- |
| 第 1—2 周 | 阅读目标检测与对抗补丁文献，学习经典检测器的基本原理和关键代码，明确课题边界，完善开题材料。 |
| 第 3—4 周 | 核对独立环境与 GPU 依赖，选定主数据集，完成标注检查、数据划分和单张图像推理，测算小批量运行的显存与耗时，保存环境与数据说明。 |
| 第 5—6 周 | 完成检测器适配、必要的训练或微调，建立验证集干净检测基线，确定并记录模型及评价口径。 |
| 第 7—8 周 | 跑通参考补丁优化流程，开展小规模训练，完成验证集三组基本对照，检查配置、日志和输出的对应关系。 |
| 第 9—10 周 | 围绕尺度条件开展重点分析，检查失败案例，结合文献验证候选解释，完成必要的消融或补充对照。 |
| 第 11—12 周 | 建立另一检测器的基线并核对迁移评价流程，补充关键重复实验，冻结方法、模型、补丁选择和最终评价方案。 |
| 第 13—14 周 | 统一执行独立测试，汇总指标与对照图表，分析适用范围和局限，完成论文初稿。 |
| 第 15—16 周 | 根据导师意见修改论文，安排必要的补充核查，复核图表、引用和实验记录，整理研究材料，准备答辩。 |

## 五、主要参考文献

[1] REN S, HE K, GIRSHICK R, et al. Faster R-CNN: Towards real-time object detection with region proposal networks[J]. IEEE Transactions on Pattern Analysis and Machine Intelligence, 2017, 39(6): 1137-1149. DOI: [10.1109/TPAMI.2016.2577031](https://doi.org/10.1109/TPAMI.2016.2577031).

[2] REDMON J, DIVVALA S, GIRSHICK R, et al. You only look once: Unified, real-time object detection[C]//2016 IEEE Conference on Computer Vision and Pattern Recognition. 2016: 779-788. DOI: [10.1109/CVPR.2016.91](https://doi.org/10.1109/CVPR.2016.91).

[3] XIA G S, BAI X, DING J, et al. DOTA: A large-scale dataset for object detection in aerial images[C]//2018 IEEE/CVF Conference on Computer Vision and Pattern Recognition. 2018: 3974-3983. DOI: [10.1109/CVPR.2018.00418](https://doi.org/10.1109/CVPR.2018.00418).

[4] GOODFELLOW I J, SHLENS J, SZEGEDY C. Explaining and harnessing adversarial examples[C]//International Conference on Learning Representations. 2015. [原文](https://arxiv.org/abs/1412.6572).

[5] BROWN T B, MANÉ D, ROY A, et al. Adversarial patch[EB/OL]. (2018-05-17)[2026-12-06]. [arXiv:1712.09665v2](https://arxiv.org/abs/1712.09665v2).

[6] THYS S, VAN RANST W, GOEDEMÉ T. Fooling automated surveillance cameras: Adversarial patches to attack person detection[C]//2019 IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops. 2019: 49-55. DOI: [10.1109/CVPRW.2019.00012](https://doi.org/10.1109/CVPRW.2019.00012).

[7] LIAN J, MEI S, ZHANG S, et al. Benchmarking adversarial patch against aerial detection[J]. IEEE Transactions on Geoscience and Remote Sensing, 2022, 60: 1-16. DOI: [10.1109/TGRS.2022.3225306](https://doi.org/10.1109/TGRS.2022.3225306).

[8] TANG G, JIANG T, ZHOU W, et al. Adversarial patch attacks against aerial imagery object detectors[J]. Neurocomputing, 2023, 537: 128-140. DOI: [10.1016/j.neucom.2023.03.050](https://doi.org/10.1016/j.neucom.2023.03.050).

[9] TANG G, YAO W, JIANG T, et al. Adversarial patch-based false positive creation attacks against aerial imagery object detectors[J]. Neurocomputing, 2024, 579: 127431. DOI: [10.1016/j.neucom.2024.127431](https://doi.org/10.1016/j.neucom.2024.127431).

[10] JIA R, HE R, YUE P, et al. CCA: A novel camouflage coating attack on object detectors in remote sensing images[J]. IEEE Transactions on Geoscience and Remote Sensing, 2025, 63: 1-16. DOI: [10.1109/TGRS.2025.3584972](https://doi.org/10.1109/TGRS.2025.3584972).

[11] ULTRALYTICS. YOLOv5: v7.0[EB/OL]. [2026-12-06]. [官方源码](https://github.com/ultralytics/yolov5/tree/v7.0).
