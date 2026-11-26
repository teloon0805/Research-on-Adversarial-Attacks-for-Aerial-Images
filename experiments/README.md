# 实验运行记录

首次真实运行前，复制 [run-template.json](run-template.json)，填写数据、模型、补丁和评价设置。模板中的 `null` 表示待填字段。

建议每次运行使用独立编号，例如 `2026-11-26-clean-yolo-01`。此处编号仅展示命名格式。

## 一次运行的材料

```text
运行编号/
├── config.json
├── environment.txt
├── dataset-split.txt
├── predictions.json
├── metrics.json
├── figures/
└── training-log.txt
```

按实际运行类型保存对应材料。大体积原始输出放入本地 `runs/`，将可公开的配置、摘要、图表和文件校验信息整理回本目录。

## 结果填写顺序

1. 保存数据、权重和代码版本。
2. 冻结干净、随机补丁与优化补丁的共同评价设置。
3. 保存真实推理输出并执行一致的匹配与指标计算。
4. 从保存的输出生成表格和图像。
5. 在论文中引用对应的运行编号。

分数教学演示的导出文件使用 `teaching_demo` 标记，真实运行记录的 `record_type` 使用 `model_experiment`。

当前真实实验登记状态为待开展。
