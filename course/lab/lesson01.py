"""第一课。运行 python3 lab/lesson01.py --melt 8 --steps 20

只训练同一前文之后的两个分数。纯 Python，无第三方依赖，不写入学习进度。
"""
import argparse
import math

PREFIX = "我把冰块放到阳光下，冰块慢慢"
CHOICES = "融变"


def training_labels(melt):
    """从十条完整原文取出第二个“慢”的下一字。"""
    texts = [PREFIX + "融化了。"] * melt + [PREFIX + "变小了。"] * (10 - melt)
    labels = []
    for text in texts:
        x, y = text[:-1], text[1:]
        t = len(PREFIX) - 1
        assert x[:t + 1] == PREFIX
        labels.append(CHOICES.index(y[t]))
    return labels


def softmax(scores):
    # 同减最大值不改变概率，同时避免对很大的正数求指数。
    values = [math.exp(s - max(scores)) for s in scores]
    total = sum(values)
    return [v / total for v in values]


def measure(scores, labels):
    """先对每句话算损失和梯度，再在这十句上求均值。"""
    p = softmax(scores)
    loss = sum(-math.log(p[y]) for y in labels) / len(labels)
    # 每个候选的梯度 = 预测概率 - 这个候选是否为本句答案（是 1，否 0）。
    grad = [sum(p[i] - int(i == y) for y in labels) / len(labels)
            for i in range(len(scores))]
    return p, loss, grad


def train(labels, steps):
    scores = [0.0, 0.0]   # 此处两个分数本身就是可训练参数
    for n in range(steps + 1):
        p, loss, grad = measure(scores, labels)
        yield n, scores, p, loss, grad
        if n < steps:
            scores = [s - 1.0 * g for s, g in zip(scores, grad)]  # 学习率为 1


def main(melt, steps):
    labels = training_labels(melt)
    print(f"前文 «{PREFIX}»")
    print("从原文取到的下一字", " ".join(CHOICES[y] for y in labels))
    print("每行是已更新 n 次后的状态。梯度用于下一次更新。")
    print("  n   分数 [融, 变]      P(融)   P(变)   平均损失     梯度 [融, 变]")
    for n, z, p, loss, g in train(labels, steps):
        if n in {0, 1, 2, 5, 10, 20, steps}:
            print(f"{n:3}  [{z[0]:+6.3f},{z[1]:+6.3f}]   {p[0]:6.2%}  {p[1]:6.2%}"
                  f"   {loss:.5f}    [{g[0]:+7.4f},{g[1]:+7.4f}]")
    print("只预测这一个位置的两个候选。完整 GPT 还要从上下文算出每个位置的词表分数。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--melt", type=int, choices=range(1, 10), default=8,
                        help="10 句中接“融化了。”的句数，默认 8")
    parser.add_argument("--steps", type=int, default=20, help="更新次数，默认 20")
    args = parser.parse_args()
    if not 0 <= args.steps <= 10000:
        parser.error("--steps 须在 0 到 10000 之间")
    main(args.melt, args.steps)
