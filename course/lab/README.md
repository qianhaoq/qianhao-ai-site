# 实验怎么跑

[第一课](../课程/01-模型怎样学习.md) · [学习进度](../学习进度.md) · [12 周计划](../学习计划.md) · [实验记录模板](../实验记录.md)

解压后，在包含 `lab` 文件夹的目录打开终端，执行下面的命令。第一课不需要装第三方包。运行小 GPT 时，`uv` 首次可能联网获取 Python、PyTorch 和 NumPy。三个 GPT 实验都使用本地 CPU 与自造文本，从随机参数开始，不下载预训练权重。

先安装 Python 3。运行 GPT 实验前，按 [uv 安装说明](https://docs.astral.sh/uv/getting-started/installation/) 准备好 `uv`。

## 复现网页上的三个演示

[next_token.py](next_token.py) 用 12 条短句训练一个单层、单头的 Transformer。词表中有 13 个词元，向量宽度为 8，一共 760 个可训练参数。每种动物有四条句子，其中三条接同一种食物，第四条换一种。试着预测把“小猫”换成“熊猫”后，什么最可能排第一。

```sh
uv run --python 3.12 lab/next_token.py
```

脚本从随机参数出发，打印不同步数的平均交叉熵和“鱼”的概率，再比较三种前文，最后逐步生成一句话。把 `for alternative in (0, 0, 0, 1)` 改成 `for alternative in (0, 1, 1, 1)`，重新训练，观察哪一种食物上升到第一名。

## 先看两个数字怎样改变

[lesson01.py](lesson01.py) 只保留“融、变”两个候选，学习率为 1。所有命令都重新初始化，观察第二个“慢”之后的位置。

```sh
python3 lab/lesson01.py --melt 8 --steps 1
python3 lab/lesson01.py --melt 8 --steps 20
python3 lab/lesson01.py --melt 2 --steps 1
```

`--melt` 在 1 到 9 之间，表示十句中有几句接“融化了。”。`--steps` 指参数更新次数，第 0 行是训练之前的状态。观察右侧梯度，解释下一步的分数变化。

**可选的三道自测**　运行 `python3 lab/quiz01.py`，输入 A、B 或 C。每题即时反馈，答完三题才在[学习进度](../学习进度.md)末尾追加一条本地记录。按 q 或中断会退出，不写成绩。每周验收单独记录。

## 再看共享参数的 GPT 怎样学习

[ice_gpt.py](ice_gpt.py) 对十条完整文本的所有下一字位置计算损失。两层、四头、宽度 32。留意全句损失和第二个“慢”所在位置的损失，它们有不同分母。

```sh
uv run --python 3.12 lab/ice_gpt.py --melt 8
uv run --python 3.12 lab/ice_gpt.py --melt 5
uv run --python 3.12 lab/ice_gpt.py --melt 2
```

[recall_colors.py](recall_colors.py) 复用上面的 GPT 架构。仅改变测试时人名的位置，比较原句式和改写后的命中数。可选用 `--seed 7` 或 `--seed 123` 重跑。

```sh
uv run --python 3.12 lab/recall_colors.py
```

冰块和颜色实验只打印训练和评估结果，不会保存模型。完整说明和对照数据见[综合讲义第 03 节](../从零理解大语言模型.md)。第 7 周练习自己实现训练和保存。
