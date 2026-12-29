"""第 01 课小测。完整答完后才会在本目录的学习进度中追加记录。"""
from datetime import datetime
from pathlib import Path

PROGRESS = Path(__file__).resolve().parents[1] / "学习进度.md"

QUESTIONS = (
    ("标签错位", "按字训练“冰块慢慢融化。”时，第一个“慢”要预测什么？",
     ("块", "慢", "融"), "B", "目标比输入向右挪一个字。第一个“慢”预测第二个“慢”。"),
    ("梯度与损失", "五句接“融”、五句接“变”。两个分数从 0 起，整批平均梯度下降一步后会怎样？",
     ("分数不变，损失仍大于 0", "分数不变，损失等于 0", "“融”的分数一定会提高"),
     "A", "相反方向的梯度抵消了，但每个真实字的概率只有一半。平均损失约为 0.693。"),
    ("预测与生成", "固定前文与参数，模型给“融”八成概率。每次贪心选最高分，独立重来十次会怎样？",
     ("必定有八次选“融”", "概率会在生成时逐渐增大", "十次都选“融”"),
     "C", "每次贪心选择都取最大值。按分布采样才会引入随机性，十次采样也不保证正好八次。"),
)


def ask(question):
    title, stem, options, key, reason = question
    print(f"\n{title}　{stem}")
    for letter, item in zip("ABC", options):
        print(f"  {letter}  {item}")
    while True:
        answer = input("选 A / B / C，输入 q 退出 > ").strip().upper()
        if answer == "Q":
            return None
        if answer in ("A", "B", "C"):
            print("答对了。" if answer == key else f"答案是 {key}。", reason)
            return answer


def main():
    print("三道题。全部答完后追加到学习进度.md，提前退出不写入。")
    answers = []
    try:
        for item in QUESTIONS:
            answer = ask(item)
            if answer is None:
                print("本次未记录。")
                return
            answers.append(answer)
    except (EOFError, KeyboardInterrupt):
        print("\n本次未记录。")
        return

    wrong = [item[0] for item, ans in zip(QUESTIONS, answers) if ans != item[3]]
    next_step = ("回看" + "、".join(wrong)) if wrong else "做第 01 课迁移题，解释第一步为何只走一部分"
    detail = " · ".join(f"{item[0]} {ans}" for item, ans in zip(QUESTIONS, answers))
    summary = f"{3-len(wrong)}/3　{detail}。下一步，{next_step}。"
    print("\n" + summary)
    if not PROGRESS.is_file():
        print("学习进度.md 不在项目根目录，未保存。可复制上面的结果。")
        return
    stamp = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %z")
    with PROGRESS.open("a", encoding="utf-8") as stream:
        stream.write(f"\n- {stamp}　{summary}\n")
    print("结果已追加到学习进度.md，周验收状态保持不变。")


if __name__ == "__main__":
    main()
