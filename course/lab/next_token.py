# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["torch>=2.8,<3", "numpy>=2,<3"]
# ///
"""复现 qianhao.ai 的预测、训练与生成演示。CPU，单层单头，760 个参数。"""
import math

import torch
from torch.nn import functional as F


WORDS = "小猫 熊猫 小兔 喜欢 吃 鱼 鸡肉 竹子 竹笋 胡萝卜 青菜 。 结束".split()
WIDTH = 8
STEPS = 100


def initialize(seed=7):
    """按固定顺序初始化矩阵，使不同平台上的第一批输入与权重一致。"""
    def matrix(rows, cols, scale):
        nonlocal seed
        numbers = []
        for _ in range(rows * cols):
            seed = (seed * 16807) % 2147483647
            numbers.append((2 * seed / 2147483647 - 1) * scale)
        return torch.nn.Parameter(torch.tensor(numbers, dtype=torch.float64).view(rows, cols))

    return {
        "token": matrix(len(WORDS), WIDTH, 0.32),
        "position": matrix(5, WIDTH, 0.32),
        "query": matrix(WIDTH, WIDTH, 0.4),
        "key": matrix(WIDTH, WIDTH, 0.4),
        "value": matrix(WIDTH, WIDTH, 0.4),
        "project": matrix(WIDTH, WIDTH, 0.4),
        "up": matrix(16, WIDTH, 0.4),
        "down": matrix(WIDTH, 16, 0.28),
        "readout": matrix(len(WORDS), WIDTH, 0.18),
    }


def norm(x):
    return x * torch.rsqrt(x.square().mean(dim=-1, keepdim=True) + 1e-5)


def forward(weights, ids):
    """输入形状为 [句数, 长度]，返回各位置在 13 个候选上的原始分数。"""
    length = ids.size(1)
    x = weights["token"][ids] + weights["position"][:length]
    z = norm(x)
    q, k, v = (F.linear(z, weights[key]) for key in ("query", "key", "value"))
    scores = (q @ k.transpose(-1, -2)) / math.sqrt(WIDTH)
    future = torch.ones(length, length, dtype=torch.bool).triu(1)
    attention = scores.masked_fill(future, -torch.inf).softmax(dim=-1)
    x = x + F.linear(attention @ v, weights["project"])
    hidden = torch.tanh(F.linear(norm(x), weights["up"]))
    x = x + F.linear(hidden, weights["down"])
    return F.linear(norm(x), weights["readout"])


def main():
    torch.set_num_threads(1)
    weights = initialize()
    print("可训练参数", sum(p.numel() for p in weights.values()))
    # 三种动物各四句。每组前三句吃同一种食物，第四句换另一种。
    data = torch.tensor([
        [animal, 3, 4, 5 + 2 * animal + alternative, 11, 12]
        for animal in range(3) for alternative in (0, 0, 0, 1)
    ])
    inputs, targets = data[:, :-1], data[:, 1:]
    optimizer = torch.optim.Adam(weights.values(), lr=0.04)
    print("更新次数    平均损失    小猫喜欢吃 → 鱼")
    for step in range(STEPS + 1):
        logits = forward(weights, inputs)
        loss = F.cross_entropy(logits.flatten(0, 1), targets.flatten())
        if step in (0, 1, 5, 10, 20, 50, 100):
            fish = logits[0, 2].softmax(-1)[5].item()
            print(f"{step:>6}      {loss.item():.6f}     {fish:.2%}")
        if step == STEPS:
            break
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        optimizer.param_groups[0]["lr"] = 0.04 * (0.55 + 0.45 * math.cos(math.pi * step / STEPS))
        optimizer.step()

    with torch.no_grad():
        print("\n只换第一个词元，比较概率最高的两个候选。")
        for animal in range(3):
            prompt = torch.tensor([[animal, 3, 4]])
            probs = forward(weights, prompt)[0, -1].softmax(-1)
            values, indices = probs.topk(2)
            print(WORDS[animal], *(f"{WORDS[i]} {v:.2%}" for i, v in zip(indices, values)))

        print("\n逐次选最高分，读到结束标记就停。")
        ids = [0]
        for _ in range(5):
            probs = forward(weights, torch.tensor([ids]))[0, -1].softmax(-1)
            chosen = probs.argmax().item()
            print("".join(WORDS[i] for i in ids), "→", WORDS[chosen], f"{probs[chosen]:.2%}")
            if WORDS[chosen] == "结束":
                break
            ids.append(chosen)


if __name__ == "__main__":
    main()
