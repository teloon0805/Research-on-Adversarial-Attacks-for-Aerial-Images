# 数据与标注入门

学习日期为 2026-11-27。本单元使用 DOTA 官方开发工具仓库中的 `P1088` 示例，认识图像、标注和训练测试划分。

## 一张图片和一份标注

![DOTA 官方开发工具中的机场示例 P1088](https://raw.githubusercontent.com/CAPTAIN-WHU/DOTA_devkit/master/example/images/P1088.png)

| 文件 | 保存的信息 | 来源 |
| --- | --- | --- |
| `P1088.png` | 图像像素，呈现飞机、地面和车辆等画面 | [官方示例图片](https://github.com/CAPTAIN-WHU/DOTA_devkit/blob/master/example/images/P1088.png) |
| `P1088.txt` | 每个已标注目标的类别、位置和难度标记 | [对应标注](https://github.com/CAPTAIN-WHU/DOTA_devkit/blob/master/example/labelTxt/P1088.txt) |

标注提供用于训练和评价的参考答案。标注文件中的类别与坐标能够转换为画在图片上的目标框。

## 对应文件中的一条真实标注

```text
1033 545 948 547 949 490 1032 490 plane 0
```

`plane` 表示飞机，前八个数表示四个角点的位置，末尾的 `0` 是难度标记。DOTA 使用四角点表示目标框，格式说明见 [官方数据页](https://captain-whu.github.io/DOTA/dataset.html)。当前先理解类别和位置，后续接入 YOLO 时再核对格式转换。

## 本地核对结果

图片尺寸为 1599 × 1903 像素。对应标注中有 22 个飞机、9 个小型车辆和 3 个大型车辆目标，共 34 个目标。

原始样本保存在本地 `data/raw/dota-example/`，获取来源和 SHA-256 校验值记录在 [样本来源记录](../assets/dota-p1088-source.json)。仓库文档通过上游链接引用图片和标注。

## 训练与测试的作用

补丁训练使用选定的训练图像，根据检测反馈反复更新补丁像素。最终测试使用独立图像，观察补丁对训练中未使用过的图片是否仍然有效。

正式实验还需要验证数据来选择配置，具体划分按 [实验评价约定](../experiments/protocol.md)执行。本单元示例用于理解数据结构，其样本数量和标签统计属于数据检查结果。

## 问答记录

如果一张图片既用于训练补丁，又用来测试这块补丁，为什么在这张图片上表现良好，还不足以说明它换到其他图片后也有效？

用户回答为“因为 无法证明他的泛化能力”。当前能够用泛化能力解释独立测试的作用。补丁在训练图像上的结果提供该图像内的效果证据，使用未参与优化的图像进行评价，可以进一步检查换图后的效果。

本单元入门问答完成，后续结合实际数据划分继续巩固。下一单元进入 [评价指标](2026-11-27-evaluation.md)。

## 素材来源

- [DOTA 官方开发工具示例目录](https://github.com/CAPTAIN-WHU/DOTA_devkit/tree/master/example)
- [DOTA 图像来源、使用条件与标注格式](https://captain-whu.github.io/DOTA/dataset.html)

DOTA 官方页面将数据及标注的用途限定为学术研究，并说明了图像来源与相关使用条件。本单元按官方来源保留引用信息。
