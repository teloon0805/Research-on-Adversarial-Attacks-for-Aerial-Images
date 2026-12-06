# 开题参考文献核验说明

本次核验日期为 2026-12-07。开题报告保留 10 篇学术文献，已逐项核对题名、作者、发表来源、年份，以及可用的卷期、页码或文章号。8 篇具有期刊或会议 DOI 的文献与出版方提交至 Crossref 的登记信息一致；另外 2 篇通过作者所在机构的论文记录及 arXiv 记录核对。

文献存在性与书目信息核验不等于已逐篇精读全文。正文中的方法说明依据已查阅的原文或摘要，未使用未核实的性能数据。核验凭据另存于文献来源记录，开题报告采用无表格、无链接的填写格式。

## [1] Lian 等：航拍检测对抗补丁

Benchmarking Adversarial Patch Against Aerial Detection。作者为 Jiawei Lian、Shaohui Mei、Shun Zhang、Mingyang Ma。期刊为 IEEE Transactions on Geoscience and Remote Sensing，2022 年第 60 卷，1–16 页，文章号 5634616。DOI：10.1109/TGRS.2022.3225306。

出版登记、arXiv 记录与所提供的期刊原文一致。已核对摘要、方法、实验设置及结论。本项目以该文为主要参考，重点借鉴补丁优化、尺度与图像变换、对照实验及迁移评价；数字域研究范围单独界定。期刊版为 16 页，不能直接套用预印本页面所列页数。

## [2] Ren 等：Faster R-CNN

Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks。作者为 Shaoqing Ren、Kaiming He、Ross Girshick、Jian Sun。期刊为 IEEE Transactions on Pattern Analysis and Machine Intelligence，2017 年，39 卷 6 期，1137–1149 页。DOI：10.1109/TPAMI.2016.2577031。

作者、来源及卷页与出版登记一致。本报告引用 2017 年期刊版；2015 年会议版属于另一条书目记录。用途是说明候选区域与两阶段检测思路。

## [3] Redmon 等：初代 YOLO

You Only Look Once: Unified, Real-Time Object Detection。作者为 Joseph Redmon、Santosh Divvala、Ross Girshick、Ali Farhadi。发表于 CVPR 2016，779–788 页。DOI：10.1109/CVPR.2016.91。

题名、作者、会议、年份与页码均与出版登记一致。该文用于说明初代 YOLO 的整体检测思路；YOLOv5 的结构、损失和版本细节需要依据实际实现单独说明。

## [4] Xia 等：DOTA 数据集

DOTA: A Large-Scale Dataset for Object Detection in Aerial Images。第一作者为 Gui-Song Xia，后续作者包括 Xiang Bai、Jian Ding 等。发表于 CVPR 2018，3974–3983 页。DOI：10.1109/CVPR.2018.00418。

作者、会议、年份及页码与出版登记一致。用途是说明航拍数据的多尺度、多方向特点与数据基础；引用该文不代表已确定使用某一版本或某种标注处理方式。

## [5] Goodfellow 等：对抗样本基础

Explaining and Harnessing Adversarial Examples。作者为 Ian J. Goodfellow、Jonathon Shlens、Christian Szegedy。发表于 ICLR 2015，arXiv 编号为 1412.6572。

Google Research 论文记录明确列出 ICLR 2015，与 arXiv 题名及作者相符。其预印本首次公开于 2014 年，正式会议引用采用 2015 年。用途是说明对抗样本敏感性及快速生成方法。

## [6] Brown 等：Adversarial Patch

Adversarial Patch。作者为 Tom B. Brown、Dandelion Mané、Aurko Roy、Martín Abadi、Justin Gilmer。arXiv 编号为 1712.09665，首次提交于 2017-12-27，v2 修订于 2018-05-17。

作者机构论文记录将该工作列为 NIPS Workshop 2017；报告明确引用 2018 年修订的 v2 预印本，按研究报告著录，不虚构正式期刊、卷期或页码。其研究对象为分类模型，不能直接把其结果写成航拍检测结果。

## [7] Thys 等：行人检测对抗补丁

Fooling Automated Surveillance Cameras: Adversarial Patches to Attack Person Detection。作者为 Simen Thys、Wiebe Van Ranst、Toon Goedemé。发表于 CVPR Workshops 2019，49–55 页。DOI：10.1109/CVPRW.2019.00012。

题名、来源、年份及页码与出版登记一致。作者姓氏中的 Van Ranst 及 Goedemé 按论文署名保留，登记系统中存在拆分及重音简化。用途是说明可打印补丁对行人检测的影响。

## [8] Tang 等：航拍检测补丁攻击

Adversarial Patch Attacks against Aerial Imagery Object Detectors。作者为 Guijian Tang、Tingsong Jiang、Weien Zhou、Chao Li、Wen Yao、Yong Zhao。发表于 Neurocomputing，2023 年第 537 卷，128–140 页。DOI：10.1016/j.neucom.2023.03.050。

出版方页面与登记信息一致。摘要说明采用模型中间输出构造补丁优化目标。正文据此介绍优化思路，未转述未经核对的性能数值。

## [9] Tang 等：虚假目标生成攻击

Adversarial Patch-Based False Positive Creation Attacks against Aerial Imagery Object Detectors。作者为 Guijian Tang、Wen Yao、Tingsong Jiang、Yong Zhao、Jialiang Sun。发表于 Neurocomputing，2024 年第 579 卷，文章号 127431。DOI：10.1016/j.neucom.2024.127431。

出版方页面与登记信息一致。127431 为文章号。该文用于介绍诱导虚假目标的相关方向，与本项目漏检攻击的目标区别需要保留。

## [10] Jia 等：遥感检测伪装涂层攻击

CCA: A Novel Camouflage Coating Attack on Object Detectors in Remote Sensing Images。作者为 Ruiyang Jia、Ruofei He、Panyu Yue、Changhao Sun、Wei Sun。发表于 IEEE Transactions on Geoscience and Remote Sensing，2025 年第 63 卷，1–16 页。DOI：10.1109/TGRS.2025.3584972。

出版方登记确认了题名、作者、期刊、年份、卷数和页码。本轮未精读该文全文，报告仅将其作为伪装涂层攻击方向的相关研究，不据此推断具体算法细节或实验优劣。

## 软件资料的引用范围

YOLOv5 官方代码属于实现资料，本轮从开题报告主要参考文献中移除，仍可在后续论文的实验环境与复现说明中记录实际使用的版本、提交和许可。个人项目仓库用于归档研究材料，其内容不能代替原始文献支撑研究现状与方法贡献。

本页仅核验公开论文与书目信息。受限研究源码及其修改继续保存在公开资料仓库之外。
