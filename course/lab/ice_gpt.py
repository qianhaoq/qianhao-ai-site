# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["torch>=2.8,<3", "numpy>=2,<3"]
# ///
"""从随机权重训练字符级 GPT。默认 8 句“融化了。”、2 句“变小了。”。"""
import argparse
import math

import torch
from torch import nn
from torch.nn import functional as F


PREFIX = "我把冰块放到阳光下，冰块慢慢"


class Block(nn.Module):
    def __init__(self, width=32, heads=4):
        super().__init__()
        self.heads = heads
        self.norm1 = nn.LayerNorm(width)
        self.qkv = nn.Linear(width, 3 * width)
        self.out = nn.Linear(width, width)
        self.norm2 = nn.LayerNorm(width)
        self.ffn = nn.Sequential(
            nn.Linear(width, 4 * width), nn.GELU(), nn.Linear(4 * width, width)
        )

    def forward(self, x):
        b, t, d = x.shape
        q, k, v = self.qkv(self.norm1(x)).chunk(3, dim=-1)
        q, k, v = [a.reshape(b, t, self.heads, d // self.heads).transpose(1, 2)
                   for a in (q, k, v)]
        # 因果遮罩禁止当前位置看到右侧答案。每个头独立汇总信息。
        a = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        x = x + self.out(a.transpose(1, 2).reshape(b, t, d))
        return x + self.ffn(self.norm2(x))


class GPT(nn.Module):
    def __init__(self, vocab_size, context, width=32):
        super().__init__()
        self.word = nn.Embedding(vocab_size, width)
        self.pos = nn.Embedding(context, width)
        self.blocks = nn.Sequential(Block(width), Block(width))
        self.head = nn.Sequential(nn.LayerNorm(width), nn.Linear(width, vocab_size))

    def forward(self, ids):
        x = self.word(ids) + self.pos(torch.arange(ids.size(1), device=ids.device))
        return self.head(self.blocks(x))  # [句数, 位置数, 词表大小]


def main(melt=8):
    torch.manual_seed(42)
    torch.set_num_threads(1)
    # 两个续写等长，省去填充处理。训练只使用完整句子，不额外提供概率。
    texts = [PREFIX + "融化了。"] * melt + [PREFIX + "变小了。"] * (10 - melt)
    chars = sorted(set("".join(texts)))
    index = {ch: i for i, ch in enumerate(chars)}
    ids = torch.tensor([[index[ch] for ch in text] for text in texts])
    x, y = ids[:, :-1], ids[:, 1:]  # 输入和标签错开一格
    t = len(PREFIX) - 1              # 第二个“慢”所在位置
    model = GPT(len(chars), x.size(1))
    optimizer = torch.optim.AdamW(model.parameters(), lr=0.005)
    print(f"融化了 {melt} 句，变小了 {10-melt} 句。")
    print(f"句数 {len(texts)}，每句预测 {x.size(1)} 个位置，词表 {len(chars)}，"
          f"可训练参数 {sum(w.numel() for w in model.parameters()):,}")
    print("更新次数   全句平均损失   分叉位置损失     P(融)     P(变)")
    for step in range(201):
        logits = model(x)
        loss = F.cross_entropy(logits.flatten(0, 1), y.flatten())
        if step in (0, 1, 5, 10, 20, 50, 100, 200):
            with torch.no_grad():
                # 两种后缀虽然不同，分叉之前各位置的预测必须相同。
                torch.testing.assert_close(logits[0, :t+1], logits[-1, :t+1])
                probs = logits[0, t].softmax(-1)
                fork = F.cross_entropy(logits[:, t], y[:, t])
                print(f"{step:>5}       {loss.item():.5f}       {fork.item():.5f}"
                      f"    {probs[index['融']].item():7.2%}   {probs[index['变']].item():7.2%}")
        if step == 200:
            break
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        optimizer.step()

    # 梯度更新只依靠上面的逐字标签。以下统计仅用于最后的理论对照。
    freq = y[:, t].bincount().double() / len(texts)
    minimum = -sum(p * math.log(p) for p in freq.tolist() if p > 0)
    print(f"分叉位置的理论最低损失 {minimum:.5f}，全句平均下界 {minimum/x.size(1):.5f}")
    model.eval()
    with torch.no_grad():
        prompt = x[:1, :t+1]
        for _ in range(4):
            next_id = model(prompt)[:, -1].argmax(-1, keepdim=True)
            prompt = torch.cat([prompt, next_id], dim=1)
        print("贪心续写", "".join(chars[i] for i in prompt[0].tolist()))
    print("这里测的是训练语料的拟合程度，没有测新句子上的泛化能力。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--melt", type=int, choices=range(1, 10), default=8,
                        help="十句里以“融化了。”收尾的句子数，取 1 至 9，默认 8")
    main(parser.parse_args().melt)
