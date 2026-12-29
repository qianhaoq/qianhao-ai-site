# 钱浩 / Qian Hao

> qianhao.ai 首页的 Markdown 版，方便 AI 和脚本读取。内容与 <https://qianhao.ai/> 保持一致。

我是钱浩，在上海，把 AI 做成手边的原生工具：做公开可用的 AI 与日常产品，把工具本身整理成可交互的 A2UI 视图，也持续维护开源小工具、AI DevFlow Weekly 周刊与个人博客。

## 公开产品

- [Dota2.ai](https://dota2.ai)：粘贴比赛编号，选择你玩的英雄，得到两三件最值得改的事：每一条先向你提问，附上它依据的数据，也说明数据无法证明的部分。网页 / CLI / API。[示例复盘](https://dota2.ai/r/9091400302) · [源码](https://github.com/qianhaoq/dota2.ai)
- [千浩翻译 Kilocean Translate](https://chromewebstore.google.com/detail/lmdbhjngjhlgbpmbjfffegjalchblpke)：Chrome / Edge 扩展，用你自己的 DeepSeek 或 Kimi API Key 渐进式翻译网页，按段落双语对照，并自动跟译新加载的内容。Key 只存在本机，无登录、无会员墙。[源码](https://github.com/qianhaoq/kilocean-translate)
- [拼好运 · 好运贴](https://pinhaoyun.com)：微信小程序，每日撕日历：一句小话、一个小动作和一枚贴纸，月底合成月度日历本长图。
- [求职聚合](https://jobs.qianhao.ai)：面向中文开发者与 AI 从业者的远程、兼职岗位聚合。

## 开源与实验

### 近期实验（2026.11）

- [DSH Dota 教练插件](https://github.com/qianhaoq/qh-dsh-dota-coach)：基于录像证据复盘，用本地记忆积累经验，每次只练一个目标。TypeScript。
- [个人语音 Agent](https://github.com/qianhaoq/qh-personal-agent)：语音记事与语音助手，Android + FastAPI。

### 开源工具与支持页

- [codex-usage](https://github.com/qianhaoq/codex-usage)：Codex CLI 的 token 用量统计，零依赖。开源 · Python。
- [codexignore-gen](https://github.com/qianhaoq/codexignore-gen)：按项目技术栈生成 `.codexignore` 模板。开源 · Python。
- [devflow-gates](https://github.com/qianhaoq/devflow-gates)：可复用的 CI、密钥扫描、Codex 评审、QA 与自动合并门禁。开源 · Actions。
- [DSH 微信插件](https://github.com/qianhaoq/qh-dsh-weixin)：在微信里给本机 DeepSeek Harness 发任务并接收回复。开源 · TypeScript。
- [DuoRead](https://qianhaoq.github.io/duoread-site/)：本地 Markdown / PDF 阅读与笔记，无账号、无网络请求（隐私与支持页）。

## AI 学习计划 · 12 周从零训练中文 GPT

[课程首页与三个实验](https://qianhao.ai/#ai-plan) · [第一课](https://qianhao.ai/#ai-lesson-01) · [综合讲义](https://qianhao.ai/#ai-guide) · [16 篇论文及配套视频](https://qianhao.ai/#ai-papers) · [40 组关键词](https://qianhao.ai/#ai-glossary) · [实验说明](https://qianhao.ai/#ai-labs) · [每周进度](https://qianhao.ai/#ai-progress) · [实验记录](https://qianhao.ai/#ai-notes) · [结课清单](https://qianhao.ai/#ai-project) · [学习包 ZIP](https://raw.githubusercontent.com/qianhaoq/qianhao-ai-site/main/course/chinese-gpt.zip) · [阅读版 PDF](https://raw.githubusercontent.com/qianhaoq/qianhao-ai-site/main/course/llm-guide.pdf)

GPT 这类大语言模型是由大量可调参数组成的神经网络。它把前文切成词元（token），再给每个可能的下一个词元（next token）分配概率。训练时，原文中真实的下一个词元提供答案。模型据此计算损失，通过反向传播求出梯度，再由优化器更新参数。生成时，模型用固定的参数反复预测，把选出的词元接回前文。

网页用 12 条短句训练一个有 760 个参数的小模型，回放预测、训练与生成。给定“小猫喜欢吃”，更新 100 步后，“鱼”的概率由 9.32% 升至 73.26%，全部 60 个目标位置的平均交叉熵由 2.546 降至 0.126。固定权重，从“小猫”开始，依次贪心选出“喜欢”“吃”“鱼”“。”和结束标记。[复现代码](https://github.com/qianhaoq/qianhao-ai-site/blob/main/course/lab/next_token.py)

**终点**　用 Python 和 PyTorch 从随机参数训练自己的字符级、仅解码器的 Transformer。能独立解释一条文本怎样产生梯度，能保存、恢复、生成和评估。小模型适合观察中文句式、局部连贯性与记忆现象。通用问答、工具调用和可靠推理属于后续目标。

**学习节奏**　每周 6 小时必修，另有 0–2 小时选修，共 72–96 小时。周次代表学习进度，可以跨自然周。每周两次短课各 60 分钟、两次实践各 120 分钟。视频、阅读和做笔记均计入时间。完成一周时，在[学习进度](https://qianhao.ai/#ai-progress)留下一条可核对的证据，记录还不会的地方。某周卡住时优先重做最小例子。

**怎么用已有基础**　Python 的切片、字典、类可以边写边学。线性代数放到矩阵乘法，微积分放到反向传播，概率放到损失函数。先自己写标签、梯度、掩码、训练和生成这五处核心逻辑，再让 Codex 或 Claude Code 给反例、做代码审查。

### 读什么，看什么

编号对应[综合讲义第 06 节](https://qianhao.ai/#ai-papers)中的论文、原文链接、视频时间和自测题。每篇先读指定图或段落。首轮精读 **01、04、05、09、13**，其余用来回答当周问题。综合讲义末页的练习可用于复习，和本计划中重合的内容只做一次。

| 材料 | 选看范围 |
| --- | --- |
| 吴恩达 [C1 神经网络与深度学习](https://www.coursera.org/learn/neural-networks-deep-learning) | 第 2 单元的梯度下降、计算图、向量化，第 3 单元的非线性与反传 |
| 吴恩达 [C2 改善深层神经网络](https://www.coursera.org/learn/deep-neural-network) | 第 1 单元的数据划分与调试，第 2 单元的优化器，第 3 单元的 Softmax |
| 吴恩达 [C5 序列模型](https://www.coursera.org/learn/nlp-sequence-models) | 第 1 单元的语言模型与采样，第 2 单元的嵌入，第 4 单元的 Transformer |
| [3Blue1Brown · GPT](https://www.bilibili.com/video/BV13z421U7cs/) · [注意力](https://www.bilibili.com/video/BV1TZ421j7Ke/) | 先建立文字、向量和概率之间的直觉 |
| [Karpathy · Zero to Hero](https://github.com/karpathy/nn-zero-to-hero) | 按需要选看 makemore、micrograd、MLP、GPT、Tokenizer |
| [动手学深度学习](https://zh.d2l.ai/) · [PyTorch 基础](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) | 前者补数学和中文术语，后者对照张量、自动微分、优化循环 |

### 第一阶段　文字、概率与神经网络

#### [第 1 周　模型究竟在学什么](https://qianhao.ai/#ai-week-01)

1. **60 分钟**　完成[第一课](https://qianhao.ai/#ai-lesson-01)的 45 分钟推演，留 15 分钟做三道自测并复述一次更新。今天先到这里就可以。
2. **60 分钟**　看 C5 的语言模型与采样选段，读[语言模型](https://zh.d2l.ai/chapter_recurrent-neural-networks/language-model.html)。只拿十条冰块句，分别统计“慢”和“慢慢”之后出现的字。每条有两个“慢”，先写分母。
3. **120 分钟**　用字典重写计数程序。把三组语料比例 8/2、5/5、2/8 分别交给[两参数模型](https://github.com/qianhaoq/qianhao-ai-site/blob/main/course/lab/lesson01.py)和[两层 GPT](https://github.com/qianhaoq/qianhao-ai-site/blob/main/course/lab/ice_gpt.py)。对比同一个位置的概率与全句平均损失。读论文 [01](https://qianhao.ai/#ai-paper-01) 图 1。
4. **120 分钟**　看 3Blue1Brown 的 GPT 片段，画出“编号 → 向量 → 上下文 → 分数 → 概率”。运行[颜色实验](https://github.com/qianhaoq/qianhao-ai-site/blob/main/course/lab/recall_colors.py)，区分见过的句子、新组合和新句式。用最后 20 分钟写第一份实验记录。

**验收**　能独立为“冰块慢慢融化。”写出 6 组相邻标签，讲清为什么“融”的概率约为八成时，重复贪心续写仍可能次次都选“融”。留下三组配比的预测和观察。

**加练**　用 5 个新例句构造一个“只看最后一字会误判”的反例，并注明哪些判断需要更长的前文。

#### [第 2 周　损失如何改变一个参数](https://qianhao.ai/#ai-week-02)

1. **60 分钟**　看 [吴恩达的梯度下降](https://www.youtube.com/watch?v=uJryes5Vk1o)和[计算图](https://www.youtube.com/watch?v=hCP1vGoCdYU)。从 `a=2w, L=a²` 手算链式法则。
2. **60 分钟**　读 [Softmax 回归](https://zh.d2l.ai/chapter_linear-classification/softmax-regression.html)。从单句损失 `−ln p(正确字)` 推导“概率减标签”，再对十句话求平均。
3. **120 分钟**　自己实现稳定 Softmax、平均交叉熵、更新函数。用 `[1000,1000]` 检查数值稳定性。将两个分数同时加常数，检验预测是否变化。
4. **120 分钟**　用中心差分 `[L(z+h)−L(z−h)]/(2h)` 和 PyTorch 自动微分复核手算梯度。试用双精度和 `h=1e-5`。从两候选推广到三候选。

**验收**　提交三个梯度值的对照，包括手算、差分和自动微分。在本周小例子中最大绝对误差目标为 `1e-6` 以内。能解释求梯度和更新权重分别做了什么。

**加练**　选看 [Karpathy · micrograd](https://www.youtube.com/watch?v=VMj-3S1tku0)，为加法和乘法写极小的反向传播。

#### [第 3 周　一次输入一批句子](https://qianhao.ai/#ai-week-03)

1. **60 分钟**　补矩阵乘法、广播和索引。记住 B 是批量、T 是位置数、V 是词表大小、C 是向量宽度。看 C1 的向量化和 C5 的嵌入。
2. **60 分钟**　给十句冰块语料建字表，手写编码、解码和输入标签错位，验证 `decode(encode(text)) == text`。
3. **120 分钟**　写一个可训练二元模型。用 `nn.Embedding(V,V)` 查出每个字之后的候选分数。自己完成清梯度、前向、交叉熵、反传和更新。
4. **120 分钟**　先在后继唯一的小样本上过拟合，再切到十句语料。比较“慢”这一行学到的分布与第 1 周的一字计数结果。跟练 [Karpathy · makemore](https://www.youtube.com/watch?v=PaCmpygFfXo) 的相关片段。

**验收**　画出 `[B,T] → [B,T,V] → [B×T,V]`。解释为什么两个“慢”前的上下文不同，二元模型却只能使用同一行分数。提交一个能重复运行的训练脚本。

**加练**　更改批量大小，使用相同的已训练词元数比较结果，区分 epoch、batch 和 step。

#### [第 4 周　多读几个字能改善预测吗](https://qianhao.ai/#ai-week-04)

1. **60 分钟**　看 C1 的非线性激活和 [Karpathy · MLP](https://www.youtube.com/watch?v=TCH_1BHY58I)。画出查表、拼接、隐藏层与输出层。
2. **60 分钟**　复用颜色实验的 96 条训练句、32 条留出句。比较末尾 1 字、6 字、完整前文。先标出哪个窗口看得见颜色。
3. **120 分钟**　把 k 个字符的嵌入拼成 `[B,k×C]`，接线性层、激活函数、输出线性层。预测“是”之后的颜色。遇到未见过的计数键时用训练集的颜色频率回退。
4. **120 分钟**　对照计数基线和 MLP，记录参数量、训练命中数、留出命中数与错例。窗口越大，第一层参数也可能越多，分析时标明这个差异。

**验收**　提交一张按窗口比较的表。能说清输入不含线索、模型尚未学会、测试句式变化这三种失败原因。

**加练**　保持窗口大小，把隐藏层宽度减半，观察参数量和错误类型。

### 第二阶段　手写仅解码器的 Transformer

#### [第 5 周　注意力如何读前文](https://qianhao.ai/#ai-week-05)

1. **60 分钟**　看 3Blue1Brown 注意力及 C5 自注意力。读论文 [04](https://qianhao.ai/#ai-paper-04) 图 2 和第 3.2 节。
2. **60 分钟**　取三个位置 `[1,0]、[0,1]、[1,1]`，先令 Q、K、V 都等于这三行。算第二行点积、除以 √2、遮住第三列、做 Softmax、加权汇总。
3. **120 分钟**　用张量运算独立写单头因果注意力。核对缩放维度和 Softmax 轴，关闭随机失活，与框架实现对照。
4. **120 分钟**　只改后缀，比较所有前缀输出。再去掉掩码确认测试能发现泄漏。把这两个用例保存下来。

**验收**　可见位置权重和近似 1，未来位置权重为 0。去掉掩码后故意构造的泄漏测试会失败。能解释注意力里的 Softmax 和输出层的 Softmax 各自在哪个维度求和。

**加练**　看论文 [10](https://qianhao.ai/#ai-paper-10) 的分块图，区分算术量与显存读写量。

#### [第 6 周　把注意力组成一个完整模型](https://qianhao.ai/#ai-week-06)

1. **60 分钟**　看 C5 多头注意力与 [Karpathy 手写 GPT](https://www.youtube.com/watch?v=kCc8FmEb1nY&t=4919s)。标注 `[B,T,C] → [B,H,T,C/H]` 再拼回的过程。
2. **60 分钟**　用纸笔算嵌入、QKV、输出投影、前馈层与归一化的参数量。读论文 [05](https://qianhao.ai/#ai-paper-05) 图 1，对照论文 [06](https://qianhao.ai/#ai-paper-06) 的双向可见范围。
3. **120 分钟**　实现词元与位置嵌入、两层 Pre-LN Block、残差连接、最终归一化和词表投影。首版使用 2 层、4 头、宽度 32。为输入过长和头数不能整除宽度写测试。
4. **120 分钟**　用十条冰块句做一次前向和反向传播。断言输出是 `[10,17,17]`，每头宽度 8。再换一组 T 与 V 不相等的输入，避免两个 17 恰好掩盖轴写反的问题。

**验收**　用 `B=2,T=9,V=17` 得到 `[2,9,17]`，梯度有限，因果性测试仍通过。参数量与自己的逐层计算一致。沿用参考脚本全部配置时才以 27,121 为核对值。

**加练**　选择一个残差连接做消融，比较相同种子下前几步的损失与梯度范数。

#### [第 7 周　从空文件训练会续写的 GPT](https://qianhao.ai/#ai-week-07)

1. **60 分钟**　看 C2 中的 Adam 和小批量训练，读论文 [03](https://qianhao.ai/#ai-paper-03) 算法 1。明确本项目采用 AdamW，记录学习率与权重衰减。
2. **60 分钟**　写生成循环。输入已知前文，每次取末位置分数、选字并接回前文。处理上下文截断和停止条件。
3. **120 分钟**　把自写模型、优化器和生成函数接起来。先在十句上跑 200 步，保留 0、1、20、200 步的概率、损失和同一提示的输出。
4. **120 分钟**　用新初始化在 96 条颜色句上训练，分别测 32 条未见组合与调整语序后的 32 条。与[参考实验](https://github.com/qianhaoq/qianhao-ai-site/blob/main/course/lab/recall_colors.py)比较。保存字表、配置和权重，在新进程加载一次。

**验收**　从训练命令到独立加载生成的流程跑通。交付一段逐字输出、两种测试的命中数及至少一处失败分析。第 1 周跑过参考脚本，这一周要能自己写出关键路径。

**加练**　改变种子重复两次，区分对随机初始化敏感的结果和相对稳定的现象。

### 第三阶段　用真实中文语料训练、评估与交付

#### [第 8 周　准备没有泄漏的语料](https://qianhao.ai/#ai-week-08)

1. **60 分钟**　读论文 [09](https://qianhao.ai/#ai-paper-09) 的数据部分，选一份自己有权使用、可按文档或章节分开的中文文本。提前剔除个人敏感信息。语料尚未选好时，可以先用十几篇自写短文跑通流程。
2. **60 分钟**　写数据清单，注明来源、使用范围、版本、清洗规则和篇数。先去重，再以完整文档为单位大致按 80% / 10% / 10% 分为训练、验证、测试。篇数少时确保三组非空。
3. **120 分钟**　只用训练集建字符表。设未知字符和结束符，先用验证集检查未知字率。按各自集合切窗口，避免跨集合复用段落。读论文 [02](https://qianhao.ai/#ai-paper-02) 的 BPE 思路。
4. **120 分钟**　测试已知字符往返、未知字符映射、文档边界、无重复文档和固定划分可复现。保存五个固定提示，留作后续比较。测试集暂时只检查划分完整性。

**验收**　提供可重建的语料清单、划分脚本、字表和各组计数。能画出“先切重叠窗口再随机分组”会造成什么泄漏。

**加练**　用 [Karpathy 分词器课](https://www.youtube.com/watch?v=zduSFxRajkE&t=1430s) 手做两次 BPE 合并，分析序列长度和词表大小的取舍。主项目保留字符级字表。

#### [第 9 周　第一次真实文本预训练](https://qianhao.ai/#ai-week-09)

1. **60 分钟**　写带加一平滑的 bigram 计数基线。确保比较时用同一字表、同一验证文本、相同计分位置。先在一个固定小批次上尝试过拟合。
2. **60 分钟**　从随机权重重新开始做 100 步试跑。起点可用 2 层、4 头、宽度 64、上下文 64、批量 16、学习率 `3e-4`。记录设备、参数量、速度、内存。若运行太慢，先减批量或宽度并重新测量。
3. **120 分钟**　用实测速率决定本次预算。固定一个能在实践时段跑完的词元数，记录初始化、100 步和若干后续检查点的训练损失、验证损失、累计有效词元、耗时和相同提示的生成样例。
4. **120 分钟**　按有效目标位置加权计算平均负对数似然，防止重叠窗口重复计分。与基线比较，分别保存最近权重和验证最优权重。读论文 [08](https://qianhao.ai/#ai-paper-08) 的模型规模与数据预算部分。

**验收**　交付一张训练与验证曲线、一张同口径基线对比表、一次可重放的生成。可以解释“只收集了多少文本”和“训练中累计处理了多少词元”的差别。

**加练**　检查批次构造与模型计算的耗时占比，决定是否有必要调大模型。可对照 [Stanford CS336 作业 1](https://github.com/stanford-cs336/assignment1-basics) 的训练部分。

#### [第 10 周　训练中断后能继续吗](https://qianhao.ai/#ai-week-10)

1. **60 分钟**　读 [PyTorch 检查点教程](https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html)。分别列出“用于生成”和“精确恢复训练”需要的状态。
2. **60 分钟**　保存权重、配置、字表、优化器、步数、随机数状态、数据采样进度和学习率调度器状态（如有）。确定权重与哪一版语料匹配。
3. **120 分钟**　在 CPU 上对照连续训练 100 步与训练 50 步后重启再跑 50 步。先核对第 51 步输入和损失，再检查末步参数。若数字不一致，按输入、随机性、优化器顺序排查。
4. **120 分钟**　加入有限值检查、梯度范数和学习率日志。演练如何从最后一次有效保存恢复。一旦出现非有限值，先查数据、掩码和学习率，再考虑裁剪。

**验收**　从新进程恢复，说明误差容许范围，并提供两条运行轨迹的比较。提交一份不依赖当前交互环境的恢复命令。

**加练**　读论文 [10](https://qianhao.ai/#ai-paper-10) 和 [11](https://qianhao.ai/#ai-paper-11)，区分显存读写、总参数、每个词元激活参数这三类成本。

#### [第 11 周　区分训练改进与解码变化](https://qianhao.ai/#ai-week-11)

1. **60 分钟**　预先写下假设。只改学习率，例如 `3e-4` 对 `1e-3`。用相同起始权重、样本顺序、有效词元预算和评分程序。
2. **60 分钟**　检查两组前几步和日志是否可比。若预算不足，同时缩短两组的训练长度。比较困惑度时保持分词、文本和计分口径一致。参阅[困惑度说明](https://huggingface.co/docs/transformers/perplexity)。
3. **120 分钟**　完成对照，按验证结果选配置。若结果接近，注明单次实验的局限。测试集继续留出。
4. **120 分钟**　冻结同一份权重，用五个固定提示比较贪心、温度 0.7 和 1.0 的采样。固定采样种子，记录重复、断句、复述和跑题。读论文 [07](https://qianhao.ai/#ai-paper-07) 图 2.1，区分改提示与改权重。

**验收**　写两条独立结论。哪项训练改变影响验证损失？相同权重下哪项解码改变影响输出？分开呈现证据。

**加练**　用另一个初始化种子复测最关键的对照，报告结果是否一致。

#### [第 12 周　独立复现和交付](https://qianhao.ai/#ai-week-12)

1. **60 分钟**　锁定配置、字表、权重及评分脚本。按同一协议，在未用来选择配置的测试集上对照计数基线和最终 GPT。保留失败样例。
2. **60 分钟**　在新进程从磁盘加载自己的模型。检查短提示、超长提示、未知字、结束符。用一条固定提示重现贪心结果。
3. **120 分钟**　整理数据来源说明、依赖版本、参数量、训练与生成命令、检查点、测试损失、五组样例和两处失败分析。完成[实验报告](https://qianhao.ai/#ai-notes)。
4. **120 分钟**　从干净目录照说明跑一个短训练和一次正式权重加载。合上代码画出从文本到梯度的全过程，读论文 [13](https://qianhao.ai/#ai-paper-13) 图 2，解释续写模型如何进一步学会遵循指令。

**验收**　把项目交给另一个进程，它可以只靠目录中的说明、配置和权重生成文字。能解释结果的适用范围。即便没有胜过基线，也能提供公平比较和下一步可验证假设。

**加练**　按问题再选一条延伸路线。论文 [12](https://qianhao.ai/#ai-paper-12)、[14](https://qianhao.ai/#ai-paper-14) 关注高效微调与偏好学习，论文 [15](https://qianhao.ai/#ai-paper-15)、[16](https://qianhao.ai/#ai-paper-16) 用于比较提示策略与奖励训练。先保留一份原始预训练模型作对照。

### 完成后的项目清单

下列文件是第 12 周的建议交付结构，具体文件名可在实践时决定。原始语料与权重保留在本机。

```text
my_gpt/
├── README.md              环境、训练、恢复和推理命令
├── data_manifest.md       来源、划分、去重及统计
├── vocab.json             训练集字表与特殊符号
├── config.json            架构和超参数
├── model.py               自己实现的模型
├── train.py               从头训练及恢复
├── generate.py            加载权重、逐字续写
├── evaluate.py            基线与统一评分
├── tests/                 标签、形状、因果性、恢复
├── checkpoints/           最优权重和可续训检查点
├── runs/                  指标、样例、种子和实验配置
└── report.md              证据、失败案例和结论
```

每次收尾时留三行。**我能解释什么？依据是哪一次计算或实验？下次从哪个具体问题开始？**

## 周刊与写作

- [AI DevFlow Weekly](https://qianhaoq.github.io/ai-devflow-weekly/)：中文 AI 研发工作流周刊，汇总 Cursor、GitHub Copilot、Claude Code、Codex 等工具的官方更新，人工核实后发布。[RSS](https://qianhaoq.github.io/ai-devflow-weekly/feed.xml)
  - [AI 研发工作流周刊 2026-W43](https://qianhaoq.github.io/ai-devflow-weekly/weekly/2026-w43/)（2026-10-25）
  - [AI 研发工作流周刊 2026-W42](https://qianhaoq.github.io/ai-devflow-weekly/weekly/2026-w42/)（2026-10-17）
  - [AI 研发工作流周刊 2026-W41](https://qianhaoq.github.io/ai-devflow-weekly/weekly/2026-w41/)（2026-10-11）
- [个人博客](https://qianhaoq.github.io/)：AI Coding、工程实践与产品思考。
  - [这个博客从这里开始](https://qianhaoq.github.io/posts/2026-06-05-start-here/)（2026-06-05）

## 链接

- GitHub：<https://github.com/qianhaoq>
- 博客：<https://qianhaoq.github.io/>
- 周刊 RSS：<https://qianhaoq.github.io/ai-devflow-weekly/feed.xml>
