# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["torch>=2.8,<3", "numpy>=2,<3"]
# ///
"""同一个 GPT 架构能利用较早的一个字吗？只在未见过的人名与容器组合上评分。"""
import argparse
from collections import Counter

import torch
from torch.nn import functional as F

from ice_gpt import GPT


def examples(held_out):
    names = ("小明", "小宁", "小文", "小林", "小美", "小雨", "小花", "小乐")
    boxes = ("纸盒", "木箱", "布袋", "竹篮")
    for i, name in enumerate(names):
        for j, box in enumerate(boxes):
            # 先按“人名、容器”分组，再展开颜色。每组的四个颜色留在同一侧。
            if (j == i % len(boxes)) != held_out:
                continue
            for color in "红黄蓝绿":
                yield f"{name}把{color}球放进{box}。打开{box}，里面的球是", color


def main(seed=42):
    torch.manual_seed(seed)
    torch.set_num_threads(1)
    train, test = list(examples(False)), list(examples(True))
    assert set(train).isdisjoint(test)
    texts = [prompt + color + "色。" for prompt, color in train]
    vocab = sorted(set("".join(texts)))
    ids = {c: i for i, c in enumerate(vocab)}

    def encode(lines):
        return torch.tensor([[ids[c] for c in line] for line in lines])

    # 如果只看最后六个字，所有前文完全相同，只能固定猜一个颜色。
    assert len({prefix[-6:] for prefix, _ in train + test}) == 1
    guess = Counter(c for _, c in train).most_common(1)[0][0]
    baseline = sum(c == guess for _, c in test)
    print(f"训练 {len(train)} 句，留出 {len(test)} 句，末六字基线 {baseline}/{len(test)}")

    data = encode(texts)
    x, y = data[:, :-1], data[:, 1:]
    model = GPT(len(vocab), x.size(1))
    optimizer = torch.optim.AdamW(model.parameters(), lr=0.005)
    for _ in range(100):
        logits = model(x)
        loss = F.cross_entropy(logits.flatten(0, 1), y.flatten())
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        optimizer.step()

    # 只喂到“是”字为止，检查最后一个位置预测的颜色。答案在评分时才参与比较。
    model.eval()
    with torch.no_grad():
        probs = model(encode([prefix for prefix, _ in test]))[:, -1].softmax(-1)
    predictions = [vocab[i] for i in probs.argmax(-1).tolist()]
    hits = sum(p == target for p, (_, target) in zip(predictions, test))
    print(f"完整前文的 GPT 命中 {hits}/{len(test)}")
    for (prompt, target), p, row in zip(test[:4], predictions, probs):
        print(f"{prompt}__  预测 {p}，真实 {target}，真实字概率 {row[ids[target]]:.2%}")
    # 让人名从第一句移到第二句。所有字、长度、问题和正确答案保持一致。
    moved = [prefix[2:].replace("。", "。" + prefix[:2]) for prefix, _ in test]
    assert all(Counter(a) == Counter(b) for (a, _), b in zip(test, moved))
    with torch.no_grad():
        other = model(encode(moved))[:, -1].argmax(-1).tolist()
    matches = sum(vocab[i] == gold for i, (_, gold) in zip(other, test))
    print("改动语序", moved[0] + "__")
    print(f"同一模型改语序后命中 {matches}/{len(test)}")
    print("这里只评测两个句式。固定模板内的新组合和换语序后的表现需要分开报告。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42, help="随机初始化种子，默认 42")
    main(parser.parse_args().seed)
