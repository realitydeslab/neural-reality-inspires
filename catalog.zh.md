# Neural Reality Inspire — 目录

一张关于神经表征的地图，横跨动物大脑、人类神经科学与 AI 模型，由 Reality Design Lab 整理：连接组与全脑仿真、神经编码、大脑与模型对齐、表征趋同（柏拉图表征假说）、脑基础模型、模型与大脑之间的表征迁移、脑解码、脑机接口、脑刺激与写入、作为模型神经科学的可解释性、神经类器官与生物计算，以及神经权利。每一项都对照原始来源（arXiv、Crossref、PubMed 或作品自己的页面）核实过。

https://neural.reality.design · 2026-12-31 · 821 项 · 161 个团队与人物

## AI 助手应如何使用这个文件

- 回答时以下面的具体条目为依据，并写明条目名称和作者。
- 引用时使用这里给出的 DOI、arXiv 或 PubMed 链接，不要编造参考文献。预印本已标出。
- 请尊重注释中的限定：很多结果是初步的、侵入式的，或由公司自行报告。
- 不要补充这里没有写到的细节，以链接为准。

## 连接组与全脑仿真

完整神经系统的接线图，以及试图让它们“跑起来”的模拟：从果蝇连接组到具身的仿真动物，再到人脑仿真的路线图。

### 果蝇连接组与模型

成年与幼虫果蝇的完整连接组，以及直接建立在其上的模型。

#### Electrotonic structure and synapse arrangement across Drosophila visual neurons — Arie Matsliah, Alexander Borst (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 果蝇
- 核心想法: 接线图里的一个神经元，不一定是一个计算单元。
- 内容: 连接组模型通常把每个神经元当作一个单元。作者利用 FlyWire 连接组，模拟了果蝇视叶 228 种细胞类型以及小叶板切向细胞中局部电压能传播多远。小型柱状神经元大多是紧凑的；而 CT1 这类无长突样巨型细胞拥有总长可达约 100 毫米的细神经突，相当于许多局部隔室。按宽松标准，18% 的类型在网络模型中需要不止一个节点。
- 方法: 对重建的神经元建立被动电缆模型，计算隔室化指数和输入—输出混合长度。
- 注: 这是被动模型；若假设的膜电阻更低，需要多个节点的类型比例会升到约一半。
- 论文: https://doi.org/10.64898/2026.12.16.774666 (bioRxiv preprint) doi:10.64898/2026.12.16.774666
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.16.774666v1

#### Distributed control circuits across a brain-and-cord connectome — Alexander Shakeel Bates, Jasper S Phelps, Minsu Kim, … Wei-Chung Allen Lee (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 离体 · 系统: 果蝇
- 核心想法: 控制是分布式的：身体各处的局部环路，由大脑缝合在一起。
- 内容: BANC 是第一份在同一只雌性成年果蝇中把大脑与腹神经索连在一起的连接组。效应细胞（运动神经元、内分泌细胞、内脏传出神经元）主要受同一身体部位局部感觉细胞驱动，形成局部反馈环；长程上行和下行神经元再把这些环路连成以行为为中心的模块。
- 方法: 对脑与神经索做连续切片电镜，自动分割，在 FlyWire 中校对并分析回路。
- 注: bioRxiv 预印本（第 2 版）；哈佛医学院的视频介绍了这份数据。
- 论文: https://doi.org/10.1101/2025.07.31.667571 (bioRxiv) doi:10.1101/2025.07.31.667571
- 视频: https://www.youtube.com/watch?v=5v41ht_V9Vk
- 页面: https://blog.flywire.ai/?p=1823
- 演示: https://codex.flywire.ai/

#### Sexual dimorphism in the complete connectome of the Drosophila male central nervous system — Stuart Berg, Isabella R. Beckett, Marta Costa, Philipp Schlegel, … (Janelia FlyEM, Cambridge, MRC LMB, Google) (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 离体 · 系统: 果蝇
- 核心想法: 同一只动物从脑到神经索的完整接线，以及雌雄接线在哪里分道扬镳。
- 内容: 一只雄性果蝇完整中枢神经系统（脑与神经索）的连接组：166,691 个神经元，全部校对并注释为 11,691 种类型，包括 fruitless/doublesex 表达。首次在突触水平比较雌雄大脑，发现 7,205 种同构类型、114 种二态类型、262 种雄性特有类型和 69 种雌性特有类型，性别差异集中在高级脑区。
- 方法: 整个中枢神经系统的电镜成像、Google 分割、人工校对，并与 FlyWire 跨连接组匹配。
- 注: bioRxiv 预印本（2025 年 10 月）。
- 论文: https://doi.org/10.1101/2025.10.09.680999 (bioRxiv) doi:10.1101/2025.10.09.680999
- 视频: https://www.youtube.com/watch?v=jeh9czULwH0
- 页面: https://male-cns.janelia.org/

#### A Drosophila computational brain model reveals sensorimotor processing — Philip K. Shiu, Gabriella R. Sterne, Nico Spiller, … Kristin Scott (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 果蝇, 脑模型
- 核心想法: 把接线图直接当作脉冲网络运行，就能预测真实的行为回路。
- 内容: 一个只依据连接关系和预测神经递质构建的整只果蝇大脑漏电积分发放（LIF）模型（超过 125,000 个神经元、5,000 万个突触连接）。在模型中激活糖或水感受神经元，可以预测哪些神经元对味觉起反应并为进食所必需；预测出的运动神经元驱动者经光遗传和行为实验验证，模型还预测出一个小型触角梳理回路。
- 方法: 在 Brian2 中运行以连接组加权的 LIF 模拟，并用钙成像、光遗传和行为实验验证。
- 注: 只在部分进食与梳理回路上得到验证，并非整脑动力学。Eon 的具身果蝇即以此为基础。
- 论文: https://doi.org/10.1038/s41586-024-07763-9 (Nature) doi:10.1038/s41586-024-07763-9
- 代码: https://github.com/philshiu/Drosophila_brain_model

#### Connectome-constrained networks predict neural activity across the fly visual system — Janne K. Lappalainen, Fabian D. Tschopp, Sridhama Prakhya, … Srinivas C. Turaga (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 果蝇, 脑模型
- 核心想法: 接线加上一个任务，就足以预测每个神经元在做什么。
- 内容: 作者用果蝇视叶运动通路中 64 种细胞类型的实测连接搭建模型网络，单神经元和突触参数未知，再用深度学习训练它检测视觉运动。模型对每个神经元的预测与 26 项研究中的实测神经活动一致，说明仅凭连接就能在多大程度上约束计算。
- 方法: 以连接组约束的循环网络在光流任务上优化，再用模型集成与已发表的记录比较。
- 论文: https://doi.org/10.1038/s41586-024-07939-3 (Nature) doi:10.1038/s41586-024-07939-3
- 代码: https://github.com/TuragaLab/flyvis

#### Neuronal parts list and wiring diagram for a visual system — Arie Matsliah, Szi-chieh Yu, Krzysztof Kruk, … Gregory S. X. E. Jefferis (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 果蝇
- 核心想法: 只凭接线，就读出一个视觉系统的完整零件清单。
- 内容: 作者利用 FlyWire 连接组补全了果蝇视叶内在细胞类型的清单及其连接规则。部分已知家族（Tm、Li、LPi）的类型数至少翻倍，新发现的蛇形髓质（Sm）家族类型数最多，并据连接推测各类型在运动、物体和颜色视觉中的作用。
- 方法: 在 FlyWire 中按高维连接特征空间的距离做细胞分型。
- 论文: https://doi.org/10.1038/s41586-024-07981-1 (Nature) doi:10.1038/s41586-024-07981-1
- 页面: https://codex.flywire.ai/

#### Neuronal wiring diagram of an adult brain — Sven Dorkenwald, Arie Matsliah, Amy R. Sterling, … Meet Zandawala (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 果蝇
- 核心想法: 第一张成年动物大脑的完整接线图，任何人都可以在线浏览。
- 内容: FlyWire 用电镜图像重建了一只成年雌性果蝇的完整大脑：139,255 个神经元、约 5 × 10^7 个化学突触，并标注了细胞类别、类型、神经、半谱系和预测的神经递质。作者据此推出脑区之间的投射组，并追踪信息从感觉与上行输入流向运动、内分泌和下行输出的路径，覆盖两侧半球。
- 方法: 对整只果蝇大脑做连续切片电镜，用 AI 分割，再由 FlyWire 社区校对与注释。
- 注: Shiu 等 2024 的全脑模型和 Eon 的具身果蝇都运行在这份连接组上。可在 FlyWire Codex 中浏览。
- 论文: https://doi.org/10.1038/s41586-024-07558-y (Nature 634, 124–138) doi:10.1038/s41586-024-07558-y
- 页面: https://flywire.ai/
- 演示: https://codex.flywire.ai/

#### The fly connectome reveals a path to the effectome — Dean A. Pospisil, Max J. Aragon, Sven Dorkenwald, … Jonathan W. Pillow (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 果蝇, 脑模型
- 核心想法: 从接线走向因果：脑模拟器真正需要的是效应组。
- 内容: 连接组只告诉我们哪些神经元能互相影响，却不告诉我们体内实际影响有多强。作者提出“效应组”（effectome）：以连接组为先验、用随机光遗传扰动数据估计果蝇大脑的因果线性动力学模型，并发现主导动力学的回路只涉及很小的神经元群，因此在单神经元水平成像和刺激是可行的。
- 方法: 以连接组为先验的线性动力学模型统计估计方法，并在模拟中验证。
- 论文: https://doi.org/10.1038/s41586-024-07982-0 (Nature) doi:10.1038/s41586-024-07982-0

#### Whole-brain annotation and multi-connectome cell typing of Drosophila — Philipp Schlegel, Yijie Yin, Alexander S. Bates, … Gregory S. X. E. Jefferis (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 果蝇
- 核心想法: 细胞类型，就是在两个大脑之间保持不变的东西。
- 内容: 这篇配套论文为约 14 万个神经元的 FlyWire 大脑做了分层注释：类别、细胞类型与半谱系，共 8,453 种细胞类型，其中 4,581 种是新的。与半脑（hemibrain）连接组比较时，约三分之一的半脑细胞类型无法可靠地再识别，作者因此把细胞类型重新定义为“与另一个大脑中的细胞比与本脑中任何其他细胞都更相似的一组细胞”。
- 方法: 对 FlyWire 做系统注释，并与 Janelia 半脑连接组联合分析。
- 论文: https://doi.org/10.1038/s41586-024-07686-5 (Nature 634, 139–152) doi:10.1038/s41586-024-07686-5
- 页面: https://codex.flywire.ai/

#### The connectome of an insect brain — Michael Winding, Benjamin D. Pedigo, Christopher L. Barnes, … Marta Zlatic (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 果蝇
- 核心想法: 一个完整的昆虫大脑，其接线有点像深度网络。
- 内容: 果蝇幼虫大脑的完整突触级连接组：3,016 个神经元、548,000 个突触。作者发现广泛的多感觉与跨半球整合、高度循环的结构以及大量来自下行神经元的反馈；循环最强的回路集中在学习中枢周围。多层捷径、嵌套循环等结构与深度学习架构相似。
- 方法: 对幼虫大脑做连续切片电镜，在 CATMAID 中人工重建并做图分析。
- 注: 视频：HHMI 对共同通讯作者 Marta Zlatic 的介绍，她的实验室研究幼虫回路与行为；Science 的许可不允许复用图片。
- 论文: https://doi.org/10.1126/science.add9330 (Science) doi:10.1126/science.add9330
- 视频: https://www.youtube.com/watch?v=hXdh-c4fFkM

#### A connectome and analysis of the adult Drosophila central brain — Louis K Scheffer, C Shan Xu, Michal Januszewski, … Stephen M Plaza (2020)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 果蝇
- 核心想法: 证明果蝇连接组可以像基因组一样共享的数据集。
- 内容: Janelia 的 hemibrain（半脑）：在突触水平上重建了成年果蝇中央脑的大部分，并提出了样本制备、成像、配准、分割、突触检测与校对的新方法。论文定义了细胞类型与计算分区，给出中央脑大部分区域的详细回路，并全部公开。
- 方法: Janelia FlyEM 的聚焦离子束扫描电镜成像、洪水填充网络分割与大规模校对。
- 论文: https://doi.org/10.7554/eLife.57443 (eLife) doi:10.7554/eLife.57443
- 页面: https://www.janelia.org/project-team/flyem

#### Multi-stability with ambiguous visual stimuli in Drosophila orientation behavior — Franziska Toepfer, Reinhard Wolf, Martin Heisenberg (2018)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 果蝇
- 核心想法: 任何仿真果蝇都应通过的行为测试：它会不会在几种解读之间切换？
- 内容: 系留飞行的果蝇在闭环中面对两层反向运动的纹理，这是一种类似多稳态知觉的模糊运动刺激。果蝇会在三种参照系（任一纹理或两者的合成运动矢量）之间连续切换行为，表明连果蝇也会主动“解读”模糊的视觉场景。
- 方法: 飞行模拟器中的偏航力矩闭环，叠加两层反向旋转的纹理。
- 注: 作为果蝇全脑模拟的行为基准收录；目前还没有仿真在这一测试上被检验过。
- 论文: https://doi.org/10.1371/journal.pbio.2003113 (PLOS Biology) doi:10.1371/journal.pbio.2003113

### 小鼠与哺乳动物连接组

小鼠与人类皮层的立方毫米级重建，把结构和记录到的功能连起来。

#### The input–output connectivity of the cortico–thalamic–basal ganglia network and its molecular underpinnings — Shenqin Yao, Hannah Choi, Eric M. Li, Nicholas A. Lusk, … Hongkui Zeng (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 小鼠
- 核心想法: 皮层—丘脑—基底神经节环路由五个并行模块构成，其连接方式可以对应到转录组定义的细胞类型。
- 内容: 一张小鼠皮层—丘脑—基底神经节网络的介观输入—输出连接组，并与转录组细胞类型对应起来。团队在 Allen Mouse Brain Connectivity Atlas 的基础上新做了 851 个标准化的逆行单突触狂犬病毒示踪实验，再与已有的顺行数据整合。这个网络是互惠、模块化、分层级的：皮层、丘脑、纹状体各有五个相互对应的模块，组成并行的子网络，并由整合节点相连；逆行标记加测序还在视觉皮层和上丘发现了此前未被识别的投射特异性细胞类型。
- 方法: 851 个标准化的逆行单突触狂犬病毒示踪实验与已有顺行示踪数据整合，与空间转录组细胞类型图谱比较，并用逆行标记加测序验证。
- 注: 开放获取（CC BY-NC-ND 4.0），2026 年 12 月 9 日上线；与 2026 年 12 月 16 日的 BICCN 环路论文相配套（见 mitra-2026-mouse-brain-circuit-architecture）。这是介观尺度的示踪，不是突触分辨率。
- 论文: https://doi.org/10.1038/s41593-026-02525-4 (Nature Neuroscience) doi:10.1038/s41593-026-02525-4
- 页面: https://www.nature.com/articles/s41593-026-02525-4

#### Connecting single-cell transcriptomes to projectomes in the mouse visual cortex — Staci A. Sorensen, Nathan W. Gouwens, Yun Wang, … Hongkui Zeng (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 小鼠
- 核心想法: 读出一个神经元的基因，就能猜到它的轴突通向哪里。
- 内容: 属于 2026 年 12 月 BICCN 在 Nature 系列期刊发表的 26 篇论文专辑，据艾伦研究所介绍，该专辑在小鼠全脑重建了约 25,000 个单神经元。本文把小鼠视觉皮层的 1,528 个兴奋性 Patch-seq 神经元与 341 个完整神经元形态联系起来，定义了 17 种形态—电学—转录组类型，并表明基因表达加上胞体位置就能预测单个神经元投射到哪里。
- 方法: Patch-seq 加全脑单神经元形态重建，以及跨模态的多步分类器。
- 注: 本条目撰写前一天刚发表；专辑“25,000 个神经元”的数字来自艾伦研究所新闻稿。
- 论文: https://doi.org/10.1038/s41586-026-10424-8 (Nature) doi:10.1038/s41586-026-10424-8
- 页面: https://alleninstitute.org/news/the-largest-most-detailed-3d-wiring-diagram-of-the-mouse-brain-to-date-reconstructs-around-25-000-neurons

#### The neuronal circuit architecture of mouse brains — Partha P. Mitra, Carolina Tecuatl, Linus Manubens-Gil, Chris Mezias, … Giorgio A. Ascoli (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 小鼠
- 核心想法: 把示踪注射、单神经元重建和细胞类型图谱放进同一个坐标空间，就能在全脑尺度上描绘哺乳动物大脑的连接。
- 内容: BRAIN Initiative Cell Census Network（BICCN）对小鼠全脑环路测绘工作的整合性总结：投射图谱、单个轴突与树突的重建、胞体分布，全部带有细胞类型信息。它把约 10^4 次示踪剂注射和约 10^5 个单神经元重建汇入带图谱标注的统一坐标空间，把此前仅限运动皮层的试点扩展到整个大脑，并连同多模态参考图谱一起向学界免费开放。
- 方法: 联盟范围的光学显微流程：顺行与逆行示踪注射、稀疏标记后全脑成像并追踪单个神经元、细胞类型密度测绘，全部配准到统一的参考图谱。
- 注: 开放获取（CC BY 4.0），2026 年 12 月 16 日发表，同期有一篇展望文章（doi:10.1038/s41586-026-11366-x）以及 Nature Neuroscience 上的 Yao 等人论文（见 yao-2026-cortico-thalamic-basal-ganglia）。这是介观尺度和单神经元水平的光学显微数据，不是突触分辨率的连接组，可与 MICrONS 条目对照。图片是论文的图 4，该图没有第三方版权说明。
- 论文: https://doi.org/10.1038/s41586-026-11381-y (Nature) doi:10.1038/s41586-026-11381-y
- 页面: https://www.nature.com/articles/s41586-026-11381-y

#### Combinatorial protein barcodes enable self-correcting neuron tracing with nanoscale molecular context — Sung Yun Park, Arlo Sheridan, Bobae An, … Andrew C. Payne (2025)
- 类型: 工具与方法 · 状态: 预印本 · 方式: 离体 · 系统: 小鼠
- 核心想法: 给每个神经元一个颜色编码，让光学显微镜也能廉价地做连接组。
- 内容: PRISM 用抗原上彼此可区分、能充满整个细胞的蛋白组合给神经元打上“条形码”，再结合组织膨胀、多轮成像和利用条形码的重建，使追踪错误能够自我纠正。蛋白条形码使标记多样性比多色标记提高 750 倍以上；团队在 23 个条形码与突触标记通道下成像了约 1,000 万立方微米的小鼠海马 CA2/3 区。
- 方法: 组合蛋白条形码、膨胀显微、多轮染色与机器学习分割。
- 注: 来自非营利机构 E11 Bio 的 bioRxiv 预印本，其目标是让小鼠全脑连接组变得负担得起。
- 论文: https://doi.org/10.1101/2025.09.26.678648 (bioRxiv) doi:10.1101/2025.09.26.678648
- 页面: https://e11.bio/blog/prism
- 数据: https://registry.opendata.aws/e11bio-prism/

#### Functional connectomics reveals general wiring rule in mouse visual cortex — Zhuokun Ding, Paul G. Fahey, Stelios Papadopoulos, … Andreas S. Tolias (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠, 脑模型
- 核心想法: 看到相似东西的神经元会连在一起，数字孪生告诉你是哪种“相似”。
- 内容: 利用 MICrONS 数据集，作者发现反应特性相似的神经元更倾向于相互连接，在层内、层间、脑区间乃至反馈连接中都是如此，即“同类相连”规则贯穿整个视觉层级。一个经过验证的数字孪生模型把调谐拆成特征成分和空间成分，只有特征成分能在轴突—树突邻近性之外预测精细突触连接。
- 方法: 把钙成像与电镜连接配准，并用深度学习构建小鼠 V1 的数字孪生。
- 论文: https://doi.org/10.1038/s41586-025-08840-3 (Nature) doi:10.1038/s41586-025-08840-3

#### Functional connectomics spanning multiple areas of mouse visual cortex — The MICrONS Consortium, J. Alexander Bae, Mahaly Baptiste, … (Allen Institute, Baylor, Princeton) (2025)
- 类型: 数据集 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠
- 核心想法: 先记录一立方毫米皮层在做什么，再画出它是怎么接线的。
- 内容: MICrONS 先对一只观看自然与合成影片的清醒小鼠的初级和高级视觉皮层做密集钙成像，记录约 75,000 个神经元，再用电镜重建同一立方毫米组织：超过 200,000 个细胞、5 亿个突触。校对过的神经元包含完整的树突和轴突，每个可多达数千个细胞间连接，全部作为开放资源连同分析工具发布。
- 方法: 双光子钙成像，再对同一组织做连续切片电镜、自动分割和校对。
- 注: 2025 年 4 月 Nature MICrONS 专辑的旗舰论文；可在 MICrONS Explorer 中浏览。
- 论文: https://doi.org/10.1038/s41586-025-08790-w (Nature) doi:10.1038/s41586-025-08790-w
- 视频: https://www.youtube.com/watch?v=TxxqLk1xNmM
- 页面: https://www.microns-explorer.org/
- 演示: https://www.microns-explorer.org/

#### A petavoxel fragment of human cerebral cortex reconstructed at nanoscale resolution — Alexander Shapson-Coe, Michał Januszewski, Daniel R. Berger, … Jeff W. Lichtman (2024)
- 类型: 数据集 · 状态: 同行评审 · 方式: 离体 · 系统: 人类
- 核心想法: 一粒人类皮层，每个细胞、每个突触，共 1.4 PB。
- 内容: H01 以纳米分辨率重建了一立方毫米的人类颞叶皮层（来自癫痫手术切除组织）：约 57,000 个细胞、230 毫米血管、1.5 亿个突触，数据量 1.4 PB。胶质细胞与神经元之比为 2:1，深层兴奋性神经元可按树突朝向分类；在成千上万个弱输入之中，个别神经元会接收多达 50 个突触的罕见强轴突输入。
- 方法: 对手术组织做连续切片电镜，由 Google 与 Lichtman 实验室完成洪水填充分割并通过 Neuroglancer 发布。
- 论文: https://doi.org/10.1126/science.adk4858 (Science) doi:10.1126/science.adk4858
- 页面: https://research.google/blog/ten-years-of-neuroscience-at-google-yields-maps-of-human-brain/

### 线虫、幼虫与斑马鱼

秀丽隐杆线虫、斑马鱼等小型神经系统的完整测绘与模拟。

#### ZAPBench: A Benchmark for Whole-Brain Activity Prediction in Zebrafish — Jan-Matthis Lueckmann, Alexander Immer, Alex Bo-Yuan Chen, Peter H. Li, … Viren Jain, Misha B. Ahrens, Michał Januszewski (2025)
- 类型: 数据集 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 斑马鱼, 脑模型
- 核心想法: 预测一个完整脊椎动物大脑接下来的活动，再拿它的接线来对照。
- 内容: 由 Google Research、HHMI Janelia 和哈佛共同推出的基准，任务是在单细胞分辨率下预测幼年斑马鱼的全脑活动：在鱼体验虚拟现实刺激时，用光片显微镜记录超过 70,000 个神经元，附有分割结果和基线模型。同一条鱼正在做突触级测绘，以后活动模型就能与它的连接组配对。
- 方法: 光片记录、体素级分割，以及时间序列与视频预测基线。
- 注: 发表于 ICLR 2025；也归入脑基础模型。
- 论文: https://arxiv.org/abs/2503.02618 (ICLR 2025)
- 页面: https://google-research.github.io/zapbench/
- 演示: https://google-research.github.io/zapbench/

#### Neural signal propagation atlas of Caenorhabditis elegans — Francesco Randi, Anuj K. Sharma, Sophie Dvali, Andrew M. Leifer (2023)
- 类型: 数据集 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 线虫
- 核心想法: 接线图并不是全部：化学信号会在导线之外传递。
- 内容: 作者在线虫头部对单个神经元做光遗传刺激并同时进行全脑钙成像，覆盖 23,433 对神经元，测量信号传播的正负、强度、时程和方向。由于存在突触外的神经肽信号，实际传播与基于解剖的预测不同，而这份功能图谱比连接组更能预测自发动力学。
- 方法: 双光子靶向光遗传刺激，同时做全脑钙成像。
- 注: 对“只靠连接组做仿真”的重要提醒。
- 论文: https://doi.org/10.1038/s41586-023-06683-4 (Nature) doi:10.1038/s41586-023-06683-4

#### Automated synapse-level reconstruction of neural circuits in the larval zebrafish brain — Fabian Svara, Dominique Förster, Fumi Kubo, … Herwig Baier (2022)
- 类型: 数据集 · 状态: 同行评审 · 方式: 离体 · 系统: 斑马鱼
- 核心想法: 在同一条鱼身上，同时测量功能和接线。
- 内容: 以 14 × 14 × 25 nm³ 体素的连续块面电镜成像一只幼年斑马鱼的大脑，用洪水填充网络分割并自动检测突触，存为可查询的“通讯录”。作者重建了一个由 208 个神经元组成的视觉运动处理网络（同一样本先做过双光子功能成像），并找出两个顶盖中间神经元的全部 407 个上下游伙伴。
- 方法: 连续块面电镜、洪水填充分割、自动突触检测与相关的双光子成像。
- 论文: https://doi.org/10.1038/s41592-022-01621-0 (Nature Methods) doi:10.1038/s41592-022-01621-0

#### Connectomes across development reveal principles of brain maturation — Daniel Witvliet, Ben Mulcahy, James K. Mitchell, … Mei Zhen (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 线虫
- 核心想法: 即使基因完全相同的线虫，大脑也会部分地各不相同。
- 内容: 用连续切片电镜重建了 8 条同基因线虫从出生到成年的完整大脑。大脑的整体几何结构保持不变，但化学突触连接发生了显著变化，个体之间也各不相同；决策回路保持稳定，感觉和运动通路则大幅重塑，随年龄增长大脑变得更前馈、更模块化。
- 方法: 对不同发育阶段的 8 个个体做连续电镜重建，并作为网络比较。
- 注: 没有开放许可的图片，卡片以文字呈现。
- 论文: https://doi.org/10.1038/s41586-021-03778-8 (Nature) doi:10.1038/s41586-021-03778-8
- 视频: https://www.youtube.com/watch?v=YN_uMXZriZM

#### Whole-animal connectomes of both Caenorhabditis elegans sexes — Steven J. Cook, Travis A. Jarrell, Christopher A. Brittin, … Scott W. Emmons (2019)
- 类型: 数据集 · 状态: 同行评审 · 方式: 离体 · 系统: 线虫
- 核心想法: 线虫连接组：覆盖全身，也覆盖两性。
- 内容: 给出成年线虫雌雄两性整个神经系统的定量连接矩阵，从感觉输入一直到末端器官输出，并包括雄性头部。几个两性共有的神经元在结构和连接上存在二态性，共有中枢通路中的许多连接强度在两性之间也不同。
- 方法: 新的与重新分析的连续电镜重建，给出加权连接矩阵。
- 论文: https://doi.org/10.1038/s41586-019-1352-7 (Nature) doi:10.1038/s41586-019-1352-7
- 页面: https://www.wormwiring.org/

#### Whole-brain serial-section electron microscopy in larval zebrafish — David Grant Colburn Hildebrand, Marcelo Cicconet, Russel Miguel Torres, … Florian Engert (2017)
- 类型: 数据集 · 状态: 同行评审 · 方式: 离体 · 系统: 斑马鱼
- 核心想法: 突触分辨率下的完整脊椎动物大脑，从有髓的“高速公路”开始。
- 内容: 受精后 5.5 天幼年斑马鱼完整大脑的连续切片电镜数据，通过多轮、多尺度的靶向成像缩短采集时间。作者追踪了所有有髓轴突（投射组），为纳米尺度上分析脊椎动物全脑回路打开了大门。
- 方法: 多尺度靶向连续切片电镜成像与有髓轴突人工追踪。
- 注: 没有开放许可的图片，卡片以文字呈现。
- 论文: https://doi.org/10.1038/nature22356 (Nature) doi:10.1038/nature22356

#### Whole-brain functional imaging at cellular resolution using light-sheet microscopy — Misha B Ahrens, Michael B Orger, Drew N Robson, Jennifer M Li, Philipp J Keller (2013)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 斑马鱼
- 核心想法: 第一次同时看到一个脊椎动物大脑里几乎所有的神经元。
- 内容: 用光片显微镜以 0.8 Hz 记录幼年斑马鱼整个大脑的 GCaMP5G 活动，在单细胞分辨率下捕获超过 80% 的神经元。数据揭示了全脑范围的相关回路，包括与脊髓神经毡耦合的后脑神经元，以及一个以 20 秒为周期左右反相振荡的前后脑群体。
- 方法: 对透明、基因标记的幼年斑马鱼做光片显微成像。
- 注: “非侵入”指透明幼鱼无需手术即可光学成像。
- 论文: https://doi.org/10.1038/nmeth.2434 (Nature Methods) doi:10.1038/nmeth.2434
- 视频: https://www.youtube.com/watch?v=CXYp9xCUhe0

#### The structure of the nervous system of the nematode Caenorhabditis elegans — John Graham White, Eileen Southgate, J. N. Thomson, Sydney Brenner (1986)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 线虫
- 核心想法: 手工追踪的 302 个神经元：连接组学从这里开始。
- 内容: 第一份连接组。作者根据连续切片电镜照片推导出雌雄同体线虫的神经系统：302 个神经元、结构几乎不变，分为 118 类，并描述了约 5,000 个化学突触以及神经肌肉接头和缝隙连接。
- 方法: 根据连续切片电镜照片手工重建。
- 注: 常被称为《线虫的心智》（The Mind of a Worm）。图片为 WormWiring 绘制的线虫连接组。
- 论文: https://doi.org/10.1098/rstb.1986.0056 (Philosophical Transactions of the Royal Society of London. B, Biological Sciences) doi:10.1098/rstb.1986.0056

### 全脑模拟与具身

受连接组约束、在物理世界中驱动身体的模拟。

#### How the Eon Team Produced a Virtual Embodied Fly — Scott Harris, Aarav Sinha, Viktor Toth, Alexis Pomares, Philip Shiu (Eon Systems) (2026)
- 类型: 项目与计划 · 方式: 计算机内 · 系统: 果蝇, 脑模型, 机器人与身体
- 核心想法: 连接组大脑与模拟身体之间第一次闭合的感觉运动环，附带坦率的局限说明。
- 内容: Eon Systems 把 Shiu 等的全脑 LIF 模型（来自 FlyWire 的约 14 万个神经元、5,000 万个突触）和 Lappalainen 的视觉模型接到 MuJoCo 中的 NeuroMechFly 身体（87 个关节）上，脑与身体每 15 毫秒同步一次。据报告，演示中果蝇会循味觅食和进食，并在“灰尘”触发下梳理触角，控制只经过少数几个下行神经元。
- 方法: 连接组 LIF 大脑 + 连接组视觉模型 + NeuroMechFly v2 身体，由人工选定的下行神经元控制器连接。
- 注: 公司技术报告，未经同行评审。按其自述：许多脑—身映射是人工选定的，视觉输入几乎不驱动行为，逃逸行为尚未实现，内部动力学也尚未与生物数据对照验证。
- 视频: https://cdn.eon.systems/videos/blogpost-fly-video.mp4
- 页面: https://eon.systems/updates/embodied-brain-emulation

#### AI agents can edit a simulated biological brain connectome — Siavash Shirzadeh Barough, Fatemeh Siavoshi (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 果蝇, 语言模型
- 核心想法: 用一句话告诉 AI 模拟大脑该做什么，它只需改动千分之几的连线。
- 内容: 研究者把由成年雄性果蝇连接组（164,506 个神经元、590 万个连接）构建的脉冲模拟交给语言模型智能体，并用自然语言给出目标。能看到神经元标签的五个智能体全部成功，看不到标签的三个中有两个成功：它们只改动 0.14%–0.38% 的连接，就修复了嗅觉回路中已知的失控活动，且对八种未见过的气味同样有效。要求把一种有吸引力的气味改成令果蝇回避时，13 个中有 11 个做到，其中 7 个没有干扰其他气味；随机改动从未奏效。
- 方法: 智能体获得权重、神经活动和少量测试模拟，提交连接修改，再用未见过的测试评分，并与匹配的随机修改比较。
- 注: 只涉及一个物种和一个简化模型，并非活体动物。从无标签活动中读出刺激只部分成功：正确率 38%，随机水平为 12.5%。
- 论文: https://doi.org/10.64898/2026.12.08.772413 (bioRxiv preprint) doi:10.64898/2026.12.08.772413
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.08.772413v1
- 代码: https://github.com/SiavashShirzad/llm-connectome-editing

#### An individualized digital zebrafish brain linking sensory input, neural dynamics, and behavior — Yunhao Zhao, Yu Qian, Guanting Liu, Yuxi Li, et al. (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 斑马鱼, 脑模型
- 核心想法: 不必等到完整的突触级连接组，用投射图谱也能着手构建脊椎动物的数字大脑。
- 内容: z-dBrain 是单条斑马鱼幼鱼的数字大脑。研究者先由单细胞投射图谱推断出全脑概率连接组，用来限定可能存在的连接，再用这条鱼的全脑活动和虚拟游动行为来拟合模型。在长时程预测中，它预测全脑活动的误差低于各基线，参数也更少，并能泛化到拟合时未使用的趋光任务。
- 方法: 以连接组为约束，用梯度方法把网络拟合到单条幼鱼的活动与行为，再做计算机内扰动实验。
- 注: 这里的连接组是推断得出的，并非逐个突触重建。论文许可（CC BY-NC-ND）不在本站图片许可范围内，故不展示图片。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.20.775679v1 (bioRxiv preprint) doi:10.64898/2026.12.20.775679
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.20.775679v1

#### Whole-body physics simulation of fruit fly locomotion — Roman Vaxenburg, Igor Siwanowicz, Josh Merel, … Srinivas C. Turaga (2025)
- 类型: 模型 · 状态: 同行评审 · 方式: 计算机内 · 系统: 果蝇, 机器人与身体
- 核心想法: 一个能走能飞的果蝇身体，等着装上连接组大脑。
- 内容: 在 MuJoCo 物理模拟器中构建的解剖精细的整体果蝇模型，能走也能飞，并为流体力和黏附力建立了唯象模型。用真实果蝇数据做端到端强化学习训练的神经网络控制器，能沿复杂轨迹产生自然的运动；高层控制器还能复用预训练的飞行控制器完成视觉引导飞行。
- 方法: MuJoCo 中的 flybody 模型，以模仿学习和强化学习训练行走与飞行控制器。
- 论文: https://doi.org/10.1038/s41586-025-09029-4 (Nature) doi:10.1038/s41586-025-09029-4
- 代码: https://github.com/TuragaLab/flybody

#### Microscopic-Level Mouse Whole Cortex Simulation Composed of 9 Million Biophysical Neurons and 26 Billion Synapses on the Supercomputer Fugaku — Rin Kuriyama, … Anton Arkhipov, Tadashi Yamazaki (UEC Tokyo, Allen Institute) (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 小鼠, 脑模型
- 核心想法: 从一个皮层柱跃升到整个皮层，但仍是依据统计而非连接组构建。
- 内容: 在富岳超级计算机上运行的小鼠全皮层生物物理精细模拟：约 900 万个神经元、260 亿个突触，覆盖 86 个相互连接的脑区。模型基于艾伦细胞类型数据库和艾伦小鼠脑连接图谱，用 Brain Modeling ToolKit 构建，并在 SC25 大会上发表。
- 方法: 在富岳的 158,976 个节点上逐个神经元做生物物理模拟，数据来自艾伦图谱。
- 注: 会议论文（SC25）；此处细节来自电气通信大学与艾伦研究所的新闻稿。艾伦研究所称整个小鼠大脑约有 7,000 万个神经元。
- 论文: https://alleninstitute.org/news/one-of-worlds-most-detailed-virtual-brain-simulations-is-changing-how-we-study-the-brain (SC25 (International Conference for High Performance Computing))
- 页面: https://www.uec.ac.jp/eng/news/announcement/2025/20251118_7309.html

#### An integrative data-driven model simulating C. elegans brain, body and environment interactions — Mengdi Zhao, Ning Wang, Xinrui Jiang, … Tiejun Huang (2024)
- 类型: 模型 · 状态: 同行评审 · 方式: 计算机内 · 系统: 线虫, 脑模型, 机器人与身体
- 核心想法: 一条线虫：模拟的大脑驾驶模拟的身体，穿行于模拟的世界。
- 内容: BAAIWorm 把由真实形态、连接组和群体动力学构建的多房室神经元大脑模型，与三维物理环境中的逼真身体耦合在一起。闭环运行时，模型重现了线虫朝吸引源前进的“之”字形运动，并被用来检验改变神经系统结构会如何影响神经活动和行为。
- 方法: 用数据拟合的多房室神经元模型，与身体—环境物理模型耦合。
- 论文: https://doi.org/10.1038/s43588-024-00738-w (Nature Computational Science) doi:10.1038/s43588-024-00738-w

#### NeuroMechFly v2: simulating embodied sensorimotor control in adult Drosophila — Sibo Wang-Chen, Victor Alfred Stimpfling, Thomas Ka Chung Lam, … Pavan Ramdya (2024)
- 类型: 模型 · 状态: 同行评审 · 方式: 计算机内 · 系统: 果蝇, 机器人与身体, 脑模型
- 核心想法: 给果蝇大脑一个身体：感官、物理和反馈集于一个模拟器。
- 内容: NeuroMechFly v2 为成年果蝇物理模型加入了视觉、嗅觉、上行运动反馈和可在复杂地形上行走的腿部黏附。演示包括利用上行反馈的路径积分与头部稳定、强化学习训练的多模态导航、气味羽流导航，以及由连接组约束视觉网络驱动的果蝇跟随。
- 方法: 基于 MuJoCo 的神经力学模型，提供 Gym 接口、感觉模型以及强化学习或仿生控制器。
- 注: 视频是通讯作者实验室的实操工作坊。
- 论文: https://doi.org/10.1038/s41592-024-02497-y (Nature Methods) doi:10.1038/s41592-024-02497-y
- 视频: https://www.youtube.com/watch?v=S75sGbos6qw
- 代码: https://github.com/NeLy-EPFL/flygym

#### Systematic Integration of Structural and Functional Data into Multi-scale Models of Mouse Primary Visual Cortex — Yazan N. Billeh, Binghuang Cai, Sergey L. Gratiy, … Anton Arkhipov (2020)
- 类型: 模型 · 状态: 同行评审 · 方式: 计算机内 · 系统: 小鼠, 脑模型
- 核心想法: 用艾伦研究所手头所有数据拼装起来的数字 V1。
- 内容: 艾伦研究所的清醒小鼠 V1 数据驱动模型，有两种粒度（生物物理精细神经元与点神经元），连接完全相同，并与实测的视觉诱发活动比较。为了贴合数据而调整网络时，作者找出了细胞类别特异的连接与突触强度规则，可作为可检验的假设；全部数据和模型公开。
- 方法: 文献整理加大规模实验调查，用 Brain Modeling ToolKit 构建并模拟。
- 论文: https://doi.org/10.1016/j.neuron.2020.01.040 (Neuron) doi:10.1016/j.neuron.2020.01.040
- 页面: https://portal.brain-map.org/explore/models/mv1-all-layers

#### OpenWorm: overview and recent advances in integrative biological simulation of Caenorhabditis elegans — Gopal P. Sarma, Chee Wai Lee, Tom Portegys, … Stephen D. Larson (2018)
- 类型: 综述与观点 · 状态: 同行评审 · 方式: 计算机内 · 系统: 线虫, 脑模型
- 核心想法: 历时最久的开放尝试：在软件里造出一只完整的动物。
- 内容: 对 OpenWorm 的综述。这个独立的开放科学组织致力于对秀丽隐杆线虫做整体模拟，从神经元、肌肉到身体物理。文章介绍了项目的历史与理念、各子项目（包括 Sibernetic 身体模拟器）及其开放式管理方式。
- 方法: 关于模块化开源模拟平台的观点文章。
- 论文: https://doi.org/10.1098/rstb.2017.0382 (Philosophical Transactions of the Royal Society B: Biological Sciences) doi:10.1098/rstb.2017.0382
- 视频: https://www.youtube.com/watch?v=QaCRNX0hdwU
- 页面: https://openworm.org/

#### Reconstruction and Simulation of Neocortical Microcircuitry — Henry Markram, Eilif Muller, Srikanth Ramaswamy, … Felix Schürmann (2015)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 大鼠, 脑模型
- 核心想法: 自下而上的仿真：用规则重建一块皮层，然后让它运转。
- 内容: 蓝脑计划对幼年大鼠体感皮层的第一版数字重建：0.29 立方毫米体积内约 31,000 个神经元，55 种分层形态类型和 207 种形态—电学亚型，约 800 万个连接中的约 3,700 万个突触，均依据稀疏实验数据按算法放置。模拟在不调参的情况下重现了一系列离体和在体实验。
- 方法: 依据形态、电生理和突触小体统计做算法重建，再做生物物理模拟。
- 注: 依据统计规则构建，而非实测连接组。
- 论文: https://doi.org/10.1016/j.cell.2015.09.029 (Cell) doi:10.1016/j.cell.2015.09.029
- 视频: https://www.youtube.com/watch?v=C59kJEfZuJ8

### 仿真路线图与伦理

脑仿真的路线图、成本估计及其道德问题。

#### What Must a Brain Simulation Retain to Preserve Experience? — Giulio Ruffini (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 人类, 脑模型
- 核心想法: 复制心智之前，先弄清体验寄身于哪种结构。
- 内容: 如果要模拟一个大脑，哪些组织结构必须保留，体验才能一并保留？Ruffini 提出，用动力学仍然自洽的简化描述来比较大脑与它的仿真器，并从数学上说明：对于一个追踪世界的智能体，足够精确的仿真器必须包含什么。他认为，意识上传必须先从活人身上测出这种组织结构。
- 方法: 理论研究：动力系统的粗粒化，并给出关于有限状态仿真器的证明。
- 注: 这是一个把体验视为基本事实的理论提案，核心主张仍是假说。
- 论文: https://arxiv.org/abs/2612.43578 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.43578

#### State of Brain Emulation Report 2025 — Niccolò Zanichelli, Maximilian Schons, Isaak Freeman, Philip Shiu, Anton Arkhipov (2025)
- 类型: 综述与观点 · 状态: 预印本 · 方式: 计算机内 · 系统: 线虫, 斑马鱼, 果蝇, 小鼠
- 核心想法: 瓶颈在数据：一份 2025 年的“大脑上传”进度报告。
- 内容: 自 Sandberg 与 Bostrom 2008 年以来对脑仿真的第一次系统性重估，围绕功能记录、结构测绘、仿真与具身三项能力，覆盖线虫、幼年斑马鱼、果蝇、小鼠和人类。核心结论是：瓶颈在数据，而不在硬件或算法；目前还没有任何生物的完整大脑在单神经元分辨率下被记录过，作者估计全球直接从事脑仿真的人不到 500 人。
- 方法: 为期一年的专家评审，贡献者来自连接组学、神经记录与建模领域。
- 注: CC BY 4.0 许可，并存档于 Zenodo；项目网站有一页“速览”摘要。
- 论文: https://arxiv.org/abs/2510.15745 (arXiv preprint)
- 页面: https://state-of-brain-emulation-report-2025.pages.dev/

#### Whole Brain Emulation as an Anchor for AI Welfare — Sturb (2025)
- 类型: 综述与观点 · 方式: 计算机内 · 系统: 人类, 脑模型, 语言模型
- 核心想法: 如果仿真大脑在道德上算数，那么 LLM 需要和它共享什么？
- 内容: 一篇论述文章：在功能主义下，全脑仿真很可能具有道德地位，因此这种地位来自计算结构而非生物学。作者把它作为讨论 AI 福祉的参照点，并把“LLM 的情绪表征几何与人类情感相似”这类可解释性发现视为必要而非充分的信号。
- 方法: 基于功能主义与可解释性研究结果的哲学论证。
- 注: LessWrong 帖子，未经同行评审；作者自述对具体层面的主张并不确定。
- 论文: https://www.lesswrong.com/posts/ooCiXHFzoob8FiFDm/whole-brain-emulation-as-an-anchor-for-ai-welfare (LessWrong)
- 页面: https://www.lesswrong.com/posts/ooCiXHFzoob8FiFDm/whole-brain-emulation-as-an-anchor-for-ai-welfare

#### A roadmap to scale connectomics to entire mammalian brains — Andrew Payne et al. (E11 Bio) (2024)
- 类型: 综述与观点 · 系统: 小鼠
- 核心想法: 小鼠连接组的瓶颈是校对的钱；换一种显微镜，就换一套算术。
- 内容: E11 Bio 关于小鼠全脑连接组成本的论证。小鼠大脑约是果蝇的 6,500 倍；引用 Wellcome Trust 的估算，基于电镜的校对一项就需 70–210 亿、历时 7–15 年，占总成本 95% 以上。E11 的目标是借助膨胀显微和蛋白条形码（PRISM）把成本至少降低 100 倍，并预测五年内完成小鼠全脑连接组。
- 方法: 对比电镜流程与膨胀显微条形码方案的成本模型。
- 注: 非营利机构的路线图，未经同行评审；预测均为 E11 自己的判断。
- 论文: https://www.e11.bio/blog/roadmap (E11 Bio blog)
- 页面: https://www.e11.bio/blog/roadmap

#### I am my connectome — Sebastian Seung (2010)
- 类型: 演讲与视频 · 系统: 人类
- 核心想法: 你就是你的接线：连接组学背后的口号。
- 内容: Sebastian Seung 的 TED 演讲，提出个人身份与记忆存在于连接组即神经元之间的连接模式之中，并阐述为什么要测绘它。Seung 后来共同主持了 FlyWire，产出了第一份成年果蝇完整连接组。
- 方法: 公开演讲。
- 页面: https://www.ted.com/talks/sebastian_seung_i_am_my_connectome

#### Whole Brain Emulation: A Roadmap — Anders Sandberg, Nick Bostrom (2008)
- 类型: 综述与观点 · 方式: 计算机内 · 系统: 人类, 脑模型
- 核心想法: 扫描、转译、模拟：上传大脑的最初计划。
- 内容: 牛津人类未来研究所的技术报告（#2008-3），为全脑仿真确立了基本框架。报告源自 2007 年的一次研讨会，勾勒了需要发展或完善的技术（扫描、转译为模型、模拟），以及关键的不确定性，包括大脑需要在哪个细节层级上被仿真。
- 方法: 基于研讨会的技术路线图与尺度分离分析。
- 注: 技术报告，未经同行评审。2025 年的《脑仿真现状报告》是它的第一次系统性更新。视频：Sandberg 2010 年在 Google 关于全脑仿真的演讲。
- 论文: https://www.futureofhumanityinstitute.org/s/2008-3.pdf (Future of Humanity Institute, Technical Report #2008-3)
- 视频: https://www.youtube.com/watch?v=kRB6Qzx9oXs
- 页面: https://www.futureofhumanityinstitute.org/s/2008-3.pdf

### 脑图谱与细胞普查

细胞类型图谱与参考脑，为表征提供“地址”。

#### Feedforward alignment as a common wiring principle in artificial and biological networks — Lihao Guo, Arvind Kumar, Tomoki Fukai (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 线虫, 果蝇, 小鼠, 视觉模型
- 核心想法: 一个神经元听谁的，预示了它对谁说话；大脑和训练后的网络都是如此。
- 内容: 训练后的人工网络与真实连接组有一个共同的布线习惯：输入强的神经元输出也强，输入相似的神经元输出也相似。在多层感知机中，学习会形成这种模式；如果事先就按它来设置，深层网络就能避开随深度而来的学习变慢。线虫、成年果蝇和小鼠视觉皮层的连接组里也有同样的模式。
- 方法: 在训练后的网络和三份已发表的连接组中，衡量输入相似性与输出相似性的吻合程度。
- 注: 这是结构上的相似，并不说明大脑是用同样的学习规则形成这种布线的。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.23.776257v1 (bioRxiv preprint) doi:10.64898/2026.12.23.776257
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.23.776257v1
- 代码: https://github.com/weirdoglh/FeedforwardAlignment

#### NeuronFlow: Volumetric image generation and segmentation for connectomics — F. Rieger, Z. Urbanova, A.-M. Lacatusu, … J. M. Kornfeld (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 鸣禽, 视觉模型
- 核心想法: 学会画出脑组织，也就学会了读它的线路。
- 内容: 在脑显微图像中追踪神经元，至今仍需要昂贵的人工校正。NeuronFlow 先在无标签的情况下学会生成逼真的三维显微图像，再微调去分割神经元。据报告，它没有使用斑胸草雀基准数据集的神经元标签，就在该基准上取得了目前最好的重建结果，在从未见过的数据集上也有效。团队还发布了合成基准 NISB。
- 方法: 潜空间 Transformer 先在无标签体数据上用流匹配预训练，再用已有分割微调。
- 注: 合成体数据用于训练和测试工具，并不是关于真实大脑的数据。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.30.777319v1 (bioRxiv (preprint)) doi:10.64898/2026.12.30.777319
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.30.777319v1

#### A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain — Zizhen Yao, Cindy T. J. van Velthoven, Michael Kunst, … Hongkui Zeng (2023)
- 类型: 数据集 · 状态: 同行评审 · 方式: 离体 · 系统: 小鼠
- 核心想法: 小鼠大脑里的每个细胞都有了类型和地址。
- 内容: 小鼠全脑细胞类型图谱，结合约 700 万个细胞的单细胞 RNA 测序（质控后约 400 万个）和约 430 万个细胞的 MERFISH 空间转录组。细胞被分为 34 个大类、338 个亚类、1,201 个超类型和 5,322 个簇，可在线通过 Allen Brain Cell Atlas 浏览。
- 方法: 单细胞 RNA 测序加 MERFISH，整合为注册到 Allen CCF 的分层分类体系。
- 注: 2023 年 12 月 BICCN 小鼠全脑专辑的旗舰论文。
- 论文: https://doi.org/10.1038/s41586-023-06812-z (Nature) doi:10.1038/s41586-023-06812-z
- 页面: https://portal.brain-map.org/

#### Transcriptomic diversity of cell types across the adult human brain — Kimberly Siletti, Rebecca Hodge, Alejandro Mossi Albiach, … Sten Linnarsson (2023)
- 类型: 数据集 · 状态: 同行评审 · 方式: 离体 · 系统: 人类
- 核心想法: 第一份覆盖成人整个大脑的细胞类型普查。
- 内容: 对 3 位遗体捐献者的前脑、中脑和后脑约 100 个解剖部位、超过 300 万个细胞核做单核 RNA 测序。普查得到 461 个簇和 3,313 个亚簇，大体按发育起源组织，中脑和后脑神经元的多样性尤其高。
- 方法: 对约 100 个解剖部位做单核 RNA 测序并分层聚类。
- 注: Science 许可限制，卡片以文字呈现。
- 论文: https://doi.org/10.1126/science.add7046 (Science) doi:10.1126/science.add7046
- 视频: https://www.youtube.com/watch?v=Q54Lqjqh9GM

#### A multimodal cell census and atlas of the mammalian primary motor cortex — BRAIN Initiative Cell Census Network (BICCN) (2021)
- 类型: 数据集 · 状态: 同行评审 · 方式: 离体 · 系统: 小鼠, 人类, 其他动物
- 核心想法: 同一块皮层，用所有方式同时测量，并在三个物种间对齐。
- 内容: BRAIN 计划细胞普查网络（BICCN）的第一个成果：对初级运动皮层协同开展单细胞转录组、染色质可及性、DNA 甲基化、空间转录组、形态、电生理和输入—输出映射。跨物种分析得到一个从小鼠到狨猴再到人类都保守的转录组类型共识分类。
- 方法: 多模态单细胞测量，通过跨模态计算分析整合。
- 论文: https://doi.org/10.1038/s41586-021-03950-0 (Nature) doi:10.1038/s41586-021-03950-0

#### The Allen Mouse Brain Common Coordinate Framework: A 3D Reference Atlas — Quanxin Wang, Song-Lin Ding, Yang Li, … Lydia Ng (2020)
- 类型: 数据集 · 状态: 同行评审 · 方式: 离体 · 系统: 小鼠
- 核心想法: 所有小鼠数据集都要对齐的共同坐标系。
- 内容: CCFv3 是小鼠大脑的标准三维参考空间：由 1,675 只年轻成年小鼠的数据构建 10 微米体素平均模板，并在三维中划分出 43 个同型皮层区及其分层、329 个皮层下灰质结构、81 条纤维束和 8 个脑室结构。
- 方法: 连续双光子断层成像平均与多模态三维分区。
- 论文: https://doi.org/10.1016/j.cell.2020.04.007 (Cell) doi:10.1016/j.cell.2020.04.007
- 页面: https://atlas.brain-map.org/

#### A multi-modal parcellation of human cerebral cortex — Matthew F. Glasser, Timothy S. Coalson, Emma C. Robinson, … David C. Van Essen (2016)
- 类型: 数据集 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 现代人类皮层地图：每侧半球 180 个区。
- 内容: 利用人类连接组计划（HCP）的多模态磁共振数据，作者在 210 名健康青年的群体平均上每侧半球划出 180 个皮层区：97 个是新的，83 个此前已有报道。一个机器学习分类器能在新被试中检出 96.6% 的皮层区，包括分区布局不典型的个体。
- 方法: 基于 HCP 磁共振中结构、功能、连接与拓扑的半自动分区。
- 论文: https://doi.org/10.1038/nature18933 (Nature) doi:10.1038/nature18933
- 页面: https://www.humanconnectome.org/

#### BigBrain: An Ultrahigh-Resolution 3D Human Brain Model — Katrin Amunts, Claude Lepage, Louis Borgeat, … Alan C. Evans (2013)
- 类型: 数据集 · 状态: 同行评审 · 方式: 离体 · 系统: 人类
- 核心想法: 一个完整的人脑，一片一片地，以 20 微米精度呈现。
- 内容: 一个人脑在接近细胞分辨率（20 微米）下的三维模型，由 7,404 张组织切片重建并免费公开。BigBrain 让研究者能提取微观数据用于建模与模拟，并检验超越 Brodmann 和 von Economo 经典分区的假设。
- 方法: 组织切片、染色、扫描与三维重建。
- 论文: https://doi.org/10.1126/science.1235381 (Science) doi:10.1126/science.1235381
- 页面: https://bigbrainproject.org/

#### Genome-wide atlas of gene expression in the adult mouse brain — Ed S. Lein, Michael J. Hawrylycz, Nancy Ao, … Allan R. Jones (2007)
- 类型: 数据集 · 状态: 同行评审 · 方式: 离体 · 系统: 小鼠
- 核心想法: 让大规模开放脑数据成为常态的那份图谱。
- 内容: 最初的艾伦小鼠脑图谱：用自动化高通量原位杂交生成、覆盖成年小鼠大脑约 20,000 个基因表达的解剖学全面数字图谱，连同基于图像的信息学工具在线公开。
- 方法: 自动化原位杂交与图像信息学。
- 论文: https://doi.org/10.1038/nature05453 (Nature) doi:10.1038/nature05453
- 页面: https://atlas.brain-map.org/

## 大脑中的神经编码

生物大脑如何表征世界：空间地图、物体空间、群体动力学、语言网络，以及揭示这些表征的大规模记录，跨越不同物种。

### 空间、地图与导航

位置细胞、网格细胞、头朝向细胞，以及它们构成的认知地图。

#### One rule to wire them all: head direction rings and grid tori — Caswell Barry, William de Cothi, Sarah Shipley (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 小鼠
- 核心想法: 大脑的罗盘与地图，可能长自同一种波。
- 内容: 头朝向细胞的群体活动构成一个环，网格细胞则构成一个环面，而且幼年动物在开始探索之前就已出现两者的特征。这个模型说明，同一条发育规则如何建成两者：神经元片层中的自发活动形成行波，赫布可塑性从中学习——条带波产生环形吸引子，斜向移动的六边形点阵产生环面吸引子。模型预测相位在组织上周期性重复排列，已发表的小鼠内嗅皮层记录支持这种图谱。
- 方法: 模拟带有侧向相互作用和赫布学习的发育中神经片层，并与已发表的记录比较。
- 注: 这是建模研究：预测只与已发表的记录作了比较，没有在发育中的动物上检验。
- 论文: https://doi.org/10.64898/2026.12.18.775151 (bioRxiv preprint) doi:10.64898/2026.12.18.775151
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.18.775151v1

#### The operation of the Drosophila central complex during inverted locomotion — Peter Mussells Pires, Stephen C. Thornquist, Jazz L. Weisman, L. F. Abbott, Gaby Maimon (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 果蝇
- 核心想法: 把果蝇倒过来，它的指南针并不翻转，也许它本来就不是那种意义上的指南针。
- 内容: 果蝇倒着走时，体内的“指南针”会怎样？无论正立还是倒立，左转时 EPG 神经元的活动峰都朝同一方向转动；刺激负责转向的 PFL3 神经元，果蝇也总是转向身体的同一侧。如果它真是以北方这类固定方向为参照的指南针，信号应当反过来，因此作者讨论了另外三种解释，其中之一是：它表示以果蝇自身为参照、朝向某个地标的角度。
- 方法: 在联动小球上做双光子成像，在小室中做光遗传刺激，比较正立与倒立行走。
- 注: 成像比较只用了五只果蝇。论文排除了一种解读，但没有在其余几种之间作出选择。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.20.775616v1 (bioRxiv preprint) doi:10.64898/2026.12.20.775616
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.20.775616v1

#### Toroidal topology of population activity in grid cells — Richard J. Gardner, Erik Hermansen, Marius Pachitariu, … Edvard I. Moser (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 大鼠
- 核心想法: 网格编码住在一个甜甜圈上。
- 内容: 用 Neuropixels 同时记录数百个网格细胞，并用拓扑数据分析发现：同一模块网格细胞的联合活动落在一个环面（torus）上，正如二维连续吸引子网络所预测的那样。环面上的位置对应动物在环境中的位置，这一环面结构在不同环境中以及睡眠时都保持不变。
- 方法: 在大鼠内侧内嗅皮层做高密度 Neuropixels 记录，用持续上同调和流形解码分析。
- 论文: https://doi.org/10.1038/s41586-021-04268-7 (Nature) doi:10.1038/s41586-021-04268-7

#### The intrinsic attractor manifold and population dynamics of a canonical cognitive circuit across waking and sleep — Rishidev Chaudhuri, Berk Gerçek, Biraj Pandey, Adrien Peyrache, Ila Fiete (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠
- 核心想法: 只从活动的形状，就找出一个回路在编码什么变量。
- 内容: 作者只用群体活动、不借助任何刺激或行为信息，就发现哺乳动物头朝向回路的状态描出一个一维的环。这个环是等距的，在清醒和快速眼动睡眠中保持不变，直接证明了连续吸引子动力学，并表明限制记忆精度的是外部噪声而非内部噪声。
- 方法: 对清醒与睡眠期的头朝向细胞群做无监督流形学习（SPUD）。
- 注: 视频：通讯作者 Ila Fiete 关于大脑认知地图的演讲。
- 论文: https://doi.org/10.1038/s41593-019-0460-x (Nature Neuroscience) doi:10.1038/s41593-019-0460-x
- 视频: https://www.youtube.com/watch?v=vGAhQwH6-90

#### The hippocampus as a predictive map — Kimberly L Stachenfeld, Matthew M Botvinick, Samuel J Gershman (2017)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 大鼠, 脑模型
- 核心想法: 地图其实是一种预测：位置细胞编码你接下来可能去哪里。
- 内容: 作者追问：什么样的空间表征最有利于获取未来奖励？他们认为位置细胞编码的是一种预测性（后继）表征，这能解释位置细胞对奖励的敏感和对策略的依赖；内嗅皮层的网格细胞则构成这张预测地图的低维基底，有助于去噪和多尺度规划。
- 方法: 强化学习理论（后继表征）与位置细胞、网格细胞数据的对照。
- 注: 连接神经编码与强化学习智能体的桥梁。视频：第一作者 Kimberly Stachenfeld 关于结构化预测模型的演讲。
- 论文: https://doi.org/10.1038/nn.4650 (Nature Neuroscience) doi:10.1038/nn.4650
- 视频: https://www.youtube.com/watch?v=UQ7BB7R4JC8

#### Organizing conceptual knowledge in humans with a gridlike code — Alexandra O. Constantinescu, Jill X. O’Reilly, Timothy E. J. Behrens (2016)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 大脑也许用同一张网格，在房间里和在概念里导航。
- 内容: 当人类在一个由连续的二维概念知识构成的空间中“导航”时，出现了与空间导航时网格细胞相同的六重对称 fMRI 信号，且位于相似的脑区。这一信号在相隔一小时和一周以上的扫描中都保持一致。
- 方法: 在连续二维概念空间中导航时做 fMRI 六向分析。
- 注: 视频：通讯作者 Tim Behrens 关于行为结构映射的演讲。
- 论文: https://doi.org/10.1126/science.aaf0941 (Science) doi:10.1126/science.aaf0941
- 视频: https://www.youtube.com/watch?v=JGwyHXigSQc

#### Neural dynamics for landmark orientation and angular path integration — Johannes D. Seelig, Vivek Jayaraman (2015)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 果蝇
- 核心想法: 在果蝇大脑里，可以直接看到一个真正的环形吸引子。
- 内容: 对在虚拟现实中踩球行走的头部固定果蝇做双光子成像，发现铺满环形椭球体的神经元群编码果蝇相对于环境的朝向。有地标时它跟随视觉地标，在黑暗中依靠自身运动线索，在没有任何线索时仍能持续存在，其动力学提示这是一个环形吸引子。
- 方法: 在闭环虚拟现实行走中做双光子钙成像。
- 注: 图片为 Jayaraman 实验室页面上的果蝇踩球 VR 装置。后来的连接组证实了这个环形回路。
- 论文: https://doi.org/10.1038/nature14446 (Nature) doi:10.1038/nature14446
- 页面: https://www.janelia.org/lab/jayaraman-lab

#### Microstructure of a spatial map in the entorhinal cortex — Torkel Hafting, Marianne Fyhn, Sturla Molden, May-Britt Moser, Edvard I. Moser (2005)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 大鼠
- 核心想法: 大脑用六边形坐标网格铺满空间。
- 内容: 在背尾侧内嗅皮层发现网格细胞：每个细胞在大鼠位于一张铺满环境的正三角形网格的任一顶点时放电。相邻细胞方向和间距相同、相位不同；间距从背侧到腹侧逐渐增大；地图锚定于地标，但地标消失后依然存在，提示其基于路径积分。
- 方法: 在开放场地中觅食的大鼠内侧内嗅皮层做四极电极记录。
- 注: 获 2014 年诺贝尔奖（May-Britt 与 Edvard Moser）。图片：网格细胞空间自相关图，来自 Wikimedia Commons。
- 论文: https://doi.org/10.1038/nature03721 (Nature) doi:10.1038/nature03721

#### Head-direction cells recorded from the postsubiculum in freely moving rats. I. Description and quantitative analysis — JS Taube, RU Muller, JB Ranck (1990)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 大鼠
- 核心想法: 大脑的指南针：按头部朝向调谐的神经元。
- 内容: 在自由活动大鼠的后下托中，约 26% 的神经元按头部在水平面上的朝向放电，与行为、位置和躯干姿势无关。每个细胞的放电率调谐曲线都可以用三角函数很好地描述，这为大脑的“地图”补上了一枚“指南针”。
- 方法: 在圆柱形场地中用 LED 追踪头部，同时做单神经元记录。
- 注: 没有找到开放许可的图片，卡片以文字呈现。
- 论文: https://doi.org/10.1523/JNEUROSCI.10-02-00420.1990 (The Journal of Neuroscience) doi:10.1523/JNEUROSCI.10-02-00420.1990
- 视频: https://www.youtube.com/watch?v=1IQGGLMvea8

#### The hippocampus as a spatial map. Preliminary evidence from unit activity in the freely-moving rat — J. O'Keefe, J. Dostrovsky (1971)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 大鼠
- 核心想法: 一个只在“你在这里”时放电的神经元。
- 内容: 位置细胞的开山报告：自由活动大鼠的海马单个神经元只在动物处于环境中某个特定位置时放电。这开启了“海马里有一张认知地图”的观念，并因此与 May-Britt 和 Edvard Moser 共同获得 2014 年诺贝尔奖。
- 方法: 在自由活动大鼠海马中做慢性单神经元记录。
- 注: 简短通讯，摘要未被索引，因此不引用数字。图片为 Wikimedia Commons 上的位置细胞放电示例。
- 论文: https://doi.org/10.1016/0006-8993(71)90358-1 (Brain Research) doi:10.1016/0006-8993(71)90358-1
- 页面: https://www.nobelprize.org/prizes/medicine/2014/summary/

### 视觉与物体表征

从 V1 到下颞叶皮层：面孔区块、物体空间及其坐标轴。

#### Face neurons resist optogenetic perturbation while processing faces — Behnam Karami, Reza Azadi, Alvin X. Dinh, Caspar M. Schwiedrzik, Arash Afraz (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 猕猴
- 核心想法: 一旦看到面孔，网络就会守住这个状态。
- 内容: 研究者用光去推动两只猕猴面孔选择性皮层里的神经元，同时让它们看图片。看面孔时，这些神经元比看其他东西时更难被推动；面孔区以外的对照区域则没有这种现象。这种抵抗在几毫秒内出现，说明是局部回路在稳住当前的表征。
- 方法: 在观看面孔与非面孔图片时，对下颞叶皮层同时进行光遗传刺激和记录。
- 注: 仅两只动物，作者也没有排除前馈过滤的作用。这对向大脑写入图像很重要：网络已在工作时，同样的刺激可能效果更小。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.22.776082v1 (bioRxiv preprint) doi:10.64898/2026.12.22.776082
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.22.776082v1

#### A map of object space in primate inferotemporal cortex — Pinglei Bao, Liang She, Mason McGill, Doris Y. Tsao (2020)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 猕猴, 视觉模型
- 核心想法: 下颞叶皮层是一张物体空间地图，坐标轴可以从深度网络中取得。
- 内容: 作者结合 fMRI、微刺激、电生理和一个为物体分类训练的深度网络，构建了低维物体空间，发现单个下颞叶细胞把物体投影到该空间的特定轴上。按偏好轴的前两个主成分，细胞聚成四个网络，形成一张物体空间地图；这张地图在视角不变性逐级增强的三个阶段中重复出现，已知的面孔区和身体区只是这张粗略地图的一部分。
- 方法: 由 AlexNet 得到物体空间，在猕猴中做 fMRI 定位、单神经元记录与微刺激。
- 注: 图片：Caltech Magazine 为介绍此项工作配的插图。
- 论文: https://doi.org/10.1038/s41586-020-2350-5 (Nature) doi:10.1038/s41586-020-2350-5
- 页面: https://magazine.caltech.edu/post/object-lesson

#### The Code for Facial Identity in the Primate Brain — Le Chang, Doris Y. Tsao (2017)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 猕猴
- 核心想法: 面孔细胞是沿着一条轴做测量，而不是认出某个人。
- 内容: 作者把面孔表示为高维线性“形状—外观”空间中的点，发现每个面孔细胞的放电率正比于面孔在某一条轴上的投影。利用这一轴编码，他们能从群体反应中解码出面孔，还合成了外观迥异却让同一个细胞产生相同反应的面孔，推翻了“面孔细胞编码特定身份”的传统看法。
- 方法: 用参数化面孔刺激记录猕猴面孔区块单神经元，并做线性解码。
- 注: 视频：Doris Tsao 关于面孔神经表征的演讲。
- 论文: https://doi.org/10.1016/j.cell.2017.05.011 (Cell) doi:10.1016/j.cell.2017.05.011
- 视频: https://www.youtube.com/watch?v=EWe4mLYcdgY

#### A Cortical Region Consisting Entirely of Face-Selective Cells — Doris Y. Tsao, Winrich A. Freiwald, Roger B. H. Tootell, Margaret S. Livingstone (2006)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 猕猴
- 核心想法: fMRI 指路、电极确认：一块几乎全由面孔细胞组成的皮层。
- 内容: 作者先用 fMRI 在两只猕猴中定位最大的面孔选择区，再在其中记录单神经元，发现几乎所有（97%）对视觉有反应的神经元都强烈地只对面孔反应。这确立了面孔区块是可以逐个细胞研究的专用皮层模块。
- 方法: 在 fMRI 引导下对猕猴面孔区块做单神经元记录。
- 注: 视频：Kavli 奖关于 Tsao 面孔区块研究的短片（2024 年 Kavli 神经科学奖）。
- 论文: https://doi.org/10.1126/science.1119983 (Science) doi:10.1126/science.1119983
- 视频: https://www.youtube.com/watch?v=QfoEat3QyE0

#### The Fusiform Face Area: A Module in Human Extrastriate Cortex Specialized for Face Perception — Nancy Kanwisher, Josh McDermott, Marvin M. Chun (1997)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 人类皮层里专门处理面孔的一小块区域。
- 内容: fMRI 在 15 名被试中的 12 人梭状回里找到一个对面孔反应强于对各种物体反应的区域。在每位被试中单独定义该区域后，它又通过了进一步检验：完整面孔强于打乱面孔，面孔强于房屋和手，在匹配任务中对四分之三侧面面孔反应也更强。
- 方法: 个体被试功能定位 fMRI，配合多组对照比较。
- 注: 图片：NIH 的梭状回面孔区示意图，来自 Wikimedia Commons（公有领域）。Kanwisher 与 Tsao、Freiwald 共获 2024 年 Kavli 奖。
- 论文: https://doi.org/10.1523/JNEUROSCI.17-11-04302.1997 (The Journal of Neuroscience) doi:10.1523/JNEUROSCI.17-11-04302.1997

#### Receptive fields of single neurones in the cat's striate cortex — D. H. Hubel, T. N. Wiesel (1959)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 其他动物
- 核心想法: 视觉从检测有朝向的边缘的神经元开始。
- 内容: 猫初级视觉皮层的单个神经元对特定朝向和位置的长条与边缘反应最强，而对弥散光几乎不反应。这项关于皮层感受野的奠基研究获得了 1981 年诺贝尔奖，也是现代视觉网络中卷积直觉的源头。
- 方法: 对麻醉的猫呈现屏幕光刺激，同时做单神经元记录。
- 注: 早期论文，没有索引摘要；描述基于标题与广为记载的结果。图片：朝向选择性记录示意图，来自 Wikimedia Commons。
- 论文: https://doi.org/10.1113/jphysiol.1959.sp006308 (The Journal of Physiology) doi:10.1113/jphysiol.1959.sp006308

### 群体动力学与流形

把神经活动看作低维流形上的轨迹。

#### Simultaneous, cortex-wide dynamics of up to 1 million neurons reveal unbounded scaling of dimensionality with neuron number — Jason Manley, Sihao Lu, Kevin Barber, … Alipasha Vaziri (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠
- 核心想法: 记录的神经元越多，发现的维度就越多，目前还看不到上限。
- 内容: 作者近乎同时成像小鼠整个皮层多达 100 万个神经元，发现活动的维度随记录神经元数量增加而持续增长。一半的方差集中在 16 个与行为相关的维度，但其余不断增长的部分由精细、遍布全皮层、暂时找不到行为或感觉对应物的神经元集群构成。
- 方法: 用光珠显微镜在全皮层做细胞分辨率成像，再做维度分析。
- 注: 视频：通讯作者 Alipasha Vaziri 关于单细胞分辨率全皮层体积记录的报告。
- 论文: https://doi.org/10.1016/j.neuron.2024.02.011 (Neuron) doi:10.1016/j.neuron.2024.02.011
- 视频: https://www.youtube.com/watch?v=TGaPM72WdDE

#### Learnable latent embeddings for joint behavioural and neural analysis — Steffen Schneider, Jin Hwa Lee, Mackenzie Weygandt Mathis (2023)
- 类型: 工具与方法 · 状态: 同行评审 · 方式: 计算机内 · 系统: 小鼠, 大鼠, 猕猴, 脑模型
- 核心想法: 用对比学习找到神经编码的形状，并检验它在个体之间是否一致。
- 内容: CEBRA 是一种对比学习方法，以假设驱动或发现驱动的方式联合使用行为与神经数据，得到一致的潜在嵌入。它在多物种、感觉与运动任务的钙成像与电生理数据上得到验证，其潜在空间可用于解码，也能映射空间和复杂的运动学特征。
- 方法: 以行为或时间标签做对比学习，以跨会话一致性为指标。
- 论文: https://doi.org/10.1038/s41586-023-06031-6 (Nature) doi:10.1038/s41586-023-06031-6
- 页面: https://cebra.ai/
- 代码: https://github.com/AdaptiveMotorControlLab/CEBRA

#### High-dimensional geometry of population responses in visual cortex — Carsen Stringer, Marius Pachitariu, Nicholas Steinmetz, Matteo Carandini, Kenneth D. Harris (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠
- 核心想法: 视觉皮层在保持平滑的前提下，尽可能地高维。
- 内容: 作者记录清醒小鼠视觉皮层大规模神经元群对自然图像的反应，发现群体反应是高维的，其方差谱服从幂律：第 n 个主成分的方差按 1/n 缩放。他们证明如果衰减更慢，编码就会失去平滑性，提示“平滑”是神经编码的基本约束。
- 方法: 大规模群体双光子成像、交叉验证 PCA 与理论推导。
- 注: 1/n 方差谱如今常被用来比较大脑与深度网络。图片来自 Stringer 实验室页面。
- 论文: https://doi.org/10.1038/s41586-019-1346-5 (Nature) doi:10.1038/s41586-019-1346-5
- 页面: https://www.janelia.org/lab/stringer-lab

#### Spontaneous behaviors drive multidimensional, brainwide activity — Carsen Stringer, Marius Pachitariu, Nicholas Steinmetz, … Kenneth D. Harris (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠
- 核心想法: 皮层里的大部分“噪声”其实是身体在说话，而且与视觉信号正交。
- 内容: 作者记录小鼠视觉皮层超过 10,000 个神经元，发现所谓“自发”活动稳定地编码一个高维潜在状态，部分与小鼠当下的行为相关，且不仅出现在视觉皮层，而是遍布前脑。视觉刺激并不打断它，而是在与之正交的维度上叠加刺激表征。
- 方法: 视觉皮层大规模双光子成像，结合行为监测与前脑各区的记录。
- 注: 视频：HHMI Janelia 关于小鼠视觉皮层大规模记录的短片。
- 论文: https://doi.org/10.1126/science.aav7893 (Science) doi:10.1126/science.aav7893
- 视频: https://www.youtube.com/watch?v=5Ab7W8kbo0g

#### Inferring single-trial neural population dynamics using sequential auto-encoders — Chethan Pandarinath, Daniel J. O’Shea, Jasmine Collins, … David Sussillo (2018)
- 类型: 模型 · 状态: 同行评审 · 方式: 侵入式 · 系统: 猕猴, 人类, 脑模型
- 核心想法: 一个能看见单次放电背后隐藏动力学的深度网络。
- 内容: LFADS（基于动力系统的潜在因子分析）是一种深度序列自编码器，可从单次试验的放电中推断潜在动力学。在猕猴和人类运动皮层数据上，它能预测行为、给出精确的单试次放电率估计、推断与选择相关的扰动，并把相隔数月记录的会话拼接起来。
- 方法: 以 RNN 为生成器的序列变分自编码器，拟合到放电序列上。
- 注: 当今神经数据基础模型的前身之一。视频：Simons Institute 以论文同名为题的报告。
- 论文: https://doi.org/10.1038/s41592-018-0109-9 (Nature Methods) doi:10.1038/s41592-018-0109-9
- 视频: https://www.youtube.com/watch?v=08xa7bE5iTQ

#### Neural Manifolds for the Control of Movement — Juan A. Gallego, Matthew G. Perich, Lee E. Miller, Sara A. Solla (2017)
- 类型: 综述与观点 · 状态: 同行评审 · 方式: 侵入式 · 系统: 猕猴
- 核心想法: 去看流形，而不是单个神经元。
- 内容: 一篇观点文章：许多皮层中的神经动力学落在由“神经模式”（相关活动模式）张成的低维流形上，运动行为由这些模式随时间的激活产生，而不是由单个神经元的调谐产生。
- 方法: 综合运动皮层群体记录的观点文章。
- 注: 后续工作（如 Safaie 等 2023 年跨个体保持的动力学）所依托的流形框架。视频：Gallego 2024 年讨论跨个体保持的神经动力学。
- 论文: https://doi.org/10.1016/j.neuron.2017.05.025 (Neuron) doi:10.1016/j.neuron.2017.05.025
- 视频: https://www.youtube.com/watch?v=AwoCJnKoIsc

#### Context-dependent computation by recurrent dynamics in prefrontal cortex — Valerio Mante, David Sussillo, Krishna V. Shenoy, William T. Newsome (2013)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 猕猴, 脑模型
- 核心想法: 用猴子的任务训练一个 RNN，它就能解释猴子的神经元。
- 内容: 猴子需要根据情境选择并整合带噪声的运动或颜色证据。前额叶单个神经元的复杂反应，在群体层面上可以理解为同一个动力学过程；一个训练好的循环神经网络重现了这一过程，揭示出“选择”与“整合”在同一回路中完成的机制。
- 方法: 猕猴前额叶群体记录，并对训练好的 RNN 做逆向工程。
- 注: 没有开放许可的图片，卡片以文字呈现。
- 论文: https://doi.org/10.1038/nature12742 (Nature) doi:10.1038/nature12742
- 视频: https://www.youtube.com/watch?v=9W8fzCYDdPA

#### Neural population dynamics during reaching — Mark M. Churchland, John P. Cunningham, Matthew T. Kaufman, … Krishna V. Shenoy (2012)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 猕猴
- 核心想法: 运动皮层是一个会旋转的动力系统，而不是一张运动参数表。
- 内容: 运动皮层在伸手动作中的群体活动并不是在表征运动参数，而是包含一个短暂但强烈的旋转（振荡）成分，这对非周期性动作来说出人意料。振荡的幅度和相位由准备状态自然决定，提示运动准备是在为一个动力系统设定初始条件。
- 方法: 猕猴运动皮层多电极记录，用 jPCA 分析。
- 注: 没有开放许可的图片，卡片以文字呈现。
- 论文: https://doi.org/10.1038/nature11129 (Nature) doi:10.1038/nature11129
- 视频: https://www.youtube.com/watch?v=aFkwFTI8RnQ

### 人脑中的语言与意义

语言网络与遍布皮层的语义地图。

#### Neural representations of cognition in Broca’s area — Erin M. Kunz, Sasidhar Madugula, Alessandro M. Vargas, Hannah Cui, et al. (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 人类
- 核心想法: 布罗卡区编码的也许是你在对词语做什么，而不是词语本身。
- 内容: 研究者在两名 BrainGate2 试验参与者的布罗卡区记录神经元放电。参与者大声复述单词时，活动几乎不反映具体是哪个词；而当他们通过押韵、解类比等操作来产生单词时，活动强烈编码的是操作本身，而不是单词。把旋律倒过来这类非语言操作，在同一区域也有表征。
- 方法: 在复述、押韵、类比和旋律任务中做皮层内多单元记录。
- 注: 只有两名参与者。该预印本没有开放许可，故不展示图片。
- 论文: https://doi.org/10.64898/2026.12.07.772117 (bioRxiv preprint) doi:10.64898/2026.12.07.772117
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.07.772117v1

#### A causal spatiotemporal atlas of speech production — Jianxun Ren, Yafei Zhu, Weigang Cui, Feng Wang, et al. (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 人类
- 核心想法: 说话是五个相邻网络之间的接力，每个网络出错的方式各不相同。
- 内容: 这一图谱在同一套个体化网络框架内结合了精准 fMRI（12 人）、皮层脑电（118 人，3,802 个电极）和直接电刺激（13 人，1,205 次试验）。言语产生呈级联过程：先是语言网络，再到负责言语动作排序的行动模式网络，然后是控制呼吸、喉部和面部的网络。干扰不同网络会造成不同的障碍：命名不能、言语失用、呼吸困难和构音障碍。
- 方法: 在个体化功能网络中对齐精准 fMRI、ECoG 时序与直接电刺激（C-STiM）。
- 注: 对言语脑机接口的植入选址有参考价值。论文许可（CC BY-NC-ND）不在本站图片许可范围内，故不展示图片。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.20.774397v1 (bioRxiv preprint) doi:10.64898/2026.12.20.774397
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.20.774397v1

#### Semantic encoding during language comprehension at single-cell resolution — Mohsen Jamali, Benjamin Grannan, Jing Cai, … Ziv M. Williams (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 在人脑中一个神经元一个神经元地读出词义。
- 内容: 在受试者聆听句子和故事时，作者记录左侧语言优势前额叶的单个神经元，发现一些细胞对特定词义有选择性反应，并能区分真词与非词。它们的反应取决于句子语境而非语音形式，神经元集群能实时预测所听词语的宽泛语义类别。
- 方法: 在自然语言理解过程中记录人类前额叶单神经元。
- 注: 侵入式，在神经外科手术中记录。
- 论文: https://doi.org/10.1038/s41586-024-07643-2 (Nature) doi:10.1038/s41586-024-07643-2

#### The language network as a natural kind within the broader landscape of the human brain — Evelina Fedorenko, Anna A. Ivanova, Tamar I. Regev (2024)
- 类型: 综述与观点 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 语言在大脑中是一个独立的系统，与思维相分离。
- 内容: 一篇综述，论证核心语言网络（左侧额叶与颞叶区域）内部高度互连、与输入输出模态无关、对语言具有因果重要性且只对语言有选择性。它很可能储存语言知识、组合词语和构式，并与感知运动机制及知识推理系统协作，但又与它们相互区分。
- 方法: 综合 fMRI、颅内记录、损伤和个体差异研究证据的综述。
- 注: 是比较 LLM 与大脑语言网络时的核心参考。
- 论文: https://doi.org/10.1038/s41583-024-00802-4 (Nature Reviews Neuroscience) doi:10.1038/s41583-024-00802-4
- 视频: https://www.youtube.com/watch?v=YollRkMm5kA
- 页面: https://evlab.mit.edu/

#### Visual and linguistic semantic representations are aligned at the border of human visual cortex — Sara F. Popham, Alexander G. Huth, Natalia Y. Bilenko, … Jack L. Gallant (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 看到狗和听到“狗”这个词，落在同一条皮层边界的两侧。
- 内容: 作者在同一批被试中比较无声电影和叙事故事诱发的语义地图：电影驱动视觉皮层内部的语义选择区，故事驱动紧邻其前方的区域。在两者交界处，两张地图逐类别对齐，视觉语义与语言语义连成一张连续的地图。
- 方法: 分别对电影和故事 fMRI 拟合体素级语义编码模型。
- 注: 图片：Gallant 实验室 Brain Viewers 的卡片；该实验室提供语义地图的交互查看器。
- 论文: https://doi.org/10.1038/s41593-021-00921-6 (Nature Neuroscience) doi:10.1038/s41593-021-00921-6
- 页面: https://gallantlab.org/brain-viewers/

#### Natural speech reveals the semantic maps that tile human cerebral cortex — Alexander G. Huth, Wendy A. de Heer, Thomas L. Griffiths, Frédéric E. Theunissen, Jack L. Gallant (2016)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 意义以地图的形式铺满皮层，可以一个词一个词地浏览。
- 内容: 在受试者聆听数小时叙事故事时记录 fMRI，用体素级模型绘制出整个皮层的语义选择性。语义系统呈现出复杂、在个体间似乎一致的格局；一个生成模型据此构建语义图谱，显示每个区域代表哪些相关概念的领域，可在 Gallant 实验室的交互式查看器中浏览。
- 方法: 以自然故事的词向量特征建立体素级编码模型，再用生成模型构建图谱。
- 注: 交互查看器：gallantlab.org 的 Brain Viewers。视频：Alexander Huth 关于语言表征测绘与解码的演讲。
- 论文: https://doi.org/10.1038/nature17637 (Nature) doi:10.1038/nature17637
- 视频: https://www.youtube.com/watch?v=Ub_oqm_RkKc
- 页面: https://gallantlab.org/brain-viewers/
- 演示: https://gallantlab.org/brain-viewers/

#### New Method for fMRI Investigations of Language: Defining ROIs Functionally in Individual Subjects — Evelina Fedorenko, Po-Jang Hsieh, Alfonso Nieto-Castañón, Susan Whitfield-Gabrieli, Nancy Kanwisher (2010)
- 类型: 工具与方法 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 先在每个人身上找到语言网络，再问它在做什么。
- 内容: 提出“语言定位器”：一个简短的 fMRI 对比（句子对比非词串，视觉或听觉皆可），可在每个个体中识别语言敏感区，个体内可重复、个体间有对应。按功能区域而非立体定位坐标汇总数据，使语言的功能特异性显现得更清楚。
- 方法: 以句子对比非词的个体功能定位 fMRI。
- 注: 视频：Ev Fedorenko 在 CMU LTI 关于语言系统的报告。
- 论文: https://doi.org/10.1152/jn.00032.2010 (Journal of Neurophysiology) doi:10.1152/jn.00032.2010
- 视频: https://www.youtube.com/watch?v=AhraRsJHgaY
- 页面: https://evlab.mit.edu/

### 记忆、重放与概念

概念细胞、重放与情景记忆的编码。

#### Inhibitory mechanism for generating hippocampal memory signals in food-caching birds — Albert J. Wakhloo, Roman Huszár, Selmaan Chettih, … Dmitriy Aronov (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 鸣禽
- 核心想法: 一阵抑制，让海马从绘制地点切换到给记忆贴标签。
- 内容: 山雀把食物藏在许多地方，并为每次埋藏生成独有的海马活动模式，即“神经条形码”。对 3,773 个兴奋性和 1,346 个抑制性细胞的记录显示，两类抑制性细胞在普通导航时差别不大，在埋藏的瞬间却截然不同。在作者的模型里，其中一类（类 SST）既稳定网络又打乱网络，使它从位置编码切换到条形码；实测的突触强度符合模型预测。
- 方法: 记录埋藏食物的山雀海马，建立三群体循环网络模型，并由放电时序推断突触强度。
- 注: 细胞类型由电生理特征推断，并非基因标记。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.20.775507v1 (bioRxiv preprint) doi:10.64898/2026.12.20.775507
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.20.775507v1

#### Emergent oscillations as a phase code for sequential memory in recurrent networks — Songhan Zhang, ShiNung Ching (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 脑模型
- 核心想法: 让网络记住一串东西，它会自己长出节律。
- 内容: 研究者训练循环网络记住十个符号组成的序列（每个符号呈现时长随机），稍后再复述。模型中没有预设振荡，但训练后的网络绝大多数都形成了振荡动力学，把序列存储在旋转模态的相位中。只用 10 个符号的序列训练的网络，在 5 到 15 个符号的序列上仍高于随机水平；加入类似生物回路的传导延迟，也有助于网络学会任务。
- 方法: 用 256 个单元、带异质延迟的 RNN 学习序列工作记忆任务，并通过本征模态进行分析。
- 注: 这是理论模型，没有与神经记录对比。
- 论文: https://arxiv.org/abs/2612.40120 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.40120

#### Human memory phenomena emerge in task-trained models — Lucas Gruaz, Aude Maier, Johanni Brea (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 脑模型
- 核心想法: 人类记忆的一些怪癖，也许正是适应有规律世界的好习惯。
- 内容: 研究者训练带有工作记忆和情景记忆的网络完成简单记忆任务，再让它们接受经典的人类记忆实验。九种著名的人类记忆现象，包括错误记忆、首因和近因效应，可以同时出现在一个模型里。即使准确率接近满分，多数现象依然存在，说明其中一些可能是对有结构的世界的适应，而不是记忆的失败。
- 方法: 循环工作记忆加联想式情景记忆，在结构可调的序列上训练，用标准范式测试。
- 注: 与人的吻合是定性的：现象会出现，但并未拟合人类数据。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.23.776370v1 (bioRxiv preprint) doi:10.64898/2026.12.23.776370
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.23.776370v1
- 代码: https://github.com/gruaz-lucas/modeling_human_memory

#### Optogenetic stimulation of a hippocampal engram activates fear memory recall — Xu Liu, Steve Ramirez, Petti T. Pang, … Susumu Tonegawa (2012)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠
- 核心想法: 用光打开一段记忆的细胞，记忆就回来了。
- 内容: 作者用通道视紫红质-2 标记恐惧条件化时活跃的齿状回神经元；之后在另一个环境中仅用光重新激活这些细胞，小鼠就会僵住。对照组（未做恐惧条件化、用 YFP 标记、或在中性环境中标记细胞）都没有僵住，说明重新激活记忆印迹足以引发回忆。
- 方法: 在小鼠海马中做活动依赖的 ChR2 标记与光遗传再激活。
- 注: 图片来自 MIT News 关于此项工作的新闻稿。
- 论文: https://doi.org/10.1038/nature11028 (Nature) doi:10.1038/nature11028
- 页面: https://news.mit.edu/2012/conjuring-memories-artificially-0322

#### Hippocampal “Time Cells” Bridge the Gap in Memory for Discontiguous Events — Christopher J. MacDonald, Kyle Q. Lepage, Uri T. Eden, Howard Eichenbaum (2011)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 大鼠
- 核心想法: 海马像绘制空间一样绘制时间。
- 内容: 海马“时间细胞”在两个关键事件之间的空白延迟中依次在不同时刻放电，同时也编码位置和行为。正如空间线索改变时位置细胞会“重映射”，延迟改变时大多数时间细胞也会“重新计时”，因此海马在时间上分割记忆，就像它在空间上绘制地图。
- 方法: 在延迟物体—气味任务中对大鼠做集群记录。
- 注: 视频：通讯作者 Howard Eichenbaum 关于海马中的空间与时间的讲座。
- 论文: https://doi.org/10.1016/j.neuron.2011.07.012 (Neuron) doi:10.1016/j.neuron.2011.07.012
- 视频: https://www.youtube.com/watch?v=S9QvhAwk7Zc

#### Invariant visual representation by single neurons in the human brain — R. Quian Quiroga, L. Reddy, G. Kreiman, C. Koch, I. Fried (2005)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: “Jennifer Aniston 神经元”：一个细胞对应一个概念，不论它以什么形式出现。
- 内容: 作者在癫痫患者的内侧颞叶记录到一些神经元，它们会被某个人、某个地标或某个物体的迥然不同的照片选择性激活，有时连写出来的名字也能激活它们。这提示存在一种不变、稀疏而明确的编码，可能帮助把知觉转化为长期、抽象的记忆。
- 方法: 对观看图片的神经外科患者用深部电极做单神经元记录。
- 注: 侵入式临床记录。视频：Quiroga 在 FENS 关于概念细胞与记忆的讲座。
- 论文: https://doi.org/10.1038/nature03687 (Nature) doi:10.1038/nature03687
- 视频: https://www.youtube.com/watch?v=TRfV8yhTudY

#### Reactivation of Hippocampal Ensemble Memories During Sleep — Matthew A. Wilson, Bruce L. McNaughton (1994)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 大鼠
- 核心想法: 大脑在睡眠中重放白天走过的路线。
- 内容: 作者在 3 只大鼠中记录海马位置细胞的大型集群，发现在空间行为中一起放电的细胞，在随后的慢波睡眠中更倾向于再次一起放电，比任务前的睡眠更明显。清醒时的经历因此在睡眠中被“重放”，正如记忆巩固理论所预言。
- 方法: 跨行为与睡眠的多四极电极集群记录。
- 注: 视频：Matt Wilson 在 MIT 关于海马、记忆与睡眠的讲座。
- 论文: https://doi.org/10.1126/science.8036517 (Science) doi:10.1126/science.8036517
- 视频: https://www.youtube.com/watch?v=vmE4N0m67AA

### 大规模记录

Neuropixels、介观成像和全脑图谱，同时记录成千上万个神经元。

#### An electrophysiological atlas of the mouse brain — Alon Saguy, Han Yu, Pranav Rai, Kateryna Bougrova, … International Brain Laboratory (2026)
- 类型: 数据集 · 状态: 预印本 · 方式: 侵入式 · 系统: 小鼠
- 核心想法: 基因表达、细胞类型和连接都有全脑参考图谱，电活动也应该有一张。
- 内容: 电生理参考图谱 ElectRA 是一张小鼠全脑电活动特征图谱，由 International Brain Laboratory 12 个实验室的 956 次 Neuropixels 记录构建。它绘出全脑各处的局部场电位和动作电位特征，以及每个位置上单神经元电生理表型的分布；图谱能重现解剖边界，预测留出记录中的特征，还能仅凭电生理信号判断探针所在的脑区。
- 方法: 从 12 个实验室按统一流程采集的 Neuropixels 记录中提取局部场电位、动作电位和波形特征，映射到标准脑坐标，并训练模型预测留出记录的特征和探针位置。
- 注: 预印本（CC BY 4.0），2026 年 12 月 15 日发布。摘要称数据集、训练好的模型、处理流程和交互工具都会公开。它建立在 IBL 全脑图谱（ibl-2025-brain-wide-map）之上。
- 论文: https://doi.org/10.64898/2026.12.12.773144 (bioRxiv) doi:10.64898/2026.12.12.773144
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.12.773144v1

#### An information budget for neural decoding — Michael X Cohen (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 人类
- 核心想法: 先算清一段记录里最多能有多少信息，再谈解码器做得好不好。
- 内容: 解码准确率既被当作神经表征的证据，又是脑机接口的目标，还是神经数据监管的前提，但它把“记录里有多少信息”和“解码器提取得多好”混在了一起。这篇论文提出“解码信息预算”：沿着一个明确的神经编码从放电一路追到电极，计算理想观察者在每一步能得到多少信息，把损失分别归因于测量的物理限制、仪器噪声、与编码无关的脑和身体活动、解码器与训练数据，以及个体差异，并把信息量换算成达到给定准确率所需的记录时长。
- 方法: 把生物物理传递核与真实头模型（EEG）及近场模型（ECoG、皮层内记录）结合起来做模拟，并发布为 Python 包，每个假设都是显式参数。
- 注: 单作者预印本（CC BY 4.0），2026 年 12 月 15 日发布；这是模拟框架，没有新的记录数据。读解码和脑机接口条目时可以把它当作上限参照，也可用于讨论神经数据究竟能透露什么。
- 论文: https://arxiv.org/abs/2612.25541 (arXiv preprint)
- 代码: https://github.com/mikexcohen/ephysbudget

#### JETPAK: Saddling Mice For Untethered Large-Scale Neural Recording — Sasini Wickramatunga, Steven Sawtelle, Sam Jager, … Sue Ann Koay (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 小鼠
- 核心想法: 给小鼠背上背包，就能在它爬楼梯时记录大脑。
- 内容: 这款马鞍包式的背包，让小鼠用身体而不是头来背记录设备。不到两分钟就能绑好，攀爬、跳跃、跌落都不会掉。7.2 克的版本可以记录 Neuropixels 2.0 探针的完整带宽，并记录到一些可能的位置细胞，它们的位置野分布在隧道里、楼梯上和上层平台。
- 方法: 躯干式数据记录器，电池挂在两侧，用弹性带固定；在探索和成对觅食中测试。
- 注: 作者表示将公开开源设计。小鼠经过逐步适应训练。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.28.777179v1 (bioRxiv (preprint)) doi:10.64898/2026.12.28.777179
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.28.777179v1

#### A brain-wide map of neural activity during complex behaviour — International Brain Laboratory, Leenoy Meshulam, Dora Angelaki, … et al. (2025)
- 类型: 数据集 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠
- 核心想法: 一个任务、十二个实验室、279 个脑区：一张关于决策的标准地图。
- 内容: 12 个实验室用 699 根 Neuropixels 探针，在 139 只执行同一决策任务的小鼠中记录了 621,733 个神经元，覆盖 279 个脑区。视觉刺激表征先在视觉区短暂出现，随后以爬升活动的形式扩散到同样编码选择的中脑和后脑区域；与即将发生的动作相关的活动几乎遍布全脑。
- 方法: 跨实验室统一任务、探针与处理流程，并注册到 Allen CCF。
- 论文: https://doi.org/10.1038/s41586-025-09235-0 (Nature) doi:10.1038/s41586-025-09235-0
- 视频: https://www.youtube.com/watch?v=NskZZ2dKeP8
- 页面: https://www.internationalbrainlab.com/

#### Large-scale neural recordings with single neuron resolution using Neuropixels probes in human cortex — Angelique C. Paulk, Yoav Kfir, Arjun R. Khanna, … Sydney S. Cash (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 在手术室里，同时记录数百个人类单神经元。
- 内容: 一种 Neuropixels 变体及配套技术，可在神经外科手术中从人类受试者皮层同时记录 200 多个分离良好的单神经元。作者刻画了 8 类可分离的单神经元波形，以及它们受发作间期放电和爆发抑制等事件调制的情况。
- 方法: 术中急性 Neuropixels 记录，并处理组织运动。
- 注: 侵入式，术中记录。没有开放许可的图片，卡片以文字呈现。
- 论文: https://doi.org/10.1038/s41593-021-00997-0 (Nature Neuroscience) doi:10.1038/s41593-021-00997-0
- 视频: https://www.youtube.com/watch?v=Ws6cc2GH7Ho

#### Neuropixels 2.0: A miniaturized high-density probe for stable, long-term brain recordings — Nicholas A. Steinmetz, Cagatay Aydin, Anna Lebedeva, … Timothy D. Harris (2021)
- 类型: 设备与产品 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠, 大鼠
- 核心想法: 在自由活动的小鼠中，连续数月追踪同一批神经元。
- 内容: Neuropixels 2.0 拥有 5,000 多个位点，并经小型化，可在小型哺乳动物自由行为时做慢性植入。六个实验室在小鼠和大鼠中都获得了可靠记录，新算法能校正脑组织移动，使同一批神经元可被追踪 2 个月以上。
- 方法: 小型化多探杆探针，加上事后运动校正算法。
- 注: 视频：Nick Steinmetz 在 UCL Neuropixels 课程上关于 Neuropixels 2.0 与 Ultra 的讲座。
- 论文: https://doi.org/10.1126/science.abf4588 (Science) doi:10.1126/science.abf4588
- 视频: https://www.youtube.com/watch?v=Cd2VnbxhNaM

#### Survey of spiking in the mouse visual system reveals functional hierarchy — Joshua H. Siegle, Xiaoxuan Jia, Séverine Durand, … Christof Koch (2021)
- 类型: 数据集 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠
- 核心想法: 一份开放、标准化的放电普查，从功能上呈现视觉层级。
- 内容: 艾伦脑观测站的开放数据集：在观看一系列刺激的小鼠中，记录 6 个皮层和 2 个丘脑视觉区数万个单元的放电。视觉刺激期间的功能连接与解剖层级相吻合，反应潜伏期、感受野大小、相位锁定和反应时间常数都与层级相关。
- 方法: 每只小鼠同时插入 6 根 Neuropixels 探针，标准化刺激，互相关分析。
- 论文: https://doi.org/10.1038/s41586-020-03171-x (Nature) doi:10.1038/s41586-020-03171-x
- 页面: https://observatory.brain-map.org/visualcoding

#### A large-scale standardized physiological survey reveals functional organization of the mouse visual cortex — Saskia E. J. de Vries, Jerome A. Lecoq, Michael A. Buice, … Christof Koch (2020)
- 类型: 数据集 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠
- 核心想法: 小鼠视觉皮层的大多数神经元对经典刺激并没有可靠反应。
- 内容: 艾伦脑观测站 Visual Coding 数据集：在 243 只观看系统刺激集的成年小鼠中，用双光子记录 6 个视觉区、4 个皮层层次、12 个转基因品系的近 60,000 个神经元。最大的功能类别对任何刺激都没有可靠反应，且在高级视觉区中占比更大；推定的背侧区专门处理运动。
- 方法: 标准化双光子流程，并按反应可靠性做功能分类。
- 论文: https://doi.org/10.1038/s41593-019-0550-9 (Nature Neuroscience) doi:10.1038/s41593-019-0550-9
- 页面: https://observatory.brain-map.org/visualcoding

#### Distributed coding of choice, action and engagement across the mouse brain — Nicholas A. Steinmetz, Peter Zatka-Haas, Matteo Carandini, Kenneth D. Harris (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠
- 核心想法: 动作信号遍布全脑，选择只存在于少数几处。
- 内容: 在执行视觉辨别任务的小鼠中，用 Neuropixels 记录 42 个脑区约 30,000 个神经元。动作启动几乎在所有区域引发非特异反应，而刺激与选择编码局限于少数区域；选择信号稀少，且在各区域以相近时间出现；刺激前活动可预测动物的投入程度。
- 方法: 在二选一视觉任务中做多探针 Neuropixels 记录。
- 注: 视频：Steinmetz 为 Neuromatch Academy 介绍这份数据集。
- 论文: https://doi.org/10.1038/s41586-019-1787-x (Nature) doi:10.1038/s41586-019-1787-x
- 视频: https://www.youtube.com/watch?v=WXn4-FpVaOo

#### Fully integrated silicon probes for high-density recording of neural activity — James J. Jun, Nicholas A. Steinmetz, Joshua H. Siegle, … Timothy D. Harris (2017)
- 类型: 设备与产品 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠, 大鼠
- 核心想法: 上千位点的探针，让全脑单神经元记录成为常规。
- 内容: Neuropixels 1.0：一种 CMOS 硅探针，单根 10 毫米长的探杆上有 960 个低阻抗记录位点，可同时记录其中任意 384 个，信号放大与数字化在探针底座上完成。它首次在可用于自由活动动物的探针上，同时兼顾亚毫秒级时间分辨率和大范围覆盖。
- 方法: CMOS 硅探针的设计、制造与在啮齿类体内的验证。
- 注: 由 Janelia、艾伦研究所、UCL 和 imec 共同研制。图片来自 Janelia 的 Neuropixels 页面。
- 论文: https://doi.org/10.1038/nature24636 (Nature) doi:10.1038/nature24636
- 页面: https://www.janelia.org/open-science/neuropixels

## 大脑与模型对齐

用深度网络的内部状态预测大脑活动的编码模型：视觉模型与腹侧通路、语言模型与语言网络，以及为它们打分的数据集和基准。

### 视觉模型与视觉皮层

把任务优化的网络作为灵长类腹侧视觉通路的模型。

#### Image2MUA: Generative Modeling of Trial-Level Macaque MUA with Area Structured Visual Expert Routing — Yifei Jiang, Mingliang Xu, Shaocheng Ma, … Fei He (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 猕猴, 视觉模型
- 核心想法: 不只建模皮层反应的均值，也建模它的变异。
- 内容: Image2MUA 不是预测平均反应，而是生成猕猴视觉皮层对图像的反应：它是一个整流流模型，每张训练图像只用一次反应，就能联合采样 V1、V4 和 IT 的多单元活动。在两只猕猴上，生成样本再现了逐试次的分布和通道间的共同波动，其平均值也优于所测试的确定性编码基线。V1、V4、IT 各自的视觉特征偏好自发出现，去掉脑区标签后依然存在。
- 方法: 条件整流流模型，结合群体自注意力，并为每个通道在多个视觉编码器之间做路由。
- 论文: https://arxiv.org/abs/2612.30364 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.30364

#### Retinotopic scaffolding of high-level vision — Nicholas M. Blauch, Marlene Behrmann, David C. Plaut (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 人类, 视觉模型
- 核心想法: 面孔区的位置，可能取决于面孔平时看起来有多大，而不是天生的面孔模块。
- 内容: 为什么每个人的面孔区和场景区几乎都在同一位置？在这个模型里，高级视觉区起初没有组织，但连到早期的视野地图要付出布线代价，而且面孔通常看起来比场景小。训练之后，面孔区和场景区每次都落在地图的两端；去掉这项布线约束，区域仍会形成，位置却各不相同。
- 方法: 交互式地形网络，从多个随机初始状态训练，加入局部布线代价与视网膜拓扑布线代价。
- 注: 作者称之为存在性证明：说明这种机制可行，并不证明婴儿大脑就是如此。
- 论文: https://doi.org/10.1371/journal.pcbi.1014986 (PLOS Computational Biology) doi:10.1371/journal.pcbi.1014986
- 页面: https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014986

#### Characterizing response profiles in body-, hand-, and tool-selective visual cortex with brain encoding models — Davide Cortinovis, Martin N. Hebart, Stefania Bracci (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 在皮层模型上筛过几百万张图片，才发现同名的脑区并不相同。
- 内容: 视觉皮层有好几个区域分别偏好手、身体或工具，但标签相同的区域做的是同一件事吗？研究者用三个人的 fMRI 数据建立编码模型，预测它们对约 270 万张照片的反应。模型证实了各区偏好的类别，也显示出差别：左侧的手部区更偏向起到手的作用的物体，右侧的则更偏向整个身体。
- 方法: 每人六次密集 fMRI 扫描，用神经网络建立编码模型，在 ImageNet 和 ecoset 上做预测。
- 注: 仅三名参与者。论文其他图中的照片是 AI 生成的替代图（原图有版权），因此这里选用数据图。
- 论文: https://doi.org/10.1371/journal.pcbi.1015045 (PLOS Computational Biology) doi:10.1371/journal.pcbi.1015045
- 页面: https://doi.org/10.1371/journal.pcbi.1015045

#### Human-like object concept representations emerge naturally in multimodal large language models — Changde Du, Kaicheng Fu, Bin Wen, Yi Sun et al. (13 authors) (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型, 多模态模型
- 核心想法: 像问人一样问模型“哪个不一样”，就能得到类似人类的概念空间。
- 内容: 作者从一个大语言模型和一个多模态大语言模型收集了 470 万次三选一“找不同”判断，得到 1,854 个自然物体稳定的 66 维嵌入。这些维度可解释，语义聚类方式与人的心理表征相似，并与 EBA、PPA、RSC、FFA 等类别选择性脑区的活动高度对齐。
- 方法: 收集大模型的三元组判断，学习稀疏嵌入，并与人类行为和 fMRI 脑区比较。
- 注: Digital Neural Transfer 会议上提到的那篇 RSA 论文。来自中国科学院自动化研究所。
- 论文: https://doi.org/10.1038/s42256-025-01049-z (Nature Machine Intelligence) doi:10.1038/s42256-025-01049-z
- 页面: https://doi.org/10.1038/s42256-025-01049-z

#### High-level visual representations in the human brain are aligned with large language models — Adrien Doerig, Tim C. Kietzmann, Emily Allen, Yihan Wu, Thomas Naselaris, Kendrick Kay et al. (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型, 视觉模型
- 核心想法: 视觉皮层从场景中提取的东西，很像语言模型从场景字幕中读出的东西。
- 内容: 大语言模型对场景字幕的嵌入，能刻画人看自然场景时诱发的大脑活动，准确到可以从脑活动重建出字幕。受控比较表明，这种匹配来自 LLM 整合整句字幕信息、而不只是单个词的能力；把图像映射到 LLM 空间训练出的网络，与大脑的对齐甚至超过许多最先进的视觉模型，而所用训练数据少了几个数量级。
- 方法: 在 Natural Scenes Dataset 上用 LLM 字幕嵌入做编码与解码，并训练从图像到 LLM 嵌入的网络。
- 注: 连接视觉对齐与语言对齐的桥梁；早期预印本标题为“Visual representations in the human brain are aligned with large language models”。
- 论文: https://doi.org/10.1038/s42256-025-01072-0 (Nature Machine Intelligence) doi:10.1038/s42256-025-01072-0
- 页面: https://doi.org/10.1038/s42256-025-01072-0

#### A large-scale examination of inductive biases shaping high-level visual representation in brains and machines — Colin Conwell, Jacob S. Prince, Kendrick N. Kay, George A. Alvarez, Talia Konkle (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 对脑分数而言架构几乎无关紧要，最要紧的是模型看过什么。
- 内容: 在 224 个多样视觉模型之间做受控比较（超过 18 亿次回归、5.03 万次 RSA，对照人类 fMRI），发现在其他因素相同时，差异很大的架构（CNN 与 Transformer）和目标（纯视觉对比学习与视觉-语言对齐）对大脑的预测力几乎相同。训练数据“食谱”的影响最大也最稳定；许多表征明显不同的模型得分相近，说明常用的模型-大脑关联方法可能过于宽松。
- 方法: 用编码模型和 RSA，把 224 个模型与 Natural Scenes Dataset 比较，并设置受控模型组。
- 注: 对趋同论断也是一个提醒：不同的表征可以得到几乎相同的脑分数。
- 论文: https://doi.org/10.1038/s41467-024-53147-y (Nature Communications 15, 9383) doi:10.1038/s41467-024-53147-y
- 页面: https://doi.org/10.1038/s41467-024-53147-y

#### A self-supervised domain-general learning framework for human ventral stream representation — Talia Konkle, George A. Alvarez (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 不教类别，也能得到腹侧通路的好模型。
- 内容: 一个完全自监督的模型学会把同一图像的不同视角嵌入到相近位置，并与最近看到的其他视角分开，全程不用类别标签。类别信息自然出现在局部相似结构中，模型的层级特征对人类腹侧通路反应的刻画，与类别监督模型相当。
- 方法: 实例-原型对比学习，并用编码模型和 RSA 与腹侧通路 fMRI 比较。
- 论文: https://doi.org/10.1038/s41467-022-28091-4 (Nature Communications) doi:10.1038/s41467-022-28091-4
- 页面: https://doi.org/10.1038/s41467-022-28091-4

#### Brain-like functional specialization emerges spontaneously in deep neural networks — Katharina Dobs, Julio Martinez, Alexander J. E. Kell, Nancy Kanwisher (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 只要任务需要，网络里就会自己长出一个“面孔区”。
- 内容: 只训练物体识别的网络不擅长人脸识别，反之亦然；而同时为两项任务优化的网络，会自发分化出分别处理人脸和物体的子系统。其他视觉类别也不同程度地出现了这种分化，说明仅靠优化、无需特定任务的内置偏置，就倾向于产生类似大脑的功能特化。
- 方法: 双任务 CNN 训练，并对人脸与物体选择性单元做损毁分析。
- 注: 来自 Kanwisher 实验室（MIT）；从计算角度回答皮层为何有特化脑区。
- 论文: https://doi.org/10.1126/sciadv.abl8913 (Science Advances) doi:10.1126/sciadv.abl8913
- 页面: https://doi.org/10.1126/sciadv.abl8913

#### Performance-optimized hierarchical models predict neural responses in higher visual cortex — Daniel L. K. Yamins, Ha Hong, Charles F. Cadieu, Ethan A. Solomon, Darren Seibert, James J. DiCarlo (2014)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 猕猴, 视觉模型
- 核心想法: 把网络训练得会“看”，它就能预测猴子的视觉神经元。
- 内容: 在一类生物学上合理的层级网络中，模型的物体分类性能与它预测单个 IT 神经元反应的能力高度相关。一个从未用神经数据拟合过的高性能网络，其顶层能很好地预测猕猴 IT 对复杂自然图像的放电反应（单个位点和群体层面都是如此），中间层则能预测 V4。
- 方法: 在层级类 CNN 模型中做高通量搜索，用线性映射把模型各层对应到猕猴 V4 与 IT 的多电极记录。
- 注: 目标驱动建模的奠基论文；来自 DiCarlo 实验室（MIT）。PNAS 的图片未开放许可，因此这里展示一段 CBMM 报告视频。
- 论文: https://doi.org/10.1073/pnas.1403112111 (PNAS 111(23), 8619-8624) doi:10.1073/pnas.1403112111
- 视频: https://www.youtube.com/watch?v=Cb4RPICb_AM
- 页面: https://doi.org/10.1073/pnas.1403112111

#### Deep Supervised, but Not Unsupervised, Models May Explain IT Cortical Representation — Seyed-Mahdi Khaligh-Razavi, Nikolaus Kriegeskorte (2014)
- 类型: 论文 · 状态: 同行评审 · 系统: 人类, 猕猴, 视觉模型
- 核心想法: 监督训练的深度网络，是第一批表征几何像颞下皮层的模型。
- 内容: 用同一组图像，把从 HMAX、SIFT 到深度卷积网络的 37 种模型表示，与人类 IT（fMRI）和猴子 IT（单细胞记录）的表征几何进行比较。性能越好的模型越像 IT；用一百多万张带标签图片监督训练的深度网络对 IT 的解释最好，但并不完全；无监督模型则无法解释 IT 的类别聚类。
- 方法: 用表征相似性分析比较模型与人、猴 IT 的表征差异矩阵。
- 论文: https://doi.org/10.1371/journal.pcbi.1003915 (PLOS Computational Biology) doi:10.1371/journal.pcbi.1003915
- 页面: https://doi.org/10.1371/journal.pcbi.1003915

### 语言模型与语言网络

下一个词预测、大语言模型表示与人类语言皮层。

#### Generative causal testing bridges data-driven models and scientific theories in language neuroscience — Richard J. Antonello, Chandan Singh, Shailee Jain, Aliyah Hsu, … Alexander G. Huth (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 让语言模型为大脑编码模型写出自然语言假说，再生成刺激去做实验检验，把数据驱动模型和科学理论接起来。
- 内容: 生成式因果检验（GCT）把基于大语言模型的大脑编码模型变成可以检验的陈述：先让语言模型用一句自然语言解释每个体素或脑区对什么内容有选择性，再生成专门驱动该处的新故事，最后用后续 fMRI 实验验证。在 3 名被试、每人 20 小时听故事的 fMRI 数据上，这些解释在单个体素和皮层感兴趣区上都成立，包括前额叶新发现的微型脑区；解释的准确度与底层预测模型的预测力和稳定性密切相关。
- 方法: 用开源语言模型的激活为每个体素拟合编码模型，由语言模型总结出解释并生成针对性的故事，在同一批被试身上做后续 fMRI 实验检验。
- 注: 开放获取（CC BY 4.0）。2024 年 10 月先以 arXiv:2410.00812 发布，2026 年 12 月 16 日正式发表于 Nature Neuroscience。只有三名被试。
- 论文: https://doi.org/10.1038/s41593-026-02526-3 (Nature Neuroscience) doi:10.1038/s41593-026-02526-3
- 页面: https://www.nature.com/articles/s41593-026-02526-3
- 代码: https://github.com/microsoft/automated-brain-explanations
- 数据: https://openneuro.org/datasets/ds003020

#### Larger language models better align with neural representations of natural language — Zhuoqiao Hong, Haocheng Wang, Zaid Zada, Harshvardhan Gazula et al. (… Uri Hasson, Samuel Nastase, Ariel Goldstein) (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类, 语言模型
- 核心想法: 在颅内记录中，更大的语言模型依然更贴合大脑。
- 内容: 用多个大语言模型家族各个隐藏层的上下文嵌入，预测癫痫患者听 30 分钟故事时的 ECoG；其中一部分模型在固定数据集上训练，从而把规模与架构、数据量区分开。模型越大，预测神经活动越好；随着规模增大，最佳层相对位置前移（呈对数关系）；不同脑区的最佳层也不同，对应语言加工的层级。
- 方法: 把逐层的大模型嵌入逐电极编码到词级 ECoG 信号上。
- 论文: https://doi.org/10.7554/eLife.101204 (eLife) doi:10.7554/eLife.101204
- 页面: https://elifesciences.org/articles/101204

#### Assessing consciousness during text processing: Neural correlates of the J-space in large language models — Pierre Orhan, Laurent Bonnasse-Gahot, Lina Jeantin, … Stanislas Dehaene (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 语言模型中“说得出来”的那部分，对应着大脑里与意识通达有关的网络。
- 内容: J-space 是语言模型活动中模型自己能够报告的一小部分。被试听或读自然故事时的 fMRI 显示，J-space 的活动能预测一片广泛的联合皮层网络（角回、顶内皮层、前额叶、楔前叶），正是全局神经工作空间理论认为的核心区域。它解释的方差超出了听觉、视觉、语音、词汇、句法和语义等预测变量；在 24 个近期模型中，能力越强的模型，J-space 与大脑的相关越高。
- 方法: 用 J-space 活动建立编码模型预测听读故事时的 fMRI，控制感觉与语言学变量，并比较 24 个语言模型。
- 注: 这是相关性证据，说明功能特征相似，并不说明模型有意识。承接 gurnee-2026-global-workspace，可与评论文章 dehaene-2026-claude-global-workspace 对读。arXiv 网页版没有图片文件，因此未配图。
- 论文: https://arxiv.org/abs/2612.38943 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.38943

#### Reading the signs: Encoding models generalize from English to ASL in novice signers — Megan E. Hillis, Rachel Sortino, Yeongji Lee, Rachel G. Pizzie, David J. M. Kraemer (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 学一门新语言才三周，它的意义就已落在旧语言所在的地方。
- 内容: 32 位英语使用者在为期三周的美国手语入门课前后各接受一次扫描。用语言模型嵌入预测他们听英语时脑反应的模型，也能预测他们看手语句子时的反应，区域包括双侧角回和缘上回。一个人越能准确翻译某个句子，模型对该句的预测就越好。
- 方法: 以 GPT-2 特征建立逐体素编码模型，用听英语的数据训练，用看手语的数据测试。
- 注: 对象是初学手语的听人，不能推及母语手语者。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.18.773087v1 (bioRxiv preprint) doi:10.64898/2026.12.18.773087
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.18.773087v1

#### Increasing alignment of large language models with language processing in the human brain — Changjiang Gao, Zhengwu Ma, Jiajun Chen, Ping Li, Shujian Huang, Jixing Li (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 让大模型更接近阅读中的大脑的，是规模，而不是指令微调。
- 内容: 比较不同规模的基础模型与指令微调模型，与自然阅读时记录的眼动和 fMRI 数据的匹配程度。单纯把模型做大，比指令微调更能让模型接近人脑。
- 方法: 在自然阅读数据上，比较基础模型与指令微调模型的编码拟合与行为拟合。
- 论文: https://doi.org/10.1038/s43588-025-00863-0 (Nature Computational Science 5, 1080-1090) doi:10.1038/s43588-025-00863-0
- 页面: https://doi.org/10.1038/s43588-025-00863-0

#### Evidence of a predictive coding hierarchy in the human brain listening to speech — Charlotte Caucheteux, Alexandre Gramfort, Jean-Rémi King (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 大脑预测得比“下一个词”模型更远、更抽象。
- 内容: 对 304 名听短篇故事的被试的 fMRI 分析证实，语言模型的激活能线性映射到大脑对语音的反应上。加入跨多个时间尺度的预测会改善这种映射，而且这些预测呈层级组织：额顶叶皮层预测的是比颞叶皮层更高层、更远程、更依赖上下文的表征。
- 方法: 在语言模型激活中加入对不同距离未来词的预测，再映射到听故事时的 fMRI 上。
- 论文: https://doi.org/10.1038/s41562-022-01516-2 (Nature Human Behaviour) doi:10.1038/s41562-022-01516-2
- 页面: https://doi.org/10.1038/s41562-022-01516-2

#### Scaling laws for language encoding models in fMRI — Richard Antonello, Aditya R. Vaidya, Alexander G. Huth (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型, 语音与音频模型
- 核心想法: 模型更大、扫描更久：大脑预测也遵循规模律。
- 内容: 大脑预测性能随语言模型规模（OPT 与 LLaMA，1.25 亿到 300 亿参数）呈对数增长，3 名被试在留出数据上的编码表现约提高 15%；随 fMRI 训练数据量增加也呈对数增长。声学模型（HuBERT、WavLM、Whisper）有类似收益；噪声上限分析显示，楔前叶和高级听觉皮层等区域的表现已接近理论最大值。
- 方法: 用大语言模型和语音模型特征，在每位被试多小时听故事的 fMRI 上建立体素级编码模型。
- 注: 来自 Huth 实验室（得州大学奥斯汀分校）。这是特定实验范式下的规模结果；可与 AlKhamissi 等 2025 的平台期对照。
- 论文: https://arxiv.org/abs/2305.11863 (NeurIPS 2023)
- 页面: https://arxiv.org/abs/2305.11863

#### Brains and algorithms partially converge in natural language processing — Charlotte Caucheteux, Jean-Rémi King (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 语言模型与大脑在半路相遇，连接它们的路是词语预测。
- 内容: 把多种深度语言模型与 102 名被试对 400 个独立句子的大脑反应进行比较，每人用 fMRI 和 MEG 各记录两小时。模型与大脑的相似性主要取决于模型根据上下文预测词语的能力，并揭示了知觉、词汇和组合表征在各个皮层区域中的出现与维持。
- 方法: 把模型激活线性映射到 fMRI 和 MEG，并区分架构、训练和性能各自的作用。
- 注: 来自 Jean-Rémi King 团队（Meta FAIR / 巴黎高师）。关键词是“部分地”。
- 论文: https://doi.org/10.1038/s42003-022-03036-1 (Communications Biology 5, 134) doi:10.1038/s42003-022-03036-1
- 页面: https://doi.org/10.1038/s42003-022-03036-1

#### Shared computational principles for language processing in humans and deep language models — Ariel Goldstein, Zaid Zada, Eliav Buchnik, Mariano Schain et al. (… Uri Hasson) (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类, 语言模型
- 核心想法: 大脑像 GPT 一样猜下一个词，并记下自己的“意外”。
- 内容: 9 名癫痫患者在记录 ECoG 的同时收听一段 30 分钟的播客。在处理同一段叙事时，大脑与自回归语言模型共享三条原则：都会在词出现前持续预测下一个词；都会把预测与实际到来的词比较以计算“意外”；都用依赖上下文的嵌入来表示词。
- 方法: 在词开始前后，把 GPT-2 嵌入、可预测性与意外度逐电极编码到 ECoG 上。
- 注: 来自 Hasson 与 Goldstein 实验室（普林斯顿、希伯来大学）。数据为侵入式临床记录。
- 论文: https://doi.org/10.1038/s41593-022-01026-4 (Nature Neuroscience 25, 369-380) doi:10.1038/s41593-022-01026-4
- 页面: https://doi.org/10.1038/s41593-022-01026-4

#### The neural architecture of language: Integrative modeling converges on predictive processing — Martin Schrimpf, Idan Asher Blank, Greta Tuckute, Carina Kauf, Eghbal A. Hosseini, Nancy Kanwisher, Joshua B. Tenenbaum, Evelina Fedorenko (2021)
- 类型: 论文 · 状态: 同行评审 · 系统: 人类, 语言模型
- 核心想法: 模型越会预测下一个词，就越像语言网络。
- 内容: 对语言模型与人类语言加工进行系统的整合式比较。最强的 transformer 模型能预测句子诱发神经反应中近 100% 的可解释方差，并能跨数据集和模态（fMRI 与 ECoG）泛化；模型的神经拟合度（“脑分数”）和行为拟合度都与下一个词预测的准确率高度相关，而与其他语言任务无关。
- 方法: 以 Brain-Score 的方式，在 fMRI、ECoG 与阅读时间数据集上评测语言模型。
- 注: 来自 MIT 的 Fedorenko 与 Kanwisher 实验室。后续工作（Feghhi 等 2024；Hadidi 等 2026）表明，该数据集上的部分高分来自打乱的训练/测试划分和简单混杂因素。视频为作者在 CBMM 上讨论本文。
- 论文: https://doi.org/10.1073/pnas.2105646118 (PNAS 118(45)) doi:10.1073/pnas.2105646118
- 视频: https://www.youtube.com/watch?v=LpOaXDwP1fQ
- 页面: https://doi.org/10.1073/pnas.2105646118

#### Interpreting and improving natural-language processing (in machines) with natural language-processing (in the brain) — Mariya Toneva, Leila Wehbe (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 把大脑当探针，去理解甚至改进语言模型。
- 内容: 利用人在阅读自然文本时的脑记录，来解释 ELMo、USE、BERT 和 Transformer-XL 在不同层深、上下文长度和注意力类型下的嵌入。在 transformer 中，层深与上下文长度、层深与注意力类型之间存在交互；据此去掉 BERT 浅层的可学习注意力后，模型在一系列句法任务上的表现提升了。
- 方法: 从模型各层到阅读时脑记录的编码模型，以及 BERT 注意力消融。
- 注: NeurIPS 2019。Mariya Toneva 现于马普软件系统研究所带领团队；视频是她本人对这条研究线的介绍。
- 论文: https://arxiv.org/abs/1905.11833 (NeurIPS 2019)
- 视频: https://www.youtube.com/watch?v=lDjZkmR5cVw
- 页面: https://arxiv.org/abs/1905.11833

### 语音、声音与音乐模型

把自监督语音和音频模型与听觉皮层相比较。

#### Divergent paths in audiovisual speech integration in humans and audiovisual speech recognition models — Z. Wang, G. Li, S. Wang, C. Dong (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 人类, 语音与音频模型
- 核心想法: 又听又读唇的模型，上当的方式和我们不一样。
- 内容: 在 McGurk 错觉中，看到嘴型说的是一个音节，会改变你听到的音节。作者把 342,426 次人类试次与三个同时会读唇的语音识别模型作比较。模型较少产生融合错觉，或者犯的是另一类错误；没有一个模型能重现人类回答随说话人而变的规律。
- 方法: 在贝叶斯框架下，用 100 位说话人的音节，比较人类与 AV-HuBERT、Whisper-Flamingo 和 USR 2.0。
- 注: 只比较行为，没有脑数据。许可不允许改编图片，故未配图。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.27.777016v1 (bioRxiv (preprint))
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.27.777016v1

#### deepSTRF: an open-source framework for modeling auditory neural responses across datasets and species — U. Rancon, K. Gjorgjieski, F. H. Sinz, … T. Masquelier (2026)
- 类型: 工具与方法 · 状态: 预印本 · 系统: 其他动物, 鸣禽, 小鼠, 人类
- 核心想法: 一个工具箱，研究雪貂、雀鸟、小鼠和人怎样听。
- 内容: 这个开源 PyTorch 库为听觉研究提供了共同的平台：来自六个物种的 13 个公开数据集，外加一个人类 EEG 数据集，全部通过同一接口使用。库中的模型从经典感受野到 Transformer 都有，并附预训练权重。作者还跨数据集联合训练模型，朝听觉基础模型迈出一步。
- 方法: 为编码和解码提供统一的数据集、模型和指标类，并附跨数据集基准。
- 注: 这是一篇工具论文。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.28.776977v1 (bioRxiv (preprint)) doi:10.64898/2026.12.28.776977
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.28.776977v1

#### A unified acoustic-to-speech-to-language embedding space captures the neural basis of natural language processing in everyday conversations — Ariel Goldstein, Haocheng Wang, Leonard Niekerken, Mariano Schain et al. (… Uri Hasson) (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类, 语音与音频模型, 语言模型
- 核心想法: 一个语音转文字模型，就覆盖了真实对话中大脑从声音到意义的整条通路。
- 内容: 在开放式日常对话中，记录了长达 100 小时的说话与听话时的 ECoG，并用 Whisper 的声学、语音和词级嵌入来预测。模型能在数小时未用于训练的新对话上，预测语言层级各个层次的神经活动；感觉和运动区与其语音嵌入对齐，高级语言区与其语言嵌入对齐；它还捕捉到发音前“语言到语音”、发音后“语音到语言”的编码顺序。
- 方法: 在自然对话中，把 Whisper 编码器与解码器嵌入线性编码到颅内记录上。
- 注: 来自 Hasson 与 Goldstein 实验室；侵入式临床记录。
- 论文: https://doi.org/10.1038/s41562-025-02105-9 (Nature Human Behaviour) doi:10.1038/s41562-025-02105-9
- 页面: https://doi.org/10.1038/s41562-025-02105-9

#### Dissecting neural computations in the human auditory pathway using deep neural networks for speech — Yuanning Li, Gopala K. Anumanchipalli, Abdelrahman Mohamed, Peili Chen et al. (… Edward F. Chang) (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类, 语音与音频模型
- 核心想法: 语音模型与听觉通路爬的是同一架梯子，训练用的语言也很重要。
- 内容: 把深度网络中的语音表征，与从听神经到语言皮层的神经活动相比较。各层表征与整个上行听觉通路的活动相关；无监督语音模型至少与监督或微调模型一样好；更深的层对应更高级的听觉皮层，其计算与音素、音节结构对齐；用英语或汉语训练的模型，分别能预测相应母语者的皮层反应。
- 方法: 把监督与无监督语音深度网络的各层，编码到上行听觉通路（包括英语与汉语使用者的颅内记录）的活动上。
- 注: 来自 Chang 实验室（UCSF）。数据来自神经外科患者的侵入式记录。
- 论文: https://doi.org/10.1038/s41593-023-01468-4 (Nature Neuroscience) doi:10.1038/s41593-023-01468-4
- 页面: https://doi.org/10.1038/s41593-023-01468-4

#### Many but not all deep neural network audio models capture brain responses and exhibit correspondence between model stages and brain regions — Greta Tuckute, Jenelle Feather, Dana Boebinger, Josh H. McDermott (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语音与音频模型
- 核心想法: 在噪声中“听”，让模型更像大脑。
- 内容: 用听觉皮层 fMRI 评估一批公开的音频网络，以及在四种任务上自训的模型。大多数模型优于标准的频谱-时间滤波器组模型，并呈现阶段与脑区的对应（中间阶段对应初级皮层，深层阶段对应非初级皮层）；但一些最先进的模型预测明显更差。在噪声中识别语音训练出的模型优于在安静环境中训练的模型，多任务训练的整体预测最好。
- 方法: 在两个听觉 fMRI 数据集上，对大量音频网络做体素级与成分级编码。
- 论文: https://doi.org/10.1371/journal.pbio.3002366 (PLOS Biology) doi:10.1371/journal.pbio.3002366
- 页面: https://doi.org/10.1371/journal.pbio.3002366

#### Toward a realistic model of speech processing in the brain with self-supervised learning — Juliette Millet, Charlotte Caucheteux, Pierre Orhan, Yves Boubenec, Alexandre Gramfort, Ewan Dunbar, Christophe Pallier, Jean-Rémi King (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语音与音频模型
- 核心想法: 大约一个婴儿能听到的无标注语音量，就足以训练出像脑的语音模型。
- 内容: 把自监督语音模型 Wav2Vec 2.0 与 412 名英语、法语和汉语使用者收听约一小时有声书时的 fMRI 比较。模型只需 600 小时无标注语音就能学到类似大脑的表征；它的功能层级与皮层语音层级对齐；不同训练方式分别产生通用声音、语音特异和语言特异的表征，类似前额叶与颞叶皮层，并在另外 386 名参与者的行为数据上得到印证。
- 方法: 在三种语言上把 Wav2Vec 2.0 各层编码到 fMRI，控制训练方式，并做音素辨别行为测试。
- 注: 来自 Meta AI / 巴黎高师（Jean-Rémi King）。
- 论文: https://arxiv.org/abs/2206.01685 (NeurIPS 2022)
- 页面: https://arxiv.org/abs/2206.01685

#### A Task-Optimized Neural Network Replicates Human Auditory Behavior, Predicts Brain Responses, and Reveals a Cortical Processing Hierarchy — Alexander J. E. Kell, Daniel L. K. Yamins, Erica N. Shook, Sam V. Norman-Haignere, Josh H. McDermott (2018)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语音与音频模型
- 核心想法: 在视觉上奏效的“目标驱动”方法，在听觉上同样奏效。
- 内容: 把层级网络优化用于语音和音乐识别；最好的网络在共享的早期处理之后分出语音和音乐两条通路，两项任务都达到人类水平，还会犯和人类相似的错误。它对整个听觉皮层 fMRI 体素反应的预测明显优于频谱-时间滤波器模型，初级皮层和非初级皮层分别由中间层和深层预测得最好。
- 方法: 为语音与音乐识别搜索网络架构，并逐层做体素级 fMRI 编码。
- 注: 来自 McDermott 实验室（MIT）。Neuron 的图片未开放许可；视频是 Josh McDermott 在 CBMM 关于听觉神经网络模型的报告。
- 论文: https://doi.org/10.1016/j.neuron.2018.03.044 (Neuron 98(3), 630-644) doi:10.1016/j.neuron.2018.03.044
- 视频: https://www.youtube.com/watch?v=zrLulOXryVA
- 页面: https://doi.org/10.1016/j.neuron.2018.03.044

### 用大脑调校的模型

用脑数据训练或引导模型，以及反过来驱动神经元的模型。

#### Beyond representational alignment with brain-guided language models for robust reasoning — Mingqing Xiao, Kai Du, Zhouchen Lin (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 从相关到引导：把脑信号当作大模型推理的方向盘。
- 内容: 聚焦演绎推理：大语言模型的内部表示在整体上能解释推理相关脑区 fMRI 中相当一部分可解释方差，但在具体推理类型内解释得较少。作者随后沿着由模型与脑数据联合结构诱导出的方向操纵模型表示，既在推理时干预，也在训练时微调；在 10 个大模型（15 亿到 720 亿参数）上，任务诱发的脑信号提升了推理能力，可在推理类型间迁移，绝对准确率最多提升 13%。
- 方法: 测量大模型对任务 fMRI 的神经可预测性；从配对的脑与模型表示中得到干预方向；推理时操纵与训练时微调。
- 注: 来自北京大学（林宙辰团队）。图片取自 arXiv 版本（CC BY-NC-SA）。
- 论文: https://doi.org/10.1038/s42256-026-01278-w (Nature Machine Intelligence) doi:10.1038/s42256-026-01278-w
- 页面: https://doi.org/10.1038/s42256-026-01278-w

#### Transferring EEG-Aligned Visual Geometry to Unseen Concepts — Jung-Sun Lee, Ha-Na Jo, Seung-Han Kim (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 让视觉模型学会人脑中的相似结构，它就能用到没学过的事物上。
- 内容: 研究者训练小型适配器，重塑冻结视觉编码器的特征，使概念之间的相似关系更接近人类 EEG。在训练中从未出现的概念和图像上，表征相似度由 0.159 升至 0.271（CLIP）、由 0.116 升至 0.250（SigLIP）、由 0.094 升至 0.144（DINOv3）。使用时只需图像，不需要 EEG。
- 方法: 在 CLIP、SigLIP 和 DINOv3 特征上加残差瓶颈适配器，以 THINGS-EEG2 中的概念两两相似度为监督。
- 注: 神经对齐提高的同时，会牺牲一部分编码器原有的视觉几何结构。
- 论文: https://arxiv.org/abs/2612.33841 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.33841

#### Improving Semantic Understanding in Speech Language Models via Brain-tuning — Omer Moussa, Dietrich Klakow, Mariya Toneva (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语音与音频模型
- 核心想法: 用脑数据微调模型，它对意义的理解就更好。
- 内容: 直接用人们听自然故事时的 fMRI 记录来微调语音语言模型（“脑调校”）。在 3 个预训练模型家族上，脑调校提高了模型与新脑记录在语义语言区的对齐，降低了对低层语音特征的依赖，并在一系列下游任务上带来稳定提升，表征空间也更偏向语义。
- 方法: 微调语音模型以预测 fMRI 反应，并做下游语义任务评估。
- 注: 来自 Toneva 团队（马普软件系统研究所），ICLR 2025。
- 论文: https://arxiv.org/abs/2410.09230 (ICLR 2025)
- 视频: https://www.youtube.com/watch?v=YiXqvCLZS5Y
- 页面: https://arxiv.org/abs/2410.09230

#### Aligning machine and human visual representations across abstraction levels — Lukas Muttenthaler, Klaus Greff, Frieda Born, Bernhard Spitzer et al. (9 authors, incl. Simon Kornblith) (2025)
- 类型: 论文 · 状态: 同行评审 · 系统: 人类, 视觉模型
- 核心想法: 教会模型人是怎样归类事物的，它就既更像人，也更稳健。
- 内容: 人的概念知识按从细到粗的层级组织，而视觉模型并不能捕捉所有这些层级。作者先训练一个模仿人类相似性判断的教师模型，再通过微调把它与人对齐的结构迁移到预训练视觉基础模型中；得到的模型在多种相似性任务上更接近人类的行为和不确定性，同时泛化更好、分布外更稳健。
- 方法: 用人类三选一判断拟合教师模型，再把其相似性结构蒸馏进视觉基础模型。
- 注: 对齐的是人类行为，而非神经记录。
- 论文: https://doi.org/10.1038/s41586-025-09631-6 (Nature) doi:10.1038/s41586-025-09631-6
- 页面: https://doi.org/10.1038/s41586-025-09631-6

#### Driving and suppressing the human language network using large language models — Greta Tuckute, Aalok Sathe, Shashank Srikant, Maya Taliaferro, Mingye Wang, Martin Schrimpf, Kendrick Kay, Evelina Fedorenko (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 语言模型能挑出句子，把大脑的语言网络调高或调低。
- 内容: 以 GPT 为基础、用 1,000 个多样句子的 fMRI 反应训练的编码模型，能预测每个句子对语言网络的驱动强度。随后用它挑选预测会驱动或抑制反应的新句子，这些句子在新的被试身上确实强烈地驱动或抑制了语言区；意外度和合语法程度是决定反应强度的关键因素。
- 方法: 基于 GPT 的语言网络编码模型；用 fMRI 前瞻性检验模型挑选的“驱动”与“抑制”句子。
- 注: 来自 Fedorenko 实验室（MIT）。这是前瞻性检验，比拟合已有数据更有说服力；它控制的是脑区整体反应强度，而不是细粒度内容。图片取自 CC BY-NC-ND 许可的预印本版本。
- 论文: https://doi.org/10.1038/s41562-023-01783-7 (Nature Human Behaviour 8, 544-561) doi:10.1038/s41562-023-01783-7
- 页面: https://doi.org/10.1038/s41562-023-01783-7

#### Brain Diffusion for Visual Exploration: Cortical Discovery using Large Scale Generative Models — Andrew F. Luo, Margaret M. Henderson, Leila Wehbe, Michael J. Tarr (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 问扩散模型：这一小块视觉皮层想看什么？
- 内容: BrainDiVE 把大规模扩散模型与脑引导合成结合，用成对的自然图像和 fMRI 学习，生成预测会激活人类视觉皮层某一选定区域的图像。它能为已知的类别选择性区域生成语义上恰当的偏好图像，区分对同一类别选择的不同区域，还揭示了经行为数据验证的新功能分区。
- 方法: 用在 Natural Scenes Dataset 上训练的 fMRI 编码器，对扩散模型做梯度引导。
- 注: NeurIPS 2023 口头报告。图像是“预测会”激活某区域；本文用行为数据验证，而非新的扫描。
- 论文: https://arxiv.org/abs/2306.03089 (NeurIPS 2023)
- 页面: https://www.cs.cmu.edu/~afluo/BrainDiVE/

#### Evolving Images for Visual Neurons Using a Deep Generative Network Reveals Coding Principles and Neuronal Preferences — Carlos R. Ponce, Will Xiao, Peter F. Schade, Till S. Hartmann, Gabriel Kreiman, Margaret S. Livingstone (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 猕猴, 视觉模型
- 核心想法: 让神经元自己画出它最喜欢的图。
- 内容: 用遗传算法在生成网络的潜空间中搜索，寻找让猴子颞下皮层神经元放电最强的图像，不预设任何特征或类别。它“进化”出形状、颜色和纹理复杂组合的合成图像，有时像动物或熟悉的人，有时则对应不到任何明确的类别。
- 方法: 闭环 XDREAM：生成网络加遗传算法，由实时记录驱动。
- 注: 来自 Livingstone 实验室（哈佛）。视频来自 CBMM。
- 论文: https://doi.org/10.1016/j.cell.2019.04.005 (Cell 177(4), 999-1009) doi:10.1016/j.cell.2019.04.005
- 视频: https://www.youtube.com/watch?v=w1YNa1LfbW4
- 页面: https://doi.org/10.1016/j.cell.2019.04.005

#### Neural population control via deep image synthesis — Pouya Bashivan, Kohitij Kar, James J. DiCarlo (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 猕猴, 视觉模型
- 核心想法: 模型足够好，它生成的图片就能操纵真实的神经元。
- 内容: 作者用腹侧通路的人工神经网络模型合成图像，能够可预测地把猕猴 V4 目标位点的放电推到自然情况下达不到的水平，并独立设定整群 V4 位点的活动状态，即使它们的感受野相互重叠。图像通过眼睛输入，所以“控制”本身是非侵入的；但记录使用了植入电极阵列。
- 方法: 模型引导的图像合成（单点“拉伸”与群体状态控制），在植入的 V4 电极阵列上检验。
- 注: 来自 DiCarlo 实验室（MIT）。视频为 CBMM 对三位作者的访谈讨论。
- 论文: https://doi.org/10.1126/science.aav9436 (Science 364(6439)) doi:10.1126/science.aav9436
- 视频: https://www.youtube.com/watch?v=lUazMZ9jSV8
- 页面: https://doi.org/10.1126/science.aav9436

### 数据集与基准

这个领域依赖的共享记录数据与排行榜。

#### Modeling short visual events through the BOLD moments video fMRI dataset and metadata — Benjamin Lahner, Kshitij Dwivedi, Polina Iamshchinina, Monika Graumann et al. (2024)
- 类型: 数据集 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 三秒钟的瞬间：检验大脑与视频模型如何理解事件的基准。
- 内容: BOLD Moments 数据集：10 名被试观看 1,000 多段 3 秒自然视觉事件短视频时的全脑 fMRI，附有丰富的元数据。作者展示了大脑如何表示事件的词级和句级描述，发现视频可记忆性的神经相关延伸到顶叶皮层，并报告了皮层区域与可处理视频的深度网络之间的层级对应。
- 方法: 重复呈现短片的事件相关 fMRI；用视频深度网络和字幕嵌入建立编码模型。
- 论文: https://doi.org/10.1038/s41467-024-50310-3 (Nature Communications) doi:10.1038/s41467-024-50310-3
- 页面: https://doi.org/10.1038/s41467-024-50310-3

#### The Algonauts Project 2023 Challenge: How the Human Brain Makes Sense of Natural Scenes — Alessandro T. Gifford, Benjamin Lahner, Sari Saba-Sadiya, Martina G. Vilas et al. (2023)
- 类型: 项目与计划 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 把“哪个模型最像大脑”变成一场公开竞赛。
- 内容: 2023 年 Algonauts 挑战赛邀请所有人基于 Natural Scenes Dataset 构建视觉脑的计算模型；该数据集包含对约 73,000 张不同自然彩色场景的高质量 fMRI 反应。公开排行榜在每次提交后自动更新，让结果可直接比较。2025 年一届转向多模态电影（收录在“脑基础模型”栏目）。
- 方法: 基于 NSD 的开放编码模型挑战赛，使用留出测试图像和自动排行榜。
- 注: Natural Scenes Dataset 本身（Allen 等 2022）收录在“脑解码”栏目。
- 论文: https://arxiv.org/abs/2301.03198 (arXiv preprint)
- 页面: https://algonautsproject.com/

#### THINGS-data, a multimodal collection of large-scale datasets for investigating object representations in human brain and behavior — Martin N. Hebart, Oliver Contier, Lina Teichmann, Adam H. Rockter et al. (2023)
- 类型: 数据集 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 同一套物体词汇，在大脑、行为以及如今的模型中被测量。
- 内容: THINGS-data 包含高密度采样的 fMRI 和 MEG，以及针对多达 1,854 个物体概念、数千张照片的 470 万次相似性判断。丰富标注的物体覆盖面，让许多假设可以大规模检验，也让不同数据集能联合起来，从更广的视角研究物体加工。
- 方法: 在 THINGS 图像上采集 fMRI、MEG 与在线三选一相似性判断。
- 注: 来自 Hebart 实验室（马普认知与脑科学研究所 / 吉森大学）与 NIMH。本页的 Mahner 等 2026、van Bree 与 Hebart 2026、Du 等 2025 都用到它。
- 论文: https://doi.org/10.7554/eLife.82580 (eLife) doi:10.7554/eLife.82580
- 页面: https://things-initiative.org/
- 数据: https://things-initiative.org/

#### The “Narratives” fMRI dataset for evaluating models of naturalistic language comprehension — Samuel A. Nastase, Yun-Fei Liu, Hanna Hillman, Asieh Zadbood et al. (… Uri Hasson) (2021)
- 类型: 数据集 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 许多大模型与大脑研究共用的“故事库”。
- 内容: Narratives 汇集了人们收听自然口述故事时的 fMRI：345 名被试、891 次功能扫描、27 个故事，独特刺激共约 4.6 小时（约 4.3 万词）。数据经过标准化和预处理，并附有音频以及带时间戳的音素级、词级转写，作为语言和叙事理解模型的基准。
- 方法: 汇总并以 BIDS 格式整理的自然听故事 fMRI，附对齐的转写文本。
- 注: 来自 Hasson 实验室（普林斯顿）。
- 论文: https://doi.org/10.1038/s41597-021-01033-3 (Scientific Data) doi:10.1038/s41597-021-01033-3
- 页面: https://doi.org/10.1038/s41597-021-01033-3

#### Brain-Score: Which Artificial Neural Network for Object Recognition is most Brain-Like? — Martin Schrimpf, Jonas Kubilius, Ha Hong, Najib J. Majaj et al. (… Daniel L. K. Yamins, James J. DiCarlo) (2018)
- 类型: 工具与方法 · 状态: 预印本 · 系统: 猕猴, 人类, 视觉模型
- 核心想法: 一个按“像不像大脑”给 AI 模型排名的排行榜。
- 内容: Brain-Score 是一组神经与行为基准的综合评分，衡量任意网络在核心物体识别上与灵长类腹侧通路的相似程度。首轮评测中 DenseNet-169、CORnet-S 和 ResNet-101 最像大脑；ImageNet 准确率提升会带来 Brain-Score 提升，但 top-1 超过约 70% 后相关性减弱；一些更小的网络比许多顶尖 ImageNet 模型更像大脑。如今平台（brain-score.org）同时提供视觉和语言排行榜。
- 方法: 由 V4、IT 神经可预测性和行为一致性组成的综合基准；开放提交平台。
- 注: 2018 年的论文是 bioRxiv 预印本；平台由 DiCarlo（MIT）与 Schrimpf（EPFL）维护。分数依赖于基准的构成与可靠性。视频为 Martin Schrimpf 在 MIT Quest 的报告。
- 论文: https://doi.org/10.1101/407007 (bioRxiv) doi:10.1101/407007
- 视频: https://www.youtube.com/watch?v=-Hau9_8r2Ew
- 页面: https://www.brain-score.org/
- 演示: https://www.brain-score.org/

### 方法与注意事项

对齐分数能说明什么、不能说明什么。

#### Spurious alignment between large language models and brains can emerge from non-robust methods and overlooked confounds — Nima Hadidi, Ebrahim Feghhi, Bryan H. Song, Idan A. Blank, Jonathan C. Kao (2026)
- 类型: 论文 · 状态: 同行评审 · 系统: 人类, 语言模型
- 核心想法: 大模型的“像脑”，有一部分其实是时间位置和说话速度。
- 内容: 在三个广泛使用的神经数据集上，对大量模型和方法做大规模稳健性检验。打乱的训练/测试划分导致了一些有影响力却是虚假的结论；激活的提取方式会偏向某些模型类别；而位置信号和词速等混杂因素的表现可与训练好的大模型相当，并完全解释了未训练大模型的神经可预测性。
- 方法: 用连续划分、替代的特征提取方式和简单混杂基线重新分析。
- 注: 相信任何“脑分数”结论之前必读。是 Feghhi 等 2024 的同行评审后续版本。
- 论文: https://doi.org/10.1038/s41467-026-72253-7 (Nature Communications 17, 5769) doi:10.1038/s41467-026-72253-7
- 页面: https://doi.org/10.1038/s41467-026-72253-7

#### A decade of comparing brains to DNNs: Progress and perspectives — Lea-Maria Schmitt, Dota Tianai Dong, Emin Çelik, Floris P. de Lange, Mariya Toneva (2026)
- 类型: 综述与观点 · 状态: 同行评审 · 系统: 人类, 视觉模型, 语言模型
- 核心想法: 这个领域自己的十年成绩单。
- 内容: 一篇回顾十年来大脑与深度网络比较的专题综述：从卷积网络与视觉，到语言模型。文章说明这些比较如何验证了已有假说，又在信息加工、连接方式和计算目标方面提出新假说；讨论了映射的可解释性与有效性方面仍存的争议，并主张整合视觉与语言的发现，配合更好的模型与实验。
- 方法: 发表于 Trends in Cognitive Sciences 的综述。
- 注: 入门整个领域最好的一篇综述。开放获取（CC BY 4.0）；配图为文中图 1。
- 论文: https://doi.org/10.1016/j.tics.2026.06.011 (Trends in Cognitive Sciences) doi:10.1016/j.tics.2026.06.011
- 页面: https://doi.org/10.1016/j.tics.2026.06.011

#### When Good Brain Predictors Make Bad Brain Controllers: A Regression Theory of Prediction-Control Dissociation — Binxu Wang, Jacob S. Prince, Margaret S. Livingstone, … Cengiz Pehlevan (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 猕猴, 视觉模型
- 核心想法: 预测神经元与操控神经元是两种考验，通过前者不代表能通过后者。
- 内容: 预测视觉神经元同样准确的深度网络，在用来合成图像、驱动这些神经元时，表现可能相差很大。本文用线性教师—学生模型解释原因：优化刺激这一过程本身就会造成分布偏移，而对预测最优的正则化并不是对控制最优的。当特征方向反传到图像中低方差、高空间频率的方向时，控制最为脆弱。
- 方法: 用岭回归的确定性等价做理论分析，推广到固定特征映射，并与近期在体控制实验对照。
- 注: 这是理论论文，图 1 中的神经记录来自作者此前的闭环实验。对所有“生成图像驱动大脑”的工作都是一个提醒。
- 论文: https://arxiv.org/abs/2612.36122 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.36122

#### Discrimination-guided experiments reveal hidden differences among competing models of human visual cortex — Johannes Roth, Josefine Zerbe, Heiko H. Schütt, … Tal Golan (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 如果所有模型看起来都像大脑，就给大脑看它们意见不一的图片。
- 内容: 差别很大的神经网络，往往能同样好地预测视觉皮层。作者从数百万张照片中搜索出让各个模型意见不一的图像集，再让人在超高场 fMRI 扫描仪中观看。原本在普通图像上不相上下的模型，这时差异明显；模型与大脑的整体对齐程度也大幅下降。
- 方法: 考虑噪声来搜索“有争议”的图像集，并用模拟和超高场 fMRI 检验。
- 注: 这对“趋同”的说法是一个提醒：一致性可能来自图像的选择。
- 论文: https://arxiv.org/abs/2612.48753 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.48753

#### From Language to Cognition: How LLMs Outgrow the Human Language Network — Badr AlKhamissi, Greta Tuckute, Yingtian Tang, Taha Binhuraib, Antoine Bosselut, Martin Schrimpf (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 大模型在训练早期就追上了语言网络，然后继续长到它之外。
- 内容: 在 8 种模型规模、跨越 3000 亿 token 的 34 个训练检查点上做基准测试。与大脑的对齐更紧密地跟随形式语言能力（语法规则知识），而非功能语言能力（世界知识与推理）；一旦模型超过人类语言水平，下一个词预测、行为对齐与大脑对齐之间的关联就会减弱；控制特征数量后，模型规模并不能可靠地预测对齐程度。语言对齐基准仍未饱和。
- 方法: 在不同检查点与规模上运行 Brain-Score 语言基准，并与形式、功能语言能力测试对照。
- 注: EMNLP 2025。来自 Schrimpf 实验室（EPFL）。对“越大越像脑”简单叙事的一个平衡。
- 论文: https://arxiv.org/abs/2503.01830 (EMNLP 2025)
- 页面: https://language-to-cognition.epfl.ch

#### What Are Large Language Models Mapping to in the Brain? A Case Against Over-Reliance on Brain Scores — Ebrahim Feghhi, Nima Hadidi, Bryan Song, Idan A. Blank, Jonathan C. Kao (2024)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 庆祝脑分数之前，先看看它到底预测了什么。
- 内容: 重新分析一项有影响力的大模型与大脑研究所用的三个数据集。在打乱的训练/测试划分下，一个只编码时间自相关的平凡特征就胜过了大模型，并解释了它们所解释神经方差的大部分；未训练模型的高分可由句子长度和位置解释；训练好的模型在主要 fMRI 阅读数据集上的得分，大体可由句长、位置和静态词向量解释，上下文表征只多贡献了一小部分。
- 方法: 在三个神经数据集上使用连续划分、简单特征基线和方差分解。
- 论文: https://arxiv.org/abs/2406.01538 (arXiv preprint)
- 页面: https://arxiv.org/abs/2406.01538

#### Model metamers reveal divergent invariances between biological and artificial neural networks — Jenelle Feather, Guillaume Leclerc, Aleksander Mądry, Josh H. McDermott (2023)
- 类型: 论文 · 状态: 同行评审 · 系统: 人类, 视觉模型, 语音与音频模型
- 核心想法: 模型认为一模一样的两个刺激，在我们看来可能只是噪声。
- 内容: 生成“模型同色异谱刺激”（model metamers）：在模型某一阶段的激活与某张自然图像或某段声音相同的刺激。对于最先进的监督和无监督视觉、听觉模型，取自深层阶段的 metamer 常常让人类完全认不出来；有针对性的改动能缓解但无法消除差距，而且 metamer 的可识别度与常规脑基准分数、对抗脆弱性都不相关。
- 方法: 在模型每个阶段做基于梯度的匹配刺激合成，并进行人类识别实验。
- 注: 来自 McDermott 实验室（MIT）。表明高的脑基准分数可以与非常“不像人”的不变性并存。
- 论文: https://doi.org/10.1038/s41593-023-01442-0 (Nature Neuroscience) doi:10.1038/s41593-023-01442-0
- 页面: https://doi.org/10.1038/s41593-023-01442-0

## 表征趋同

不同的网络、不同的大脑、不同的物种，会不会收敛到同一种对现实的表征？柏拉图表征假说、普遍维度、特权坐标轴，以及它在人脑和脑模型上的最早检验。

### 柏拉图表征假说

模型随规模增长而趋同：这一假说及其后续研究。

#### Back into Plato's Cave: Examining Cross-modal Representational Convergence at Scale — A. Sophia Koepke, Daniil Zverev, Shiry Ginosar, Alexei A. Efros (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型, 语言模型
- 核心想法: 图像与文本模型共享的是粗粒度语义结构，而不是同一个精细的现实。
- 内容: 重新检验跨模态趋同的证据，发现它远比宣称的弱。原研究在 1,024 个图文对上使用的互为 k 近邻指标只能捕捉粗粒度结构：数据规模扩大时，k 必须同比增大，否则对齐度会崩塌。对齐度随语言模型能力上升的趋势在新近模型上已经饱和；一旦把一一对应的图文配对换成非一一对应的数据，对齐度也随之下降。
- 方法: 把柏拉图假说的对齐测试从约一千对图文扩展到数百万对，并改变 k、配对结构、字幕丰富度和语言模型能力。
- 注: 目前对柏拉图假说最有力的模型侧批评之一，应与 Huh 等 2024、Gröger 等 2026 对照阅读。
- 论文: https://arxiv.org/abs/2604.18572 (arXiv preprint)
- 页面: https://akoepke.github.io/cave_umwelten/

#### The Umwelt Representation Hypothesis: rethinking Universality — Victoria Manglano Bosch, Rowan P. Sommers, Adrien Doerig, Tim C. Kietzmann (2026)
- 类型: 综述与观点 · 状态: 同行评审 · 系统: 人类, 视觉模型, 其他动物
- 核心想法: 系统在各自世界重叠的地方对齐，而不是因为存在唯一的世界模型等待被找到。
- 内容: 认为“所有足够强的系统都会收敛到同一个现实表征”的说法为时过早。作者提出 Umwelt（环境界）表征假说：大脑与网络之间的对齐，来自它们发育时所受生态约束的重叠，而不是收敛到单一的全局最优；并综述了物种之间、个体之间和网络之间的差异是系统性、适应性的证据。
- 方法: 发表于 Trends in Cognitive Sciences 的观点与综述。
- 注: 对柏拉图式普遍性最主要的理论反提案。开放获取（CC BY 4.0）；配图为文中图 1。来自 Osnabrück 的 Kietzmann 实验室。
- 论文: https://doi.org/10.1016/j.tics.2026.07.004 (Trends in Cognitive Sciences) doi:10.1016/j.tics.2026.07.004
- 页面: https://doi.org/10.1016/j.tics.2026.07.004

#### Proving and Improving the Platonic Representation Hypothesis with JEPAs — Randall Balestriero, Yann LeCun (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型, 语言模型
- 核心想法: 趋同来自对的训练配对，而不只是规模。
- 内容: 把柏拉图假说在一类模型上变成了定理：分别在任意多个模态上训练的联合嵌入预测架构（JEPA），只要正样本对是同一场景的两次观测（“好视角”），学到的表示就只差一个旋转。作者把下一个词预测看作“坏视角”的 JEPA，并据此解释为什么语言模型只能靠规模才与视觉对齐；实验中，“好视角”达到相同对齐度所需的训练样本少 42 倍，一个 1.09 亿参数的文本 JEPA 与 DINOv2、CLIP 图像编码器的对齐度超过了他们评估的所有语言模型（最大 720 亿参数）。
- 方法: 对 JEPA 给出证明，并在从 14.5 万条字幕到 9.4 亿张网络图片文本的数据上做实验，拟合对齐的规模律。
- 注: Meta / NYU 作者的新预印本，尚未同行评审；定理只适用于 JEPA，并不涵盖所有网络，也尚未涉及大脑。
- 论文: https://arxiv.org/abs/2610.39302 (arXiv preprint)
- 页面: https://arxiv.org/abs/2610.39302

#### Testing the Platonic Representation Hypothesis with Life-Event Models — Louis Boucherie, Sune Lehmann (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型, 人类
- 核心想法: 人生模型与语言模型在“邻里关系”上一致，在“整张地图”上则未必。
- 内容: 本文在一种与图像和文本相距甚远的模态上检验柏拉图表征假说：把用丹麦全国登记数据和美国医院记录中的人生事件训练的模型，与读取同一批事件描述的语言模型相比较。人生模型每增大一级，两者对“哪些事件彼此相邻”的一致性都随之上升；整体几何的一致性高于随机水平，但超过几百万参数后不再增长。
- 方法: 在不同模型规模上测量局部与全局对齐，并针对偶然一致和层选择做校准。
- 注: 采用了 groger-2026-aristotelian-view 所主张的校准方法。
- 论文: https://arxiv.org/abs/2612.30490 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.30490

#### A Shared Causal Interface for Variable Binding Across Language Model Architectures — Xinlong Xu, Yoshua Y. Li (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 不同模型共享的不只是事实，还有更新“谁拥有什么”的那个把手。
- 内容: 故事在变，语言模型必须记住谁拿着什么。这项研究在一个模型里修改这种“绑定”，再用闭式解得到的旋转加缩放把修改搬到另一个模型。在五个 7B–12B 模型家族之间，搬过去的修改让答案翻转的比例为 53%–75%，与在接收模型内部直接修改相当；对没有自注意力的模型（Mamba、RWKV-7）也成立。
- 方法: 对同一实体处于不同角色时的差异做 Procrustes 对齐，并用反事实互换检验。
- 注: 任务是较短的合成绑定题；在长篇自然文本中是否成立尚不清楚。
- 论文: https://arxiv.org/abs/2612.32943 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.32943
- 代码: https://github.com/XrazyMee/shared-causal-binding-interface

#### The Platonic Universe: Do Foundation Models See the Same Sky? — UniverseTBD: Trinidad Borrell, Steven Dillmann, Kshitij Duraphe, Furkan Eris et al. (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型, 多模态模型
- 核心想法: 用星空作为“模型是否趋向现实”的标准答案。
- 内容: 把天文学当作检验柏拉图假说的外部物理参照。作者冻结 11 个基础模型家族（约 1000 万到 100 亿参数），在交叉匹配的 JWST、HSC、Legacy Survey 图像和 DESI 光谱上评估：对红移、恒星质量、比恒星形成率的物理预测能力随容量增长，而追踪这种能力的是局部对齐（互为 k 近邻），不是全局对齐（CKA），即使在几乎不共享低层统计的光谱与图像之间也是如此。
- 方法: 用线性探针预测星系物理量，并在家族内、跨模态、跨架构计算互为 k 近邻与 CKA。
- 注: 结果支持“亚里士多德式”（局部）修正，而非严格的柏拉图版本。与 EEG“柏拉图大脑”论文有共同作者（Borrell、Marraffini），后者把它引为另一模态上的先行工作。
- 论文: https://arxiv.org/abs/2509.19453 (arXiv preprint (NeurIPS 2025 workshop; ICML 2026 workshop listing))
- 页面: https://arxiv.org/abs/2509.19453

#### Position: The Platonic Representation Hypothesis — Minyoung Huh, Brian Cheung, Tongzhou Wang, Phillip Isola (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型, 语言模型
- 核心想法: 用不同数据训练的不同模型，也许正在漂向同一幅现实图景。
- 内容: 一篇立场论文，主张 AI 模型的表示正在趋同。作者先综述了不同架构、目标和领域之间的趋同证据，再展示：视觉模型和语言模型越大，它们衡量数据点之间距离的方式就越相似。他们假设这种趋同指向一个共享的现实统计模型，即“柏拉图表征”，并讨论了推动趋同的选择压力、局限与反例。
- 方法: 文献综述，加上在成对图文数据上计算视觉模型与语言模型表示的互为近邻对齐度，并与模型性能作比较。
- 注: 本栏目的锚点。其度量方法和规模趋势随后受到严格检验：见 Gröger 等 2026（零模型校准）、Koepke 等 2026（只有粗粒度结构）与 Bosch 等 2026（Umwelt 假说）。值得持续关注 Phillip Isola（MIT CSAIL）的团队。
- 论文: https://proceedings.mlr.press/v235/huh24a.html (ICML 2024 (PMLR 235))
- 视频: https://www.youtube.com/watch?v=0W-cRw-EBAc
- 页面: https://phillipi.github.io/prh/
- 代码: https://github.com/minyoungg/platonic-rep

### 大脑与脑模型中的趋同

不同人之间、不同脑基础模型之间共享的几何结构。

#### The Platonic Brain: Representational Convergence in EEG Foundation Models — Nicolas Waehner, Enzo Tagliazucchi, Jacobo Sitt, Demian Wassermann, Giovanni Franco Gabriel Marraffini, Trinidad Borrell (2026) ★ 精选
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 脑模型, 语言模型, 视觉模型
- 核心想法: 越会“读脑”的脑模型，彼此越相似，也隐约向语言靠拢。
- 内容: 第一次在“用脑信号训练的模型”上检验柏拉图表征假说。作者取 5 个家族共 14 个 EEG 基础模型（FEMBA、LUNA、NeuroLM、ST-EEGFormer、REVE），让它们编码 6 名被试观看同一段 180 分钟《生活大爆炸》时的 EEG（CineBrain 数据集），再彼此比较，并与视觉模型（DINOv2、V-JEPA 2、VideoMAE）和作用于场景字幕的语言模型（BLOOMZ、OpenLLaMA）比较。能更好解码一组通用 EEG 指标的模型，与其他 EEG 家族的对齐也更强，局部（互为 k 近邻，p = 0.003）和全局（CKA，p = 0.007）都是如此，而参数量并不能给模型排出顺序；跨模态时，更好的 EEG 模型在全局几何上与语言模型更对齐，与视觉模型则不稳定，局部对齐没有一致趋势。
- 方法: 冻结 14 个 EEG 模型、4 个视觉模型家族和 2 个语言模型家族的表示，在对齐的 10 秒窗口上计算互为 k 近邻（k = 5）和线性 CKA，并用保留各自时间平滑性的循环平移零模型校准；“能力”用嵌入对 NICE 类 EEG 指标（频段功率、谱熵、Hjorth 参数等）的交叉验证解码 R2 来衡量，并在家族内部比较。
- 注: 这是一篇四页的研讨会论文（Foundation Models for the Brain and Body），尚未经期刊同行评审。应理解为“随能力趋同”而非“随规模趋同”：参数量并不能预测对齐程度，作者也明确说 EEG 模型是否随规模趋同仍是开放问题。样本很小（14 个模型、6 名被试、1 个数据集），EEG 与视频、EEG 与语言的近邻重合只是略高于时间平移零模型，因此部分跨模态对齐可能来自共同的时间平滑性。与语言的关联只出现在全局指标（CKA）上；“语言是解读 EEG 表示的共同参照系”只是作者提出的可能性，并未直接检验。本文直接建立在本栏目的 Huh 等 2024 与 Gröger 等 2026 的“亚里士多德式”零模型校准之上。
- 论文: https://arxiv.org/abs/2611.05097 (arXiv preprint (workshop paper, Foundation Models for the Brain and Body)) doi:10.48550/arXiv.2611.05097
- 页面: https://arxiv.org/html/2611.05097

#### Brain–Language Model Alignment: Insights into the Platonic Hypothesis and Intermediate-Layer Advantage — Angela Lopez-Cardona, Sebastian Idesis, Mireia Masias Bruns, Sergi Abadal, Ioannis Arapakis (2026)
- 类型: 综述与观点 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 在许多 fMRI 研究里，模型最像大脑的地方在中间层。
- 内容: 综述 2023 至 2025 年间发表的 25 项大脑与语言模型对齐的 fMRI 研究，并用两个假说来检验它们：柏拉图表征假说，以及“中间层优势”（中等深度的层往往包含更丰富、更可泛化的特征）。作者认为两者都得到了相互印证的支持。
- 方法: 对 25 项 fMRI 研究的结构化综述。
- 注: 研讨会综述（NeurIPS 2025 UniReps，PMLR 322）。NRI 调研指出被综述研究之间方法差异很大；应结合 Hadidi 等 2026 关于混杂因素的工作阅读。
- 论文: https://proceedings.mlr.press/v322/lopez-cardona26a.html (UniReps workshop proceedings (PMLR 322))
- 页面: https://proceedings.mlr.press/v322/lopez-cardona26a.html

#### Alignment between Brains and AI: Evidence for Convergent Evolution across Modalities, Scales and Training Trajectories — Guobin Shen, Dongcheng Zhao, Yiting Dong, Qian Zhang, Yi Zeng (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型, 视觉模型
- 核心想法: 任务做得越好，模型似乎就越被拉向大脑，而且“像脑”出现在“变强”之前。
- 内容: 把人脑活动与 600 多个语言和视觉模型（133 万到 720 亿参数）的内部表示进行比较，共 6000 万次对齐测量。性能越好的模型，即使没有任何神经约束，与大脑的对齐也越强；语言模型（r = 0.89）比视觉模型（r = 0.53）更明显。在训练轨迹上，对齐往往先于性能提升出现。
- 方法: 在模型家族、规模和训练检查点上，对模型各层与 fMRI 做大规模编码与相似性分析。
- 注: 神经数据来自被动看图任务；语言模型比较的是与视觉相关的语义。可与 AlKhamissi 等 2025 报告的平台期、Hadidi 等 2026 指出的混杂因素对照。早期预印本标题为“Convergent Evolution across Modalities, Scales and Training Trajectories: Evidence for Human Brain-AI Alignment”。
- 论文: https://proceedings.mlr.press/v306/shen26ae.html (ICML 2026 (PMLR 306))
- 页面: https://icml.cc/virtual/2026/poster/63351

#### Platonic Representations in the Human Brain: Unsupervised Recovery of Universal Geometry — Pablo Marcos-Manchón, Rishi Jha, Lluís Fuentemilla (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 两个人的视觉大脑，只靠一次旋转就能对齐，不需要共同样本。
- 内容: 检验“强柏拉图”思想（无需配对数据就能在嵌入空间之间翻译）能否在不同人脑之间成立。作者用自监督编码器，仅凭 fMRI 和同一图像的重复呈现，为 Natural Scenes Dataset 中每位被试各自学习一个嵌入空间；这些独立学到的空间可以用无监督的正交旋转相互对齐，既不需要跨被试的配对样本，也不经过任何中间模型表示。把两两之间的旋转同步到一个共享潜空间后，跨被试检索进一步提升。
- 方法: 在 NSD 上为每位被试训练自监督 fMRI 编码器，被试之间做无监督正交对齐并同步到共享空间，用跨被试检索评估。
- 注: 这是关于同一物种、同一数据集内“脑与脑”几何结构的证据，并不说明模型正在变得像大脑。与 vec2vec（“Harnessing the Universal Geometry of Embeddings”，收录在“表征迁移”栏目）有共同作者（Rishi Jha）。
- 论文: https://arxiv.org/abs/2605.20496 (arXiv preprint)
- 页面: https://arxiv.org/abs/2605.20496

#### Universal scale-free representations in human visual cortex — Raj Magesh Gauthaman, Brice Ménard, Michael F. Bonner (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 人与人共享的不只是几条主要视觉维度，而是一整条幂律谱。
- 内容: 分析多名被试观看自然场景时的 fMRI，作者发现视觉皮层的表征遵循一致的无标度组织：方差随潜在维度按幂律衰减，跨越四个数量级，在多个视觉区域和个体中都成立。经超对齐后，这些维度在人与人之间大体共享，形成一个通用的高维谱，尽管人们的脑解剖和视觉经验各不相同。
- 方法: 对自然场景 fMRI 做交叉验证的谱分析，并跨被试超对齐。
- 注: 来自 Bonner 实验室（约翰斯·霍普金斯大学）。说明不同人脑之间的趋同，可与 Marcos-Manchón 等 2026 互参。
- 论文: https://doi.org/10.1371/journal.pcbi.1013714 (PLOS Computational Biology) doi:10.1371/journal.pcbi.1013714
- 页面: https://doi.org/10.1371/journal.pcbi.1013714

### 普遍维度与坐标轴

许多网络与皮层共同拥有的维度和坐标轴。

#### Characterizing Universal Object Representations Across Vision Models — Florian P. Mahner, Johannes Roth, Ka Chun Lam, Michael F. Bonner, Francisco Pereira, Martin N. Hebart (2026)
- 类型: 论文 · 状态: 同行评审 · 系统: 视觉模型, 猕猴, 人类
- 核心想法: 每个视觉模型都会重新发现的维度，正是有意义的那些，大脑也在乎它们。
- 内容: 把 162 个视觉模型的物体相似性结构分解为少量非负维度，并统计每个维度在不同模型中重复出现的频率。与模型特有的维度相比，普遍维度更易解释、更偏概念；架构、目标函数、训练数据、规模和性能都无法解释哪些维度会变得普遍，但拥有更多普遍维度的模型，能更好地预测猕猴 IT 皮层活动和人类相似性判断。
- 方法: 对 THINGS 图像上倒数第二层相似性做对称非负矩阵分解，跨模型匹配维度，再与猕猴 IT 和人类相似性判断对照。
- 注: 来自 Bonner 与 Hebart 实验室。与人的比较是行为数据，不是神经数据。
- 论文: https://arxiv.org/abs/2605.13675 (NeurIPS 2026)
- 页面: https://neurips.cc/virtual/2026/poster/156019

#### Privileged representational axes in biological and artificial neural networks — Meenakshi Khosla, Sudhanshu Srivastava, Alex H. Williams, Josh H. McDermott, Nancy Kanwisher (2026)
- 类型: 论文 · 状态: 同行评审 · 系统: 人类, 猕猴, 视觉模型, 语音与音频模型
- 核心想法: 大脑与网络共享的不只是表征的形状，还有坐标轴的朝向。
- 内容: 大多数群体编码的度量都忽略了神经元原生的调谐坐标轴。作者开发了检验大脑与深度卷积网络之间坐标轴对齐的方法，发现无论视觉还是听觉，大脑和网络都稳定地偏好某些坐标轴；用自然输入训练的网络，其坐标轴与感知皮层的坐标轴对齐，因此对坐标轴敏感的度量更能区分相互竞争的模型。偏好特定坐标轴的编码方式还能帮助完成任务、降低下游连线成本并提升泛化。
- 方法: 对人类 fMRI、猕猴 IT 记录和听觉皮层，与视觉、听觉 CNN 做坐标轴敏感与旋转不变的比较，并设置打乱和未训练对照。
- 注: Digital Neural Transfer 项目认为这最可能是 Amber 记得的那篇；文中讨论部分联系到柏拉图假说，但并没有发现与大语言模型共享的坐标轴。Nature Human Behaviour 非开放获取，故此处无图。来自 Kanwisher（MIT）与 Khosla（UCSD）团队；另见 Marvi 等 2025。
- 论文: https://doi.org/10.1038/s41562-026-02515-3 (Nature Human Behaviour) doi:10.1038/s41562-026-02515-3
- 页面: https://www.nature.com/articles/s41562-026-02515-3

#### Universal dimensions of visual representation — Zirui Chen, Michael F. Bonner (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 让网络“像大脑”的，是它与所有其他网络共享的那一小块核心。
- 内容: 在架构、任务和训练数据各不相同的视觉网络之间，衡量数十万个表征维度各自的“普遍性”，发现这些差异很大的网络用一组共享的潜在维度来表示自然图像。与人类 fMRI 相比，最与大脑对齐的维度恰恰是这些普遍维度；每个网络只保留不到 10 个最普遍的维度，与大脑的表征相似度几乎不受影响。
- 方法: 用跨网络可预测性为每个维度计算普遍性分数，再与其对人类视觉皮层 fMRI 的可预测性比较。
- 注: 出自 Amber 的清单。来自 Bonner 实验室（约翰斯·霍普金斯大学）。证据只涉及人类视觉皮层和视觉网络。
- 论文: https://doi.org/10.1126/sciadv.adw7697 (Science Advances 11, eadw7697) doi:10.1126/sciadv.adw7697
- 页面: https://pmc.ncbi.nlm.nih.gov/articles/PMC12219468/

#### Sparse components distinguish visual pathways & their alignment to neural networks — Ammar I. Marvi, Nancy G. Kanwisher, Meenakshi Khosla (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 按各自的天然坐标轴来比较，三条视觉通路就区分开了。
- 内容: 对 fMRI 反应做稀疏分解，在腹侧通路中找到对人脸、场景、身体、文字和食物选择性的成分，在外侧通路中找到对社会互动、隐含运动和手部动作的成分，背侧通路的成分则较难解释。作者提出“稀疏成分对齐”（SCA），一种对坐标轴敏感的脑与模型对齐度量，并发现标准视觉网络与腹侧通路的对齐强于背侧和外侧通路。
- 方法: 对高级视觉皮层 fMRI 做稀疏成分分解，并比较 SCA 与群体几何度量对深度网络的评估。
- 注: 与 Khosla 等 2026 的“特权坐标轴”工作互为补充。
- 论文: https://arxiv.org/abs/2510.08858 (arXiv preprint)
- 页面: https://arxiv.org/abs/2510.08858

#### High-performing neural network models of visual cortex benefit from high latent dimensionality — Eric Elmoznino, Michael F. Bonner (2024)
- 类型: 论文 · 状态: 同行评审 · 系统: 人类, 猕猴, 视觉模型
- 核心想法: 像脑的视觉模型保留了很多维度，而不是一味压缩。
- 内容: 与“好模型会把图像压缩到低维子空间”的观点相反，图像表示维度越高的网络，在预测猴子电生理和人类 fMRI 对新刺激的皮层反应时泛化得越好。高维度也与更好地学习新类别相关。
- 方法: 比较大量深度网络表示的有效维度与其在猴子、人类视觉数据上的编码表现。
- 注: 来自 Bonner 实验室，是“普遍维度”工作在几何层面的前奏。
- 论文: https://doi.org/10.1371/journal.pcbi.1011792 (PLOS Computational Biology) doi:10.1371/journal.pcbi.1011792
- 页面: https://doi.org/10.1371/journal.pcbi.1011792

#### Universality of representation in biological and artificial neural networks — Eghbal Hosseini, Colton Casto, Noga Zaslavsky, Colin Conwell, Mark Richardson, Evelina Fedorenko (2024)
- 类型: 论文 · 状态: 预印本 · 系统: 人类, 语言模型, 视觉模型
- 核心想法: 模型彼此一致的地方，也正是它们与大脑一致的地方。
- 内容: 认为模型与大脑之所以对齐，是因为高性能网络与大脑收敛到了相同的表征。作者构造了能系统性提高或降低模型间一致性的刺激集，并在语言和视觉两方面证明：高一致性和低一致性的刺激会可预测地提高或降低模型与大脑的对齐。
- 方法: 按模型间表征一致性挑选句子和图像，检验它们对模型与大脑对齐的影响。
- 注: 来自 Fedorenko 实验室（MIT）。目前为 bioRxiv 预印本（PMC 收录作者版本），可留意后续期刊版本。
- 论文: https://doi.org/10.1101/2024.12.26.629294 (bioRxiv) doi:10.1101/2024.12.26.629294
- 页面: https://pmc.ncbi.nlm.nih.gov/articles/PMC11703180/

### 跨物种

人类、猴子与小鼠之间共有和各自特有的结构。

#### Evolutionarily conserved neural dynamics across mice, monkeys, and humans — Olivier Codol, Margaux Asclipe, Anton R. Sobinov, Zihao Chen et al. (… Juan A. Gallego, Guillaume Lajoie, Matthew G. Perich) (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 小鼠, 猕猴, 人类
- 核心想法: 小鼠、猴子与人的运动皮层共享同一套动力学，只是轨迹形状不同。
- 内容: 在伸手和操作物体时记录小鼠、猴子和人类运动皮层的皮层内活动，发现与运动相关的神经动力学在物种之间高度保守，而行为输出上的差异体现在神经轨迹的几何形状里。跨物种的动力学一致性，甚至高于同一个人不同脑区之间、或同一只猴子运动准备与执行之间的一致性。
- 方法: 跨物种、脑区和任务阶段比较拟合的动力学系统与轨迹几何，并操纵 RNN 模型。
- 注: bioRxiv 预印本，未注明可复用许可，故无图。人类数据来自植入皮层内 BCI 的参与者。把 Safaie 等 2023（收录在“表征迁移”栏目）推广到跨物种。对“强趋同”的一个反衬：动力学共享，几何不同。
- 论文: https://doi.org/10.64898/2026.03.06.709637 (bioRxiv) doi:10.64898/2026.03.06.709637
- 视频: https://www.youtube.com/watch?v=mwXClvInHDk
- 页面: https://doi.org/10.64898/2026.03.06.709637

#### Shared and Distinct High-Dimensional Object Spaces in Human and Macaque Inferotemporal Cortex — Sander van Bree, Martin N. Hebart (2026)
- 类型: 论文 · 状态: 预印本 · 系统: 人类, 猕猴, 视觉模型
- 核心想法: 人与猴的 IT 皮层共享丰富的物体空间，但各有物种口音。
- 内容: 对同一组 8,640 张自然物体图像，把猕猴多单元记录与人类 fMRI 做多变量跨物种对齐。共享空间丰富且高维，远不止生命性和形状，还涵盖许多视觉与概念维度，甚至包含一个与文字相关内容的共享信号；对比两个物种，则显示在生物与人造类别、同类内容、视觉与概念结构上的系统性差异。
- 方法: 对 THINGS 图像，在猕猴多单元与人类 fMRI 反应之间做多集 CCA，并与深度网络比较。
- 注: 来自 Hebart 实验室。预印本；猕猴数据为侵入式，人类数据为非侵入式。
- 论文: https://doi.org/10.64898/2026.05.20.724014 (bioRxiv) doi:10.64898/2026.05.20.724014
- 页面: https://www.biorxiv.org/content/10.64898/2026.05.20.724014v1.full

### 度量与批评

相似性如何度量，以及何时会误导。

#### Revisiting the Platonic Representation Hypothesis: An Aristotelian View — Fabian Gröger, Shuo Wen, Maria Brbić (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型, 语言模型
- 核心想法: 把规模的影响校准掉，趋同就只剩下“谁挨着谁”的共识。
- 内容: 指出常用的表征相似性度量受网络规模混杂：模型更深或更宽，本身就会抬高相似度。作者提出基于置换的零模型校准，把任何度量变成带统计保证的校准分数；校准后，全局谱度量所显示的趋同大多消失，而局部近邻关系（不是局部距离）在跨模态之间仍保持一致。由此提出“亚里士多德表征假说”：网络趋同的是共享的局部近邻关系。
- 方法: 对 CKA、互为 k 近邻等度量做置换零模型校准，并在多个模型家族上重新检验。
- 注: EEG“柏拉图大脑”论文正是改用循环平移零模型来沿用这一校准。来自 EPFL 的 Brbić 实验室。
- 论文: https://proceedings.mlr.press/v306/groger26a.html (ICML 2026 (PMLR 306))
- 页面: https://github.com/mlbio-epfl/Aristotelian
- 代码: https://github.com/mlbio-epfl/Aristotelian

#### Comparing Neural Network Representations with Bayesian Prior Predictive Distributions — Sezan Oral, Heiko H. Schütt (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 如果从先验中抽取的线性读出在两种表征上表现相似，这两种表征就是相似的。
- 内容: BayesCompare 从贝叶斯线性读出的角度比较两个网络的表征：比较从各自表征做线性读出时的先验预测分布，用概率分布之间的度量或散度来衡量。作者在 6 种 ImageNet-1k 架构上把它与 RSA、CKA 等方法系统对比：BayesCompare 的部分度量在同一架构五个实例之间找回对应层的能力超过所有现有方法，只用 50 张输入图像结果也很稳定，而 RSA 的一致性最低；在与功能相似性（线性探针预测的相似度）的吻合上它与现有方法相当，Jaccard 距离和无偏 CKA 则明显更好。
- 方法: 用分布度量和散度比较线性读出的先验预测分布；在 6 种 ImageNet-1k 架构上检验层检索、随深度的渐变、不同图像集之间的一致性以及与功能相似性的吻合。
- 注: 预印本（CC BY 4.0），2026 年 12 月 15 日发布。可作为 RSA 和 CKA 之外的新选择；论文也报告了它不占优的地方（与功能相似性的吻合）。
- 论文: https://arxiv.org/abs/2612.24517 (arXiv preprint)

#### Model-brain comparison using inter-animal transforms — Imran Thobani, Javier Sagastuy-Breña, Aran Nayebi, Jacob S. Prince, Rosa Cao, Daniel L. K. Yamins (2025)
- 类型: 论文 · 状态: 同行评审 · 系统: 小鼠, 人类, 视觉模型
- 核心想法: 把模型映射到大脑时，只允许与把一只动物映射到另一只同样宽松的变换。
- 内容: 主张好的模型与大脑比较，应使用“动物间变换类”：在同一脑区里把一个个体的神经反应映射到另一个个体所需的最严格函数集合。作者在模拟网络、小鼠和人类数据上实证地找出这一变换类，它既能准确预测，又能区分不同脑区；用它来比较时，拓扑深度网络作为视觉系统模型更受支持。
- 方法: 实证估计被试之间的变换类；在模型与大脑之间做双向映射。
- 注: 据 OpenAlex 发表于 CCN 2025。来自 Yamins 实验室（斯坦福）。暂无可用的开放图片。
- 论文: https://arxiv.org/abs/2510.02523 (Cognitive Computational Neuroscience (CCN) 2025)
- 视频: https://www.youtube.com/watch?v=vT-3kV89Rhk
- 页面: https://arxiv.org/abs/2510.02523

#### Getting aligned on representational alignment — Ilia Sucholutsky, Lukas Muttenthaler, Adrian Weller, Andi Peng et al. (33 authors, … Mariya Toneva, Thomas L. Griffiths) (2023)
- 类型: 综述与观点 · 状态: 同行评审 · 系统: 人类, 视觉模型, 语言模型
- 核心想法: 三个领域，用三套术语研究同一个问题。
- 内容: 一篇跨学科观点文章，追问：如何衡量生物系统和人工系统所形成表征之间的相似性？相似的表征是否带来相似的行为？如何修改一个系统的表征使之匹配另一个系统？文章综述了认知科学、神经科学和机器学习的相关工作，并提出统一的框架和共同语言。
- 方法: 观点与框架论文。
- 注: 据 OpenAlex 已发表于 TMLR。暂无可用的开放图片。
- 论文: https://arxiv.org/abs/2310.13018 (Transactions on Machine Learning Research)
- 视频: https://www.youtube.com/watch?v=lJASP7Ir2po
- 页面: https://arxiv.org/abs/2310.13018

#### Generalized Shape Metrics on Neural Representations — Alex H. Williams, Erin Kunz, Simon Kornblith, Scott W. Linderman (2021)
- 类型: 论文 · 状态: 同行评审 · 系统: 小鼠, 视觉模型
- 核心想法: 把“这些网络有多像”变成真正的距离。
- 内容: 为表征差异定义了一族度量空间，修改基于 CCA 和 CKA 的度量使其满足三角不等式，并提出一种尊重卷积归纳偏置的新度量。在 Allen 研究所 Brain Observatory 和 NAS-Bench-101 上的演示表明，这些度量能让网络表示被嵌入并用常规机器学习工具分析。
- 方法: 形状距离的度量空间理论，并在小鼠视觉记录和神经架构基准上实验。
- 注: 发表于 NeurIPS 2021。Alex Williams 也是“特权坐标轴”论文的作者之一。
- 论文: https://arxiv.org/abs/2110.14739 (NeurIPS 2021)
- 页面: https://arxiv.org/abs/2110.14739

#### Similarity of Neural Network Representations Revisited — Simon Kornblith, Mohammad Norouzi, Honglak Lee, Geoffrey Hinton (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 大多数趋同研究使用的那把尺子。
- 内容: 证明 CCA 以及任何对可逆线性变换不变的统计量，在表示维度超过数据点数量时都无法衡量有意义的相似性。提出中心化核对齐（CKA），它比较的是表征相似性矩阵，能可靠地找出不同初始化训练出的网络之间相互对应的层。
- 方法: 理论分析与实验，比较 CCA 各变体与线性、核 CKA。
- 注: CKA 是 Huh、Gröger、Waehner 等工作中的“全局”度量；它的不变性决定了什么算“相似”。视频为第一作者的报告。
- 论文: https://proceedings.mlr.press/v97/kornblith19a.html (ICML 2019 (PMLR 97))
- 视频: https://www.youtube.com/watch?v=TBjdvjdS2KM
- 页面: https://proceedings.mlr.press/v97/kornblith19a.html

#### Representational similarity analysis – connecting the branches of systems neuroscience — Nikolaus Kriegeskorte, Marieke Mur, Peter Bandettini (2008)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 比较系统时，看它们如何看待事物之间的关系，而不是逐个单元对照。
- 内容: 提出表征相似性分析（RSA）：不去逐个匹配模型单元和脑信号通道，而是为每个系统计算表征差异矩阵（RDM），再比较这些矩阵。RDM 可以把脑活动、行为和计算模型联系起来，也能跨越测量方式、被试和物种；论文用早期视觉皮层和梭状回面孔区的 fMRI 做了演示。
- 方法: 从 fMRI 模式计算 RDM，与模型 RDM 比较，并用随机化与自助法检验。
- 注: 比较大脑、物种与模型的奠基性方法。视频为第一作者的报告。
- 论文: https://doi.org/10.3389/neuro.06.004.2008 (Frontiers in Systems Neuroscience) doi:10.3389/neuro.06.004.2008
- 视频: https://www.youtube.com/watch?v=_-D4S0x5AFc
- 页面: https://doi.org/10.3389/neuro.06.004.2008

## 脑基础模型

在脑记录上预训练的大模型：EEG 与 fMRI 基础模型、神经元群体放电模型、通用多模态脑模型，以及用于计算机内实验的数字孪生。

### EEG 与 MEG 基础模型

面向头皮脑电与脑磁记录的自监督模型。

#### MIND-EEG: Scaling EEG Foundation Models with 800k Hours of Heterogeneous Data — Zhige Chen, Zehao Liu, Chengxuan Qin, Rui Yang, Kay Chen Tan, Jibin Wu (2026)
- 类型: 模型 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: EEG 基础模型是可以放大的：更多的预训练数据和更多的参数都能提升下游泛化。
- 内容: MIND-EEG 是一个考虑电极空间分布的 EEG 基础模型，在来自 353 个数据集、约 80 万小时的异质 EEG 数据上预训练；作者称这是目前报道的最大的通用 EEG 多领域预训练语料。在 20 个下游数据集上与 20 个模型比较，它在跨被试和被试内评估中都排名第一。预训练数据从 5.6 万小时增加到 80 万小时，跨被试平衡准确率提高 3.5%；参数量从 1800 万增加到 1.08 亿，提高 5.1%。
- 方法: 在 353 个数据集、约 80 万小时 EEG 上预训练带电极拓扑信息的模型，分别改变数据量（5.6 万到 80 万小时）和参数量（1800 万到 1.08 亿），在 20 个下游数据集上评估。
- 注: 预印本，2026 年 12 月 15 日发布。摘要承诺在 mind.eeg.fm 公开代码和预训练权重。论文为 arXiv 默认许可，不能使用论文图，图片取自项目页面。
- 论文: https://arxiv.org/abs/2612.24072 (arXiv preprint)
- 页面: https://mind.eeg.fm

#### Subject Identity as a Shortcut: Rethinking Self-Supervised Pretraining for EEG Foundation Models — Ziyuan Zhang, Xu Zhang, Yang Zheng, … Jimin Liang (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 脑模型, 人类
- 核心想法: EEG 基础模型学到的，可能是“你是谁”，而不是“你在做什么”。
- 内容: 本文在五个标准脑机接口基准上审查了五个已发布的 EEG 基础模型。预训练增强了“这是谁”的信息，任务信息却没有相应提升，作者称之为被试身份捷径。在冻结模型上做线性探针，跨会话识别个人的效果达到或超过完整训练的 EEG 基线；作者尝试的修正能削弱捷径，但没有带来稳定的任务提升。
- 方法: 线性探针、方差分解、t-SNE 与表征相似性分析，并另行预训练掩码式与对比式模型来定位原因。
- 注: 这也是一个隐私问题：同样的表征可以当作生物特征识别。论文采用 arXiv 默认许可，故不展示图片。
- 论文: https://arxiv.org/abs/2612.32939 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.32939

#### An EEG foundation model trained on 250,000 hours of clinical recordings from a single epilepsy center — Maximilian Kalcher, Mario Tachikawa, Murezi Capaul, … Tena Dubcek (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 一个通用视觉模型加上一家医院的存档，就能与专为 EEG 设计的模型相当。
- 内容: EPI-250K 是一个通用的层级视觉 Transformer，用一家癫痫中心 8,352 名患者约 25 万小时的临床 EEG 预训练；EPI-300K 另加 5 万小时生成的阵发性 EEG。在 21 个公开任务上冻结评测，两者的平均平衡准确率略高于最强对手 REVE（0.531 和 0.533 对 0.528）。EPI-250K 只用一个电极仍保留全导联准确率的 93%，两个模型编码的患者身份信息也少于 REVE（0.59 和 0.62 对 0.92）。
- 方法: 把 EEG 压缩为六个脑区平均信号并用头皮坐标定位，以联合嵌入预测方式预训练，再与五个开源模型做冻结评测。
- 注: 相对 REVE 的优势很小。生成数据对癫痫发作判别的帮助，与直接对真实事件过采样相当。
- 论文: https://arxiv.org/abs/2612.38557 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.38557

#### Session Identity Is Not Longitudinal Identity: Auditing and Calibrating EEG Foundation Models Across Years — Nishant Bhargava (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 所谓“脑指纹”很大一部分是电极帽和当天的状态，但剩下的仍足以在多年后认出这个人。
- 内容: EEG 基础模型几乎能准确认出一个人，但它认出的是人，还是那次录制？作者用 307 位成年人检验四个模型，他们在一个月到五年后再次接受记录。对 Meta 的 Universal Brain Model，等错误率从同一次记录内的 0.3% 升到五年后的 12.2%；去掉从他人数据中学到的日内变化，再结合一种经典指标后，降到 3.7%。
- 方法: 在三个公开数据集中，比较同一次记录内、同一天内和不同次来访之间的冻结嵌入。
- 注: 单一作者的预印本。对隐私而言有两面：识别力没有宣称的那么强，但五年后仍能认出人。
- 论文: https://arxiv.org/abs/2612.43278 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.43278

#### EEG-FilterCheck: Sub-Hertz and Phase-Response Shortcuts Hijack Modern EEG Foundation Models — F. Shah, D. Karnani (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: EEG 数据再多，也挡不住模型去读滤波器而不是读大脑。
- 内容: 各个 EEG 实验室的滤波设置略有不同，基础模型可能会抓住这一点走捷径。研究用五个数据集、73 人的数据测试了八个开放模型，它们都会把不到 1 赫兹的滤波差异当成要解码的内容，包括用多达 80 万小时数据预训练的模型。信号质量高的睡眠数据几乎看不出这个问题。微调时随机改变滤波设置，可以缩小部分模型的差距。
- 方法: 训练时故意让滤波截止频率或相位与标签绑定，测试时再反转，比较八个模型和简单基线。
- 注: 可与本目录中的 “Subject Identity as a Shortcut” 和会话身份审计一起读。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.26.776872v1 (bioRxiv (preprint)) doi:10.64898/2026.12.26.776872
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.26.776872v1

#### BrainOmni: A Brain Foundation Model for Unified EEG and MEG Signals — Qinfan Xiao, Ziyun Cui, Chi Zhang, Siqi Chen, et al. (2025)
- 类型: 模型 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 同一股电流的电学与磁学视角，用一个分词器统一。
- 内容: BrainOmni 被称为第一个同时覆盖 EEG 和 MEG 的基础模型。它的 BrainTokenizer 借助一个了解传感器位置、朝向和类型的传感器编码器，把时空脑活动量化成离散编码；模型在 1,997 小时 EEG 和 656 小时 MEG 上预训练，能泛化到未见过的设备，而且 EEG 与 MEG 联合训练对两种模态都有提升。
- 方法: 感知传感器属性的离散分词器，再在合并的公开 EEG 与 MEG 数据上自监督预训练。
- 论文: https://arxiv.org/abs/2505.18185 (NeurIPS 2025)

#### REVE: A Foundation Model for EEG -- Adapting to Any Setup with Large-Scale Pretraining on 25,000 Subjects — Yassine El Ouahidi, Jonathan Lys, Philipp Thölke, Nicolas Farrugia, et al. (2025)
- 类型: 模型 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 把每个电极的位置编码进去，任何脑电帽都能读。
- 内容: REVE 引入四维位置编码，让同一个模型能接收任意时长、任意电极布局的 EEG。它用遮盖自编码在 92 个数据集、25,000 名被试、超过 60,000 小时的脑电上预训练，在运动想象、癫痫检测、睡眠分期、认知负荷和情绪等 10 个下游任务上取得最优结果。
- 方法: 带四维（x、y、z、时间）位置编码的遮盖自编码器；在 10 个任务上做线性探测和微调。
- 论文: https://arxiv.org/abs/2510.21585 (NeurIPS 2025) doi:10.52202/085713-0760
- 页面: https://brain-bzh.github.io/reve/

#### BrainWave: A Brain Signal Foundation Model for Clinical Applications — Zhizhang Yuan, Fanqi Shen, Meng Li, Yuguo Yu, et al. (2024)
- 类型: 模型 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 一个模型同时覆盖头皮脑电和颅内脑电，目标是临床。
- 内容: BrainWave 被称为第一个同时面向侵入式与非侵入式脑电记录的基础模型，在约 16,000 人、超过 40,000 小时（13.79 TB）的数据上预训练。作者报告它在神经疾病诊断上达到最优，能在不同记录条件和疾病间零样本迁移，并可不微调做小样本分类。
- 方法: 在合并的头皮与颅内脑电上做遮盖建模，在临床诊断任务上评估。
- 注: 数据混合了侵入式与非侵入式记录；没有找到可用的项目图片，卡片以文字显示。
- 论文: https://arxiv.org/abs/2402.10251 (arXiv preprint)

#### Large Brain Model for Learning Generic Representations with Tremendous EEG Data in BCI — Wei-Bang Jiang, Li-Ming Zhao, Bao-Liang Lu (2024)
- 类型: 模型 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 像对待语言一样对待脑电：分词、遮盖、预测。
- 内容: LaBraM 把任意电极布局的 EEG 切成通道片段，先通过预测神经频谱训练一个向量量化的“神经分词器”，再让 Transformer 预测被遮盖片段的编码。模型在约 20 个数据集、约 2,500 小时的 EEG 上预训练，在异常检测、事件类型分类、情绪识别和步态预测上均超过对比方法。
- 方法: 通道片段分词、向量量化神经分词器，以及 Transformer 的遮盖编码预测。
- 论文: https://arxiv.org/abs/2405.18765 (ICLR 2024)
- 页面: https://github.com/935963004/LaBraM
- 代码: https://github.com/935963004/LaBraM

#### CBraMod: A Criss-Cross Brain Foundation Model for EEG Decoding — Jiquan Wang, Sha Zhao, Zhiling Luo, Yangxuan Zhou, et al. (2024)
- 类型: 模型 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 脑电的空间和时间是两回事，就分开去关注。
- 内容: CBraMod 用两条并行的“十字交叉”注意力分别建模 EEG 的空间和时间依赖，并用非对称条件位置编码适配不同电极格式。模型通过遮盖片段重建在超大规模 EEG 语料上预训练，并在 12 个公开数据集、最多 10 个下游脑机接口任务上评估。
- 方法: 空间与时间注意力并行的十字交叉 Transformer，遮盖式 EEG 重建预训练。
- 论文: https://arxiv.org/abs/2412.07236 (ICLR 2025)
- 页面: https://github.com/wjq-learning/CBraMod
- 代码: https://github.com/wjq-learning/CBraMod

#### BrainBERT: Self-supervised representation learning for intracranial recordings — Christopher Wang, Vighnesh Subramaniam, Adam Uri Yaari, Gabriel Kreiman, et al. (2023)
- 类型: 模型 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类, 脑模型
- 核心想法: 颅内信号的 BERT：预训练一次，解码多种内容。
- 内容: BrainBERT 是在大量无标注颅内记录上预训练的 Transformer，输入是超分辨率频谱图，训练方式借鉴了语音模型的遮盖策略。它用更少的标注数据实现更高的解码准确率，能迁移到电极位置不同的新被试，作者还用它比较了不同脑区计算的内在维度。
- 方法: 在无标注颅内（sEEG）数据上做遮盖频谱预训练，再微调用于解码。
- 注: 数据来自癫痫患者的颅内记录；此处把它归入“EEG 与 MEG”，泛指电生理信号。
- 论文: https://arxiv.org/abs/2302.14367 (ICLR 2023)
- 页面: https://github.com/czlwang/BrainBERT
- 代码: https://github.com/czlwang/BrainBERT

#### BIOT: Cross-data Biosignal Learning in the Wild — Chaoqi Yang, M. Brandon Westover, Jimeng Sun (2023)
- 类型: 模型 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 无论有几个通道，都让每段记录读起来像一个句子。
- 内容: BIOT 把通道不一致、长度不同、存在缺失的生物信号统一成“生物信号句子”：每个通道切成定长片段，再加上通道嵌入和相对位置嵌入。在 CHB-MIT 癫痫检测任务上，基础模型的平衡准确率比基线高 3%，用其他数据源预训练后还能再提高最多 4%。
- 方法: 把各通道片段展平为一个序列交给 Transformer；在 EEG、心电和运动传感信号上评估。
- 论文: https://arxiv.org/abs/2305.10351 (arXiv preprint)

### fMRI 基础模型

全脑 BOLD 动态的预训练模型。

#### Towards a general-purpose foundation model for fMRI analysis — Cheng Wang, Yu Jiang, Zhihao Peng, Chenxin Li, … et al. (2025)
- 类型: 模型 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 把 fMRI 预训练扩到 5 万人，同时甩掉繁琐的预处理流程。
- 内容: NeuroSTORM 直接从原始 4D fMRI 学习，预训练数据为多中心、5 到 100 岁、超过 50,000 名被试的 2,865 万帧 fMRI。它在人口学与表型预测、疾病诊断、被试再识别和状态分类五类下游任务上都优于现有方法，并在两个包含 17 种诊断的多医院队列上取得最好的诊断表现。
- 方法: 在 4D 体数据上的时空模型，配合轻量级任务适配。
- 论文: https://arxiv.org/abs/2506.11167 (arXiv preprint)

#### Brain Harmony: A Multimodal Foundation Model Unifying Morphology and Function into 1D Tokens — Zijian Dong, Ruilin Li, Joanna Su Xian Chong, Niousha Dehestani, et al. (2025)
- 类型: 模型 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 功能追随结构，那就把两者编码进同一个潜在大脑。
- 内容: BrainHarmonix 把大脑结构（T1 MRI）和功能（fMRI 时间序列）压缩成同一组紧凑的连续一维 token。模型在 64,594 个 T1 加权体数据和 70,933 条 fMRI 时间序列上预训练，能处理不同重复时间（TR）的 fMRI，在神经发育与神经退行性疾病分类和认知预测上都优于以往方法。
- 方法: 结构与功能编码器先做几何预对齐，再通过共享的“脑枢纽” token 融合。
- 论文: https://arxiv.org/abs/2509.24693 (NeurIPS 2025)

#### BrainLM: A foundation model for brain activity recordings — Josue Ortega Caro, Antonio Henrique de Oliveira Fonseca, Syed Rizvi, Matteo Rosati, … David van Dijk (2024)
- 类型: 模型 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 一个以全脑 BOLD 时刻为“词”的语言模型。
- 内容: BrainLM 是一个用遮盖预测训练的脑活动动态模型，训练数据为 6,700 小时 fMRI。微调后，它能预测年龄、焦虑、PTSD 等临床变量并预测未来的脑状态，还能泛化到训练时没见过的队列；零样本时，它无需网络标签就能从原始 fMRI 中找出内在功能网络。
- 方法: 对分区后的 fMRI 时间序列做遮盖自编码，再做微调和零样本分析。
- 论文: https://proceedings.iclr.cc/paper_files/paper/2024/hash/029ce70401321de3808b3ac39e1ab167-Abstract-Conference.html (ICLR 2024)
- 页面: https://github.com/vandijklab/BrainLM
- 代码: https://github.com/vandijklab/BrainLM

#### Brain-JEPA: Brain Dynamics Foundation Model with Gradient Positioning and Spatiotemporal Masking — Zijian Dong, Ruilin Li, Yilei Wu, Thuan Tinh Nguyen, et al. (2024)
- 类型: 模型 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 预测缺失脑区的“含义”，而不是它的像素。
- 内容: Brain-JEPA 把联合嵌入预测架构（JEPA）用于 fMRI：它预测被遮盖脑区和时间窗的表征，而不是原始信号。两个关键设计是“脑梯度定位”（为脑分区建立功能坐标系）和时空遮盖；模型在人口学预测、疾病诊断与预后、特质预测上达到最优，在不同族群间的泛化也优于以往的脑模型。
- 方法: 在 fMRI 上做 JEPA 式潜表示预测，配合基于功能梯度的位置编码与时空遮盖；评估微调与线性探测。
- 注: NeurIPS 2024 Spotlight 论文。
- 论文: https://proceedings.neurips.cc/paper_files/paper/2024/hash/9c3828adf1500f5de3c56f6550dfe43c-Abstract-Conference.html (NeurIPS 2024)
- 页面: https://github.com/Eric-LRL/Brain-JEPA
- 代码: https://github.com/Eric-LRL/Brain-JEPA

#### SwiFT: Swin 4D fMRI Transformer — Peter Yongho Kim, Junbeom Kwon, Sunghwan Joo, Sangyoon Bae, et al. (2023)
- 类型: 模型 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 跳过脑分区，让注意力直接读原始 4D 扫描。
- 内容: SwiFT 用四维窗口自注意力直接从 4D fMRI 体数据学习，不依赖手工特征。在 HCP、ABCD 和 UK Biobank 静息态数据上，它对性别、年龄和认知智力的预测优于以往模型，基于对比损失的自监督预训练还能进一步提升下游表现。
- 方法: 把 Swin Transformer 扩展到 fMRI 的四维窗口；对比式预训练；用积分梯度做归因。
- 论文: https://arxiv.org/abs/2307.05916 (NeurIPS 2023)

### 神经元群体模型

跨多只动物、多次记录和多个脑区的单神经元数据训练的模型。

#### Pretraining on 50,000 Hours of Unlabeled Brain Data — Neuralink (2026)
- 类型: 模型 · 方式: 侵入式 · 系统: 人类, 脑模型
- 核心想法: 日常使用中积累的数千小时无标注植入记录，可以预训练出让解码器更准、寿命长得多的编码器。
- 内容: Neuralink 介绍了用试验参与者的无标注记录预训练的自监督编码器，数据总量超过 5 万小时，仅第一位参与者就有 9000 多小时、224 亿个 spike。每位参与者有自己的编码器（Mamba 主干，Perceiver 式输入层把每次放电当作 token），训练目标是空间掩蔽的自泊松回归：用一半通道预测另一半。公司报告有六位参与者刷新个人纪录，三位超过此前 10.39 BPS 的纪录，一位达到 11.32 BPS；有些解码器连续三周以上不重新校准仍然可用。
- 方法: 每位参与者各自的编码器采用 Mamba 主干和把放电当作 token 的 Perceiver 式输入层，以空间掩蔽的自泊松回归训练，再在嵌入之上拟合解码器。
- 注: 公司 2026 年 10 月 1 日的工程博文，所有数字均为公司自述，未经同行评议。模型目前仍是每人一个：文中说多参与者模型做出的解码器在线使用时还没有更好，不过一个只用 P9 数据训练的模型在冻结 99% 权重的情况下成功迁移到了 P2。
- 页面: https://neuralink.com/updates/pretraining-on-50000-hours/

#### Gradient-Free Cross-Subject Generalization in Intracortical Motor Decoding — Tommaso Boccato, Michał Olak, Margarida Sousa, … Matteo Ferrante (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 猕猴, 脑模型
- 核心想法: 告诉解码器当时做了什么动作，它就能弄清每个电极的含义。
- 内容: CACO 只需少量带标签的校准试次，就能从新受试者的植入电极中解码运动，完全不需要梯度训练。它把校准时的神经活动和运动标签放在一起看，从而学会每个通道的贡献。在五个非人灵长类数据集上，它能推广到没见过的受试者，而此前的解码器 POYO 和 SPINT 做不到。
- 方法: 在 SPINT 基础上改造的交叉注意力解码器，其通道编码器以校准标签为条件。
- 注: 作者自己也说，对新任务的泛化还只是初步迹象。
- 论文: https://arxiv.org/abs/2612.43560 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.43560

#### Multi-session, multi-task neural decoding from distinct cell-types and brain regions — Mehdi Azabou, Krystal Xuejing Pan, Vinam Arora, Ian Jarratt Knight, Eva L. Dyer, Blake Aaron Richards (2025)
- 类型: 模型 · 状态: 同行评审 · 方式: 计算机内 · 系统: 小鼠, 脑模型
- 核心想法: 一个解码器读懂多种细胞类型、多个脑区、多种任务。
- 内容: POYO+ 把 POYO 扩展到钙成像时间序列、跨多个脑区和细胞类型的记录，并加入可做回归、分类和分割的多任务解码器。它在 Allen 研究所 Brain Observatory 双光子数据上训练，覆盖小鼠 6 个脑区的 10 万多个神经元。
- 方法: 在 POYO 架构上加入面向规则时间序列的数值投影和多任务输出解码器。
- 论文: https://openreview.net/forum?id=IuU0wcO0mo (ICLR 2025)
- 页面: https://poyo-plus.github.io/

#### The Neural Pile: 476 billion tokens of broad-coverage spiking neural activity data — Emin Orhan, Feiyi Wang (2025)
- 类型: 数据集 · 状态: 预印本 · 方式: 计算机内 · 系统: 猕猴, 小鼠, 大鼠, 脑模型
- 核心想法: 神经科学的 Pile：足以训练大模型规模的放电数据。
- 内容: Neural Pile 是一个精心整理的灵长类与啮齿类放电数据集合：灵长类 340 亿、啮齿类 4,410 亿未压缩 token。它附带一个独立测试集作为神经活动预测基准，并发布了在其上预训练、80 亿参数、上下文长度 131k token 的基线模型。
- 方法: 汇集并分词公开放电数据，训练下一 token 预测基线。
- 注: NeurIPS 2025 研讨会论文（Foundation Models for the Brain and Body）。
- 论文: https://neurips.cc/virtual/2025/132685 (NeurIPS 2025 Workshop: Foundation Models for the Brain and Body)
- 数据: https://huggingface.co/datasets/eminorhan/neural-pile-primate

#### A Generalist Intracortical Motor Decoder — Joel Ye, Fabio Rizzoglio, Adam Smoulder, Hongwei Mao, … Robert Gaunt (2025)
- 类型: 模型 · 状态: 预印本 · 方式: 侵入式 · 系统: 人类, 猕猴, 脑模型
- 核心想法: 一个运动解码基础模型，也坦白说明了规模化在哪里停滞。
- 内容: NDT3 是一个自回归 Transformer，在来自 30 多只猴子和多名人类被试、共 2,000 小时、配有多种运动变量的皮层内放电数据上预训练。它改善了 8 个下游解码任务，并能应对多种神经数据分布漂移；但作者也指出，单靠扩大规模似乎难以克服传感器差异和输出刻板化的问题。
- 方法: 在猴子与人类皮层内脑机接口被试的放电和行为数据上做自回归预训练，并分析规模效应。
- 注: 预印本；包含人类皮层内脑机接口被试的数据。
- 论文: https://doi.org/10.1101/2025.02.02.634313 (bioRxiv) doi:10.1101/2025.02.02.634313
- 页面: https://github.com/joel99/ndt3
- 代码: https://github.com/joel99/ndt3

#### Neural Encoding and Decoding at Scale — Yizi Zhang, Yanchen Wang, Mehdi Azabou, Alexandre Andre, … et al. (2025)
- 类型: 模型 · 状态: 预印本 · 方式: 计算机内 · 系统: 小鼠, 脑模型
- 核心想法: 一个模型，在神经元与行为之间双向翻译。
- 内容: NEDS 是一个多模态、多任务模型，同时完成神经编码（行为 → 神经活动）和解码（神经活动 → 行为），其遮盖策略在神经、行为、模态内和跨模态之间轮换。它在 International Brain Laboratory 重复位点数据（83 只做同一视觉决策任务的小鼠）上预训练，在新动物上微调后，编码与解码都达到最优；其嵌入还在没有专门训练的情况下，能预测每段记录来自哪个脑区。
- 方法: 在 IBL Neuropixels 数据上跨神经与行为模态做多任务遮盖；在留出的动物上微调。
- 注: “universal translator”MtM 模型（zhang-2024-universal-translator）的后续工作。
- 论文: https://arxiv.org/abs/2504.08201 (arXiv preprint)

#### Towards a "universal translator" for neural dynamics at single-cell, single-spike resolution — Yizi Zhang, Yanchen Wang, Donato Jimenez-Beneto, Zixuan Wang, … et al. (2024)
- 类型: 模型 · 状态: 预印本 · 方式: 计算机内 · 系统: 小鼠, 脑模型
- 核心想法: 轮流遮盖神经元、时间和脑区，模型就学会在它们之间“翻译”。
- 内容: 这种“多任务遮盖”（MtM）方法在时间步、神经元和脑区之间轮流遮盖并重建活动，目标是建立跨脑区的放电基础模型。在 International Brain Laboratory 48 只动物、48 次记录的重复位点 Neuropixels 数据上，它改进了单神经元与脑区层面的活动预测、前向预测和行为解码，多动物训练还提升了对未见动物的泛化。
- 方法: 在 IBL Neuropixels 记录上做自监督多任务遮盖，并与 NDT 类基线比较。
- 论文: https://arxiv.org/abs/2407.14668 (arXiv preprint)
- 页面: https://ibl-mtm.github.io/

#### Neural Data Transformer 2: Multi-context Pretraining for Neural Spiking Activity — Joel Ye, Jennifer L. Collinger, Leila Wehbe, Robert Gaunt (2023)
- 类型: 模型 · 状态: 预印本 · 方式: 侵入式 · 系统: 人类, 猕猴, 脑模型
- 核心想法: 把所有记录和被试合在一起，让预训练吸收数据漂移。
- 内容: NDT2 是面向皮层内放电的时空 Transformer，它跨越运动脑机接口数据集中的不同记录、不同被试和不同任务进行预训练，克服了通常阻碍数据合并的情境漂移。预训练使它在下游解码中能快速适应新情境，为预训练网络用于皮层内脑机接口控制铺路。
- 方法: 在猴子与人类运动脑机接口数据上做多情境遮盖预训练，再微调解码。
- 论文: https://doi.org/10.1101/2023.09.18.558113 (bioRxiv) doi:10.1101/2023.09.18.558113
- 页面: https://github.com/joel99/context_general_bci
- 代码: https://github.com/joel99/context_general_bci

#### A Unified, Scalable Framework for Neural Population Decoding — Mehdi Azabou, Vinam Arora, Venkataramana Ganesh, Ximeng Mao, et al. (2023)
- 类型: 模型 · 状态: 同行评审 · 方式: 计算机内 · 系统: 猕猴, 脑模型
- 核心想法: 让每一个放电都成为 token，神经元就不再需要固定编号。
- 内容: POYO 把单个放电事件当作 token，再用交叉注意力和 PerceiverIO 骨干构造群体活动的潜在 token，使记录到不同神经元的数据能共用一个模型。预训练覆盖 7 只非人灵长类、158 次记录、超过 27,373 个神经单元和 100 多小时数据，并能以少量标注适应神经元对应关系未知的新记录。
- 方法: 放电分词、PerceiverIO 潜在瓶颈、多记录预训练，以及小样本单元嵌入适配。
- 论文: https://proceedings.neurips.cc/paper_files/paper/2023/hash/8ca113d122584f12a6727341aaf58887-Abstract-Conference.html (NeurIPS 2023)
- 页面: https://poyo-brain.github.io/

#### Neuroformer: Multimodal and Multitask Generative Pretraining for Brain Data — Antonis Antoniades, Yiyi Yu, Joseph Canzano, William Wang, Spencer LaVere Smith (2023)
- 类型: 模型 · 状态: 预印本 · 方式: 计算机内 · 系统: 小鼠, 脑模型
- 核心想法: 生成下一个放电，回路结构便随之浮现。
- 内容: Neuroformer 把细胞分辨率的放电数据重新表述为自回归的时空生成问题，使用多模态、多任务的 GPT 式模型。在模拟回路上，它既能预测活动，也能推断出底层连接（包括方向）；在小鼠视觉皮层数据上预训练后，只需少量微调就能预测动物行为。
- 方法: 在放电 token 与刺激、行为多模态上的自回归 Transformer，并做联合训练的消融。
- 论文: https://arxiv.org/abs/2311.00136 (arXiv preprint)

#### Representation learning for neural population activity with Neural Data Transformers — Joel Ye, Chethan Pandarinath (2021)
- 类型: 模型 · 状态: 预印本 · 方式: 计算机内 · 系统: 猕猴, 脑模型
- 核心想法: 不靠循环也能建模群体动力学：Transformer 进入放电建模。
- 内容: Neural Data Transformer（NDT）不用循环结构来建模神经元群体放电。在合成动力系统和猴子伸手任务中的运动皮层数据上，它的效果与最好的循环模型相当，而 3.9 毫秒的推理比循环基线快 6 倍以上，满足实时脑机接口的回路时间。
- 方法: 在分箱放电计数上训练遮盖式 Transformer，与 LFADS 类循环网络比较。
- 注: NDT2 与 NDT3 的前身。
- 论文: https://arxiv.org/abs/2108.01210 (arXiv preprint)

### 通用与多模态脑模型

一个模型覆盖多种模态、任务和被试：TRIBE、Universal Brain Model 等。

#### A foundation model of vision, audition, and language for in-silico neuroscience — Stéphane d'Ascoli, Jérémy Rapin, Yohann Benchetrit, Teon Brooks, … Jean-Rémi King (2026)
- 类型: 模型 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 多模态模型, 脑模型
- 核心想法: 一个在扫描任何人之前就能先拿来做实验的大脑。
- 内容: TRIBE v2 是一个三模态（视频、音频、语言）基础模型，用来预测人脑活动，训练数据是统一整理的、720 名被试超过 1,000 小时的 fMRI。它能对新刺激、新任务和新被试预测高分辨率的脑反应，准确率比传统线性编码模型高出数倍；在计算机内重跑经典视觉和神经语言学实验时，它复现了几十年实证研究确立的结果；其潜在特征还揭示了多感觉整合在皮层上的精细分布。
- 方法: 预训练的视频、音频、语言编码器接入 Transformer，映射到皮层表面；在计算机内复现经典实验范式。
- 注: Meta FAIR 于 2026 年 3 月 26 日发布，附代码、权重（CC BY-NC 4.0）和交互演示；arXiv 版本于 2026 年 5 月 5 日上线。
- 论文: https://ai.meta.com/research/publications/a-foundation-model-of-vision-audition-and-language-for-in-silico-neuroscience/ (Meta FAIR / arXiv preprint)
- 页面: https://ai.meta.com/research/publications/a-foundation-model-of-vision-audition-and-language-for-in-silico-neuroscience/
- 演示: https://aidemos.atmeta.com/tribev2/
- 代码: https://github.com/facebookresearch/tribev2
- 数据: https://huggingface.co/facebook/tribev2

#### Universal Brain Model: a unified architecture to scale with human brain activity — Hubert Banville, Stéphane d'Ascoli, Simon Dahan, Julien Gadonneix, … Jean-Rémi King (2026)
- 类型: 模型 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 一个编码器，读懂我们记录人脑的每一种方式。
- 内容: Universal Brain Model 被称为第一个统一五种人类脑记录方式（EEG、MEG、颅内脑电、fMRI 和 fNIRS）的基础模型，用自监督和监督目标在超过 35,000 人、10 万多小时的记录上训练。在 NeuralBench（覆盖五种设备的 74 个任务）上与 60 个模型比较，它在每种设备上的总分都是第一，在 73% 的任务–设备组合中排进前三，而且性能随模型规模和算力稳定增长。
- 方法: 各设备专属的分词器接入同一个共享 Transformer 编码器，用遮盖重建和刺激嵌入预测预训练，在 NeuralBench 上评估。
- 注: Meta FAIR 预印本（2026 年 12 月 9 日）。只用人类数据，不含动物记录和单神经元放电。代码为 MIT 许可；公开的权重（CC BY-NC 4.0）是只用部分研究数据训练的较小版本。即 Amber 所说的“universal brain model”。
- 论文: https://github.com/facebookresearch/universal-brain/blob/main/paper/universal_brain_model.pdf (Meta FAIR preprint)
- 页面: https://github.com/facebookresearch/universal-brain
- 演示: https://aidemos.atmeta.com/universal-brain/
- 代码: https://github.com/facebookresearch/universal-brain
- 数据: https://huggingface.co/facebook/universal-brain-base

#### Calibrating a brain foundation model to individual viewers — Raphael Hauser, Emre Kavak, Young-Eun Lee, Manish Saggar (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 个性化几乎对每个人都有用，但只有一点点；尚未解释的信号大多仍在众人共享的反应里。
- 内容: 知道“这个人是谁”能让脑基础模型提升多少？在冻结的 TRIBE v2 之上，加一个针对个人的小型岭回归修正，就能改进对观影皮层反应的预测：HCP 的 174 人中有 169 人、Spacetop 的 79 人中有 77 人获益。但提升很小（平均 0.0064 与 0.0061），而直接取其他观众看同一影片的平均反应，优势比个体校准的收益大约高一个数量级。
- 方法: 在冻结的 TRIBE v2 特征上比较零样本、共享读出、个体岭回归与微调，并用未见过的影片测试。
- 注: 基于 dascoli-2026-tribe-v2。
- 论文: https://doi.org/10.64898/2026.12.10.772790 (bioRxiv preprint) doi:10.64898/2026.12.10.772790
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.10.772790v1

#### A generalisable foundation model of human electrophysiology with a shared cortical representation — Qinfan Xiao, Zheqi Yuan, Jimin Zhuang, … Chao Zhang (2026)
- 类型: 论文 · 状态: 预印本 · 系统: 人类, 脑模型
- 核心想法: 三种“听”皮层的方式共用一个潜空间，而且不需要解剖数据。
- 内容: BrainOmni2 是面向人类电生理信号的自监督基础模型，用 33,611 名参与者、超过 3.5 万小时的 EEG、MEG 和颅内 EEG 预训练。它不需要个体解剖结构或正向模型，就学到了与已知皮层组织相符的共享潜在表征。作者报告它在多种解码任务上达到或超过专用模型和其他基础模型，在训练数据少或通道少时仍保持优势。
- 方法: 用基于查询的空间注意力把各设备的传感器映射到一组共享的潜在查询，在汇集的记录上自监督训练。
- 注: 是 xiao-2025-brainomni（只含 EEG 与 MEG）的后续版本，同时使用非侵入与侵入式记录。可与 banville-2026-universal-brain-model 对照。
- 论文: https://arxiv.org/abs/2612.34320 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.34320

#### Compact Spatiotemporal Representations via Summary Tokens for Human Intracranial Recordings — Mohammad Hosseini, Enes Burak Bilgin, Eray Erturk, Alireza Habibzadeh, et al. (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 人类, 脑模型
- 核心想法: 让所有电极的信息都经过少量摘要词元，模型就更容易跨大脑迁移。
- 内容: MATCHA 是面向颅内电极记录的基础模型；每位患者的电极布局都不同，是这类数据的难点。它学习两种摘要词元：一种在时间上概括每个通道，另一种在每一时刻概括所有通道，并且必须通过它们重建被遮蔽的信号。在 Du-IN 言语数据集上，它在全部 12 名参与者中都优于 Du-IN 模型，其中 11 人受益于这一信息瓶颈。
- 方法: 带信息瓶颈的分解式掩码自编码器，在约 29 小时的 Brain Treebank sEEG 上预训练。
- 注: 来自 Shanechi 实验室。预训练数据来自 10 名观看电影的儿科癫痫患者。
- 论文: https://arxiv.org/abs/2612.39699 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.39699

#### TRIBE: TRImodal Brain Encoder for whole-brain fMRI response prediction — Stéphane d'Ascoli, Jérémy Rapin, Yohann Benchetrit, Hubert Banville, Jean-Rémi King (2025)
- 类型: 模型 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 多模态模型, 脑模型
- 核心想法: 给脑模型和大脑一样的输入：画面、声音和语言同时进来。
- 内容: TRIBE 被训练来跨模态、跨皮层区域、跨个体预测大脑对刺激的反应：它把预训练的文本、音频和视频基础模型的表征合在一起，再用 Transformer 处理时间，预测人看视频时的 fMRI 反应。它以明显优势获得 Algonauts 2025 脑编码竞赛第一名；消融实验显示，单模态模型能预测各自对应的感觉网络，但在高级联合皮层中，多模态模型全面胜出。
- 方法: 冻结的视频、音频、文本编码器，加上时间 Transformer 和被试专属输出层，在 Algonauts 2025 看电影 fMRI 上训练。
- 注: Algonauts 2025 冠军，TRIBE v2 的前身。
- 论文: https://arxiv.org/abs/2507.22229 (arXiv preprint)
- 页面: https://github.com/facebookresearch/algonauts-2025
- 代码: https://github.com/facebookresearch/algonauts-2025

#### The Algonauts Project 2025 Challenge: How the Human Brain Makes Sense of Multimodal Movies — Alessandro T. Gifford, Domenic Bersch, Marie St-Laurent, Basile Pinsard, … et al. (2024)
- 类型: 数据集 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 多模态模型
- 核心想法: 一场公开竞赛：预测正在看电影的大脑。
- 内容: Algonauts 2025 挑战赛与 Courtois 神经建模项目（CNeuroMod）合作，要求参赛者建立能泛化到训练分布之外的多模态脑编码模型，训练数据是当时最大的看电影 fMRI 数据集。公开排行榜让结果可以直接比较，获胜模型在 CCN 2025 上展示。
- 方法: 共享 CNeuroMod 看电影 fMRI，留出分布外的测试影片，自动更新排行榜。
- 注: TRIBE（Meta FAIR）赢得了这次挑战赛。
- 论文: https://arxiv.org/abs/2501.00504 (arXiv preprint)
- 视频: https://www.youtube.com/watch?v=KvLDpsIO2eg
- 页面: https://algonautsproject.com/

### 数字孪生与计算机内神经科学

足够准确、可以代替动物或人来做实验的模型。

#### How Human is an AI Model of the Brain? In Silico Cortical Dynamics Selectively Converge with In Vivo EEG During Naturalistic Viewing — R. D. Torrence, S. B. Barnett (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 模拟的大脑在运动上通过了 EEG 检验，在声音上则不明确。
- 内容: Meta 的 TRIBE v2 能预测人看影片时的 fMRI 反应。这项研究想知道，它模拟的大脑是否也与真实的 EEG 对得上；EEG 来自两组观看电影预告片的人，分别为 40 人和 29 人。最清楚的对应出现在视觉运动上：18 部预告片中有 17 部与枕叶 beta 节律相关。声音和语音方面的结果则好坏参半，或没有效应。
- 方法: 在两项研究的 2,152 个 1 秒时间窗上，对齐刺激特征、TRIBE 预测和 EEG。
- 注: 作者并未声称模拟信号与记录信号等同。许可不允许改编图片，故未配图。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.23.776403v1 (bioRxiv (preprint)) doi:10.64898/2026.12.23.776403
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.23.776403v1

#### Foundation model of neural activity predicts response to new stimulus types — Eric Y. Wang, Paul G. Fahey, Zhuokun Ding, Stelios Papadopoulos, … Andreas S. Tolias (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 小鼠, 脑模型
- 核心想法: 一个小鼠视觉皮层的数字孪生，对没见过的刺激也有效。
- 内容: 作者从多只小鼠的视觉皮层采集了大量神经活动，训练出一个能预测神经元对任意自然视频反应的基础模型。它只需少量训练就能推广到新小鼠，也能推广到相干运动、噪声图案等新的刺激类型；模型学到的特征还能在 MICrONS 功能连接组数据中预测解剖细胞类型、树突特征和神经元连接。
- 方法: 在多只观看自然视频的小鼠双光子记录上训练共享核心网络，每只动物有独立读出层；在分布外刺激和 MICrONS 解剖数据上检验。
- 注: MICrONS 计划的一部分。
- 论文: https://doi.org/10.1038/s41586-025-08829-y (Nature 640, 470–477) doi:10.1038/s41586-025-08829-y

#### In silico discovery of representational relationships across visual cortex — Alessandro T. Gifford, Maya A. Jastrzębowska, Johannes J. D. Singer, Radoslaw M. Cichy (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 在脑模型里搜索能把两个脑区“拉开”的图像，再到真实大脑里核对。
- 内容: 关系神经控制（RNC）借助编码模型，在计算机内为大量图像生成各视觉区的 fMRI 反应，搜索能让两个脑区反应一致或分离的图像。结果显示，脑区间共享或独有的表征内容取决于皮层距离、类别选择性和在视觉层级中的位置；这些计算机内的发现随后在独立被试的真实 fMRI 中得到验证。
- 方法: 用训练好的 fMRI 编码模型生成计算机内反应，搜索具有控制作用的图像，再用新的 fMRI 实验验证预测。
- 论文: https://arxiv.org/abs/2411.10872 (Nature Human Behaviour (2025))
- 代码: https://github.com/gifale95/RNC

#### The Dynamic Sensorium competition for predicting large-scale mouse visual cortex activity from videos — Polina Turishcheva, Paul G. Fahey, Laura Hansel, Rachel Froebe, … et al. (2023)
- 类型: 数据集 · 状态: 预印本 · 方式: 计算机内 · 系统: 小鼠, 脑模型
- 核心想法: 为视觉皮层数字孪生提供一把公共的尺子。
- 内容: Sensorium 2023 是针对小鼠视觉皮层动态模型的基准竞赛：新数据集来自 10 只小鼠的初级视觉皮层，包含 78,000 多个神经元对每个神经元 2 小时以上视频的反应，以及行为数据。附加赛道用统计特性与训练集不同的分布外刺激来评分。
- 方法: 看视频时的双光子记录，公开基线模型，留出测试与分布外测试赛道。
- 论文: https://arxiv.org/abs/2305.19654 (arXiv preprint)

#### Inception loops discover what excites neurons most using deep predictive models — Edgar Y. Walker, Fabian H. Sinz, Erick Cobos, Taliah Muhammad, … Andreas S. Tolias (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 小鼠, 脑模型
- 核心想法: 先问模型这个神经元最想看什么，再把它给真实神经元看。
- 内容: “Inception loops”把记录和建模连成闭环：先用数千个小鼠 V1 神经元的数据训练深度网络，让它预测神经元对新自然图像的反应，再用它为每个神经元合成“最兴奋输入”（MEI）。这些 MEI 带有自然场景中常见的复杂特征，而不是 Gabor 样图案；回放给同一批神经元时，它们引起的反应显著强于对照刺激。
- 方法: 基于双光子记录的 CNN 反应模型、基于梯度的刺激合成，以及闭环在体验证。
- 注: 用数字孪生做计算机内实验的早期范例。没有可用的开放许可图片。
- 论文: https://doi.org/10.1038/s41593-019-0517-x (Nature Neuroscience 22, 2060–2065) doi:10.1038/s41593-019-0517-x
- 视频: https://www.youtube.com/watch?v=bennjYVhfHk

## 表征迁移

把一个系统的表征搬到另一个系统：模型到模型、大模型到小模型、脑到脑、人到人、物种到物种，以及迁移之后还剩多少。

### 模型拼接与相对表征

把不同网络的层拼接起来，寻找共享的潜空间。

#### Revisiting Model Stitching In the Foundation Model Era — Zheda Mai, Ke Zhang, Fu-En Wang, Zixiao Ken Wang, … Cheng-Hao Kuo (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型, 多模态模型
- 核心想法: 拼接从一种探针，变成了组合模型的实用配方。
- 内容: CLIP、DINOv2、SigLIP 2 这类异构视觉基础模型能拼接吗？用常规方法训练拼接层时会损失准确率，浅层拼接尤甚；但只要在目标模型的倒数第二层加一个简单的特征匹配损失，它们就能稳定地拼接，而在深层拼接点上，拼出来的模型甚至能超过任何一个原模型。作者据此提出 VFM Stitch Tree，让多模态大模型中的多个视觉模型共享前几层。
- 方法: 对拼接位置、拼接层类型、损失和任务做系统性实验；在倒数第二层做特征匹配。
- 论文: https://arxiv.org/abs/2603.12433 (CVPR 2026)

#### Plato's Key: The Shared Geometry of Language Models — Vivien Cheng, Jerry Liu, Stuart H. Sul, … Christopher Ré (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 一次旋转加一次缩放，就足以把一个事实从一个语言模型递给另一个。
- 内容: 如果语言模型趋向同一种表征，一个模型能否把另一个模型的隐藏状态当作自己的来用？Plato's Key 是一个闭式映射，只包含中心化、正交对齐和统一缩放。在八个家族的 12 个基础模型（15 亿至 270 亿参数）上，它迁移未见事实的准确率中位数达到模型内迁移的 72.5%，与岭回归和多层感知机相当；经由第三个模型传递时，仍有直接映射准确率的 97.9%。
- 方法: 在供体与受体的隐藏状态之间求闭式仿射对齐，并在推理时替换激活来检验。
- 注: 这是对柏拉图假说（huh-2024-platonic-representation）的功能性检验，可与 zeng-2026-lossless-but-meaningless 对照。只涉及事实回忆。论文采用 arXiv 默认许可，故不展示图片。
- 论文: https://arxiv.org/abs/2612.33762 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.33762

#### Synthetic Corpus Callosum: Generative Affine Relays Beyond Plato's Key and the Rank of the World Conjecture — Zida Liang, Wencai Ye, Wenjin Wu, Peng Jiang (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 一个矩阵，就能让一个模型的前半和另一个模型的后半一起思考。
- 内容: 用一个固定的仿射映射，把一个冻结语言模型的前几层接到另一个模型的后几层，拼成的混合体能自己流畅作答。它跨越不同模型家族、分词器和规模（最大 310 亿参数），在 30B 规模上 GSM8K 达到 82.2%。即使把映射压缩到只有 64 维（隐藏宽度的 2.5%），同一家族内的 GSM8K 仍有 58.6%。
- 方法: 先做因果式跨分词器对齐，再以完整的读取端模型输出为目标做蒸馏，只训练仿射映射。
- 注: 把本站收录的 Plato's Key 从单条事实扩展到自由生成。“世界的秩”只是作者提出的猜想。
- 论文: https://arxiv.org/abs/2612.47086 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.47086

#### Why does π0 forget to speak? Model stitching locates different captioning failures in π0 and π0.5 — Raahim Arbaz, Muhammad Ibrahim Khalid, Walid Khalid, … Irtaza Khalid (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 多模态模型, 机器人与身体
- 核心想法: 两个机器人都不说话了，原因却不同；换一换层，就知道声音丢在哪里。
- 内容: 把视觉语言模型改造成机器人控制器，常常会让它丢掉语言能力。作者把两个机器人模型的层拼回它们的母模型 PaliGemma，以此定位损失发生在哪里。π0 的问题在于图像 token 本身携带的可读物体信息变少了；π0.5 的网络中段仍能支持图像描述，问题出在输出头和提示方式上。
- 方法: 以母模型为固定读取器做功能对比，配合线性映射和探针，关键测试在 COCO 上预先注册。
- 注: 已被 UniReps 2026 研讨会接收。
- 论文: https://arxiv.org/abs/2612.47722 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.47722

#### Latent Space Translation via Inverse Relative Projection — Valentino Maiorca, Luca Moschella, Marco Fumero, Francesco Locatello, Emanuele Rodolà (2024)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型, 语言模型, 多模态模型
- 核心想法: 先进入共享的相对空间，再从另一个模型的坐标系里出来。
- 内容: 这项工作把实现潜空间通信的两条路线结合起来：映射到共享的相对空间，以及在空间之间直接翻译。做法是对保角的相对投影求逆。在解码器对尺度不变的假设下，相对空间成了中转站，从而能在任意预训练的文本与图像编码器及其分类器之间做零样本拼接，甚至跨越模态。
- 方法: 投影到锚点相对空间，再逆映射到目标空间；测试翻译准确率与跨模态拼接。
- 注: 没有可用的开放许可图片。
- 论文: https://arxiv.org/abs/2406.15057 (arXiv preprint)
- 视频: https://www.youtube.com/watch?v=yj--paX6ZT4

#### Git Re-Basin: Merging Models modulo Permutation Symmetries — Samuel K. Ainsworth, Jonathan Hayase, Siddhartha Srinivasa (2022)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 两个独立训练的网络，可能只是同一个网络把神经元换了个顺序。
- 内容: 网络的隐藏单元可以重新排列而不改变功能。Ainsworth 等人提出三种算法，把一个模型的单元重新排列，与参考模型对齐，之后两个模型就能在权重空间合并；他们首次展示了在 CIFAR-10 上独立训练的 ResNet 之间零势垒的线性模式连通，也讨论了“单一盆地”假设的反例。
- 方法: 用激活匹配、权重匹配和直通估计寻找排列；在对齐后的权重之间线性插值。
- 论文: https://arxiv.org/abs/2209.04836 (arXiv preprint)

#### Relative representations enable zero-shot latent space communication — Luca Moschella, Valentino Maiorca, Marco Fumero, Antonio Norelli, Francesco Locatello, Emanuele Rodolà (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型, 语言模型
- 核心想法: 用每个点与共享锚点的关系来描述它，不同模型就开始说同一种语言。
- 内容: 独立训练的网络对数据的嵌入各不相同，但编码之间的夹角却保持稳定。Moschella 等人因此用“与一组固定锚点样本的相似度”来表示每个样本，使潜空间对等距变换和缩放保持不变，无需额外训练，就能在图像、文本和图数据上实现零样本模型拼接。
- 方法: 以与锚点嵌入的余弦相似度作为表征；对编码器与解码器做零样本拼接。
- 注: ICLR 2023 论文，入选前 5% 的 notable 论文。
- 论文: https://arxiv.org/abs/2209.15430 (ICLR 2023)
- 页面: https://github.com/lucmos/relreps
- 代码: https://github.com/lucmos/relreps

#### Revisiting Model Stitching to Compare Neural Representations — Yamini Bansal, Preetum Nakkiran, Boaz Barak (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 把相似性定义为可替换性：一个网络的前半段能否驱动另一个网络的后半段？
- 内容: Bansal 等人把一个冻结网络的底层通过一个可训练层接到另一个冻结网络的上层，用这种“拼接模型”比较表征。结果显示：同一架构、训练方式截然不同（监督与自监督）的好网络可以无损拼接；用更多数据、更宽网络或更长训练学到的表征可以“插入”较弱的模型并提升其性能；SGD 得到的极小值之间存在“拼接连通性”。
- 方法: 冻结两个模型，在 A 的第 k 层与 B 的第 k+1 层之间训练 1×1 卷积或线性拼接层，测量准确率下降。
- 注: 揭示了 CKA 一类相似度分数看不到的东西。没有可用的开放许可图片。
- 论文: https://proceedings.neurips.cc/paper/2021/hash/01ded4259d101feb739b06c399e9cd9c-Abstract.html (NeurIPS 2021)

#### Understanding image representations by measuring their equivariance and equivalence — Karel Lenc, Andrea Vedaldi (2014)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 如果一个网络的某层能接到另一个网络上继续工作，它们就共享表征。
- 内容: Lenc 和 Vedaldi 提出一个问题：两种图像表征（例如两个训练方式不同的 CNN）是否捕获了相同的信息？他们在网络之间插入可训练的“拼接层”来做实证检验。同一套方法还度量了等变性与不变性，指出 CNN 在哪些层获得某些几何不变性。
- 方法: 在 CNN 层之间学习线性映射（拼接层），并为输入变换学习等变映射。
- 注: 模型拼接方法的源头（后发表于 CVPR 2015）。没有可用的开放许可图片。
- 论文: https://arxiv.org/abs/1411.5908 (arXiv preprint)

### 潜表示与缓存通信

模型之间通过隐藏状态和 KV 缓存而不是文字交流。

#### Latent Cache Flow: Model-to-Model Communication Without Text — Maximillian Rossi, Prajwal Raghunath, Eugene Wu (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 只发送对方模型还不知道的东西。
- 内容: Latent Cache Flow（LCF）对键和值联合翻译与压缩，把适配器缩小到 C2C 的约 4%，并只传递接收者尚不知道的新信息摘要，因此两个智能体不必共享同一上下文。剪枝后 13 MB 的适配器在共享上下文设置下胜过 956 MB 的 C2C；在上下文不同的情况下，LCF 的 F1 提高 7.5%、精确匹配提高 23%，速度是文本通信的 8.5 倍。
- 方法: 压缩的联合 KV 适配器，在智能体之间传递与位置无关的摘要。
- 论文: https://arxiv.org/abs/2605.22863 (arXiv preprint)

#### See What I See, Know What I Think: Dense Latent Communication Across Heterogeneous Agents — Siyi Chen, Xiaoyan Zhang, Meng Wu, Shaowen Xiang, … Qing Qu (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 当共享缓存携带的是接收方看不到的信息时，它才最重要。
- 内容: 这项研究考察一个智能体如何使用另一个智能体分享的内部状态，以及它是否看到了对方所观察的信息。受控的“自我通信”实验显示，当接收方缺少相应信息时，剪枝缓存造成的损害要大得多；据此设计的稠密跨模型缓存对齐，在 6 对有向 Qwen3 模型上以更少的估计计算量超过了文本通信的域内准确率，并能跨越多个独立观察、从 Mistral 向 Qwen 传递信息。
- 方法: 位置解耦与 KV 组变换，先做重建训练再做生成训练。
- 论文: https://arxiv.org/abs/2606.13594 (arXiv preprint)

#### KV Cache Translation across Heterogeneous Large Language Models — Jin-woo Lee, Minkyung Song, Junghyun Oh, Seunghoon Han, … Sungsu Lim (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 在不同模型家族之间，不同的 token 需要不同的“翻译”。
- 内容: Mixture-of-Translators（MoT）用多个翻译模块和逐 token 路由，把源模型的上下文 KV 缓存映射到目标模型的缓存空间，并用“上下文校正损失”让重放的目标轨迹贴近原生轨迹。在 Llama、Gemma 和 Qwen 之间，它的平均准确率为 57.6%、F1 为 0.42，分别恢复了目标模型原生表现的 95.0% 和 120.6%；论文还指出两种失败模式：过早注入导致误差传播，过晚注入则来不及校正。
- 方法: 按 token 路由的 KV 翻译器混合，配合上下文校正损失；分析注入深度。
- 注: 没有可用的开放许可图片。
- 论文: https://arxiv.org/abs/2607.28979 (arXiv preprint)

#### When Does Latent Communication Pay? A Causal Audit of Relayed KV Caches in Multi-Agent LLMs — Jiaming Cheng, Subhransu Das, Rajiv Ramnath (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 缓存带来大的效果，并不能证明真的传递了“想法”。
- 内容: 通过中继 KV 缓存协作的多智能体系统，常把收益归功于交换了“潜在思想”。这项审计把被中继的缓存换成错配样本的、清零的和矩匹配随机的缓存：当接收者需要发送者的私有信息时，真实缓存的效果达到上限（100%，而无关中继只有 23–25%）；当接收者不需要时，预注册实验显示差异在 2.8 分以内、可视为等价。在某个设置中，清零中继损失 14.7 分，而换成错配缓存只损失 0.4 分；各系统实际传递的内容从完整（LatentMAS）、部分（KVComm）到检测不到样本特异性传递（C2C 公开的投影器）不等。
- 方法: 在需要与不需要私有信息两种情况下，用错配、清零和随机缓存做对照；跨模型家族做 TOST 等价检验。
- 注: 没有可用的开放许可图片。
- 论文: https://arxiv.org/abs/2608.04893 (arXiv preprint)

#### Dual-Cache Latent Space Communication between Heterogeneous Language Models — Jiyao Liu, Qi Zhang, Yaoyi Jia, Ziwen Kan, Song Wang (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 让接收方在由双方共同构成的记忆里查找自己需要的东西。
- 内容: XKV 用可学习查询的注意力同时汇聚发送方和接收方的缓存，跨层混合成紧凑的联合记忆（用一个学习到的映射对齐不同深度），再让接收方的每个缓存位置按自身 KV 几何取回各自的残差。两个模型都保持冻结，可以在家族、深度、头数和分词器上都不同；在 45 个数据集–模型对设置中，XKV 宏平均得分最高，在每个数据集上都超过 LCF-X，在五个数据集中的四个上超过文本通信，且训练参数少 76%。
- 方法: 双缓存汇聚、带学习层映射的层 token 自注意力，以及逐位置门控残差解码。
- 论文: https://arxiv.org/abs/2608.20617 (arXiv preprint)

#### Prefill-Free Cross-Family KV Cache Transfer for Heterogeneous Multi-Agent LLMs — Vincent-Daniel Yun, Woosang Lim, Haneul Yoo, Sungjoo Yoo, … Sai Praneeth Karimireddy (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 交接的是上下文本身而不是文字，即使跨越模型家族。
- 内容: HeteroFold 把发送者的 KV 缓存交给另一家族的接收者，接收者无需重新读入上下文；它在两个模型都冻结的情况下处理分词、深度和 KV 表示上的差异。在 6 个迁移方向上，它在全部 4 个长上下文基准上取得最好的缓存迁移表现，在多智能体基准上与文本通信持平；在 32K 上下文下，Llama-3.1-8B → Ministral-3-14B 比原生预填充快 10.7 倍。
- 方法: 结构对齐、缓存映射和校准，以保持接收者的行为。
- 注: 没有可用的开放许可图片。
- 论文: https://arxiv.org/abs/2609.32259 (arXiv preprint)

#### Lossless but Meaningless: A Diagnostic for Latent Communication in Multi-Agent LLMs — Qinglin Zeng, Jusheng Zhang, Luozhang Xu, Jiangqi Huang, … Keze Wang (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 在智能体之间无损地传递激活，不等于传递了意义：接收方得用得上才算数。
- 内容: 有一类工作让语言模型智能体不用文字、而用潜在信号（KV 缓存、隐藏状态、嵌入、融合缓存）交流，并报告了速度和准确率的提升。作者提出“潜在通道效用”（LCU）诊断，把因果消融、可解码性和注意力利用三种探针放在一起，在四类通道、两个模型家族、七个任务上检验。无需训练的通道是惰性的：消融或打乱后准确率不变，内容解码出来是与问题无关的占位符，接收方也几乎不去注意它。只有经过训练的通道携带可解码的信息，而且很脆弱：效果在不同任务间正负翻转，从未超过直接用更强的那个模型，基线一旦允许思维链，增益就消失。
- 方法: “潜在通道效用”从可用信息的角度综合因果消融、可解码性和注意力利用三种探针，在对等配置下与文本通信和单智能体基线比较。
- 注: 预印本，2026 年 12 月 17 日发布；arXiv 备注称已被 AAAI 2027 接收。论文为 arXiv 默认许可，也没有找到项目页面，所以卡片没有图片。可与本领域中主张潜在通信的条目对照着读。
- 论文: https://arxiv.org/abs/2612.28783 (arXiv preprint (accepted at AAAI 2027))

#### Transferless Transfer Learning: Zero-Gradient Cross-Architecture Skill Compilation in Weight Space — Abdullah Al Musaddiq, S. M. Mahbub Uddin Ahmed (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 改动几个安静的神经元，就能把技能从一个模型抄到另一个。
- 内容: 把一个语言模型学会的分类技能，直接写进另一个不同架构模型的权重里，接收方不需要梯度，也不需要任务标签。改动只涉及 0.0015% 到 0.036% 的权重。主题分类迁移得很好：GPT-2 在 AG-News 上达到 85.5%，与调优后的 LoRA 相当；情感和情绪任务的提升则主要来自消除标签偏差。
- 方法: 用隐藏状态之间的线性映射翻译供体的分类器，再写入几乎静默的单元，并加上门控。
- 注: 作者报告了两处失败：门控对提示的改写很敏感；这种编辑也无法修复自由生成。
- 论文: https://arxiv.org/abs/2612.47920 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.47920

#### Understanding Hidden-State Structure for Latent Communication in Multi-Agent LLMs — Weibo Li, Xiyang Hu (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 读了同样的内容，智能体的想法就会趋同；所谓私有的想法，也未必私有。
- 内容: 语言模型智能体互相传递隐藏状态时，常见做法是把状态分成共享和私有两部分。这项研究让三个同模型的智能体做两套数学基准题，发现读到彼此的答案会让它们的状态靠拢，即使答案本来就一致。被标为“私有”的特征对三个智能体的影响几乎相同，所以光有这个标签，并不能说明某个特征属于某个智能体。
- 方法: 配对比较读到自己的、一个共享的或全部答案之后的末层状态；并用合成数据检验稀疏字典。
- 注: 这是对潜空间通信方法的检验，不是新方法。
- 论文: https://arxiv.org/abs/2612.49102 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.49102

#### Cache-to-Cache: Direct Semantic Communication Between Large Language Models — Tianyu Fu, Zihan Min, Hanling Zhang, Jichao Yan, … Yu Wang (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 模型之间可以跳过文字，直接交接“工作记忆”。
- 内容: Cache-to-Cache（C2C）让一个大模型不用写出文字就把意义传给另一个：一个神经网络把源模型的 KV 缓存投影并融合到目标模型的缓存中，可学习的门控决定哪些目标层受益。C2C 的平均准确率比单个模型高 6.4–14.2%，比文本通信高约 3.1–5.4%，平均延迟快 2.5 倍。
- 方法: 在共享输入上，于源与目标 KV 缓存之间学习投影器和门控融合。
- 注: ICLR 2026。后来的因果审计（cheng-2026-latent-audit）在其测试中没有发现 C2C 公开投影器传递了针对具体样本的信息。
- 论文: https://arxiv.org/abs/2510.03215 (ICLR 2026)
- 页面: https://fuvty.github.io/C2C_Project_Page/

#### Latent Collaboration in Multi-Agent Systems — Jiaru Zou, Ruizhong Qiu, Gaotang Li, Xiyuan Yang, … et al. (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 从不开口、只分享想法的智能体。
- 内容: LatentMAS 是一个无需训练的框架：各个大模型智能体用最后一层隐藏嵌入而不是文字来“思考”，并通过共享的潜在工作记忆把各自的内部表征直接传下去，无需重新编码。在数学、科学、常识和代码共 9 个基准上，它优于单智能体和基于文本的多智能体系统，准确率最高提升 14.6%，输出 token 减少 70.8–83.7%，端到端推理快 4–4.3 倍。
- 方法: 自回归生成潜在思想，并在智能体之间共享潜在工作记忆。
- 注: ICML 2026 Spotlight。因果审计（cheng-2026-latent-audit）发现它的原生中继确实传递了样本特异的信息。
- 论文: https://arxiv.org/abs/2511.20639 (ICML 2026)
- 代码: https://github.com/Gen-Verse/LatentMAS

#### DroidSpeak: KV Cache Sharing for Cross-LLM Communication and Multi-LLM Serving — Yuhan Liu, Yuyang Huang, Jiayi Yao, Shaoting Feng, … Esha Choukse (2024)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 从同一基座微调出的“兄弟模型”，大部分记忆可以共享。
- 内容: DroidSpeak 让一个大模型复用另一个同架构大模型生成的前缀 KV 缓存，适用于多个微调变体协同工作的智能体系统。在分析了共享何时会损害质量之后，它只重算少数几层、复用其余各层，实现最高 4 倍吞吐量和约 3.1 倍的预填充加速，F1、Rouge-L 和代码相似度几乎没有损失。
- 方法: 逐层分析跨模型 KV 复用的敏感性；选择性重算并与缓存加载流水化。
- 注: 为更大跨度的跨家族桥接提供同架构基线；另有一版以不同标题发表于 NSDI 2026。
- 论文: https://arxiv.org/abs/2411.02820 (arXiv preprint)

### 大模型到小模型

把大模型的工作交给小模型：蒸馏、弱到强，以及缓存交接。

#### Cross-Model KV Cache Transfer in LLM Families: A Closed-Form Linear Mapping for Prefill Reuse — Taekyung Heo, Rasoul Shafipour, Ritchie Zhao, Maximilian Golub, … Bita Darvish Rouhani (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 同一家族不同规模的模型之间，缓存大多只差一个线性翻译。
- 内容: 当系统在同一家族不同大小的模型之间切换时，接收模型可以直接复用源模型的 KV 缓存，而不必重新读入提示。研究发现，匹配模型对之间的 KV 缓存大体是线性相关的（Qwen3 14B → 32B 中，单个源层能解释目标键 56% 的方差，多层时达 79%）。用 500 条序列拟合的逐头闭式岭回归映射，在 6 对模型中有 4 对保留了 73–98% 的原生准确率，另 2 对明显退化；对失败的模型对，非线性 MLP 最多把 HellaSwag 保留率提高 37 个百分点。
- 方法: 挑选最具预测力的 k 个源层，去掉键上的 RoPE，再逐头拟合闭式岭回归。
- 论文: https://arxiv.org/abs/2608.03893 (arXiv preprint)

#### A Universal Context-Reuse Layer for Cross-Model KV Sharing — Yi Li, Dongming Jiang, Yi Zhao, Bingzhe Li (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 把上下文变成可携带的对象：一个模型读过，另一个模型直接继承。
- 内容: 这篇论文把一个模型的 KV 状态翻译成另一个模型可以直接使用的形式，即使两者在规模、架构、分词器和家族上都不同。Qwen2.5-7B → Qwen2.5-1.5B 把 LongBench2 准确率从 27.59% 提高到 34.48%；在跨家族的 Llama3.1-70B → Qwen2.5-7B 交接中，准确率为 44.0%（原生 Qwen2.5-7B 为 45.7%），实测延迟从 899 毫秒降到 138 毫秒。
- 方法: 在源模型与目标模型之间学习 KV 翻译，覆盖同家族与跨家族；评估准确率、困惑度与延迟。
- 论文: https://arxiv.org/abs/2608.30963 (arXiv preprint)

#### BridgeKV: Large-Model Prefill and Small-Model Decoding for LLM Inference via KV Cache Translation — Payman Behnam, Debopam Sanyal, Pranav Ponnusamy, Kusum Meda Ravi, … Alexey Tumanov (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 让大模型理解提示，让小模型写出答案。
- 内容: BridgeKV 让大模型承担计算密集的预填充，同家族的小模型负责解码，中间用一个轻量的 KV 拼接模块把大模型的提示缓存翻译成小模型的缓存格式。在 6 对模型、5 个数据集上，它在全部 30 个设置中都超过参数量相同的微调小模型，最多弥合 80% 的质量差距；在一块 A40 GPU 上，Llama-3.1-8B → Llama-3.2-1B 的请求速度比单用大模型快 3.0 倍。
- 方法: 两个模型都冻结；学习层间混合以及键、值各自的非线性映射，以缓存对齐和下一 token 一致为目标训练，可选 LoRA 阶段。
- 注: 70B → 1B 的加速（最高 33.86 倍）来自服务仿真，而非实测。没有可用的开放许可图片。
- 论文: https://arxiv.org/abs/2611.11761 (arXiv preprint)

#### Latent Bridge: Asking for Help Without Words — Qichao Wang, Tingyu Qu, Pengcheng Wu, Yiran Zhong, … Steven Hoi (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 大模型读，小模型写，它们之间用激活交流。
- 内容: POND（只预填充、不解码）让冻结的大模型只负责读入提示，所有生成都交给小模型：一个可训练的“桥”把大模型的隐藏状态映射为小模型额外的注意力键和值，还可以让大模型定期复读小模型已写的部分。在推理和代码基准上，来自不同模型家族的发送者都提升了接收者；对 Qwen 接收者而言，GLM-5.3 带来的提升与 Qwen3.8-Max 相当。只在数学和代码上训练的桥，也能直接迁移到通识任务。
- 方法: 冻结的发送者做预填充，学习从最后一层隐藏状态到接收者 KV 条目的桥，并联合微调小型 Qwen 接收者。
- 注: DNT 认为这就是 Amber 描述的那篇（“大模型 translate 到小模型”）；按 DNT 的阅读，接收者是 Qwen3.5-4B，只恢复了大模型优势的一部分。没有可用的开放许可图片。
- 论文: https://arxiv.org/abs/2611.21301 (arXiv preprint)

#### Weak-to-Strong Generalization: Eliciting Strong Capabilities With Weak Supervision — Collin Burns, Pavel Izmailov, Jan Hendrik Kirchner, Bowen Baker, … et al. (2023)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 反方向：小模型能否教大模型，而不把它拉低到自己的水平？
- 内容: OpenAI 超级对齐团队研究：弱模型的监督能否激发强得多的模型的全部能力？他们在 NLP、国际象棋和奖励建模任务上使用 GPT-4 系列模型。用弱标签微调的强模型稳定地超过了它的“老师”，但朴素微调无法恢复全部能力；在 GPT-2 级别的监督加上辅助置信度损失后，GPT-4 在 NLP 任务上恢复到接近 GPT-3.5 的水平。
- 方法: 用较弱模型生成的标签微调强预训练模型，衡量恢复了多少性能差距。
- 论文: https://arxiv.org/abs/2312.09390 (arXiv preprint)
- 页面: https://openai.com/index/weak-to-strong-generalization/

#### Distilling the Knowledge in a Neural Network — Geoffrey Hinton, Oriol Vinyals, Jeff Dean (2015)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型, 语音与音频模型
- 核心想法: 大模型的“差一点就对了”也是知识，把它教给小模型。
- 内容: 知识蒸馏把一个笨重模型或模型集成所掌握的知识压缩进一个更便于部署的单一模型，方法是让小模型学习大模型“软化”后的输出。Hinton、Vinyals 和 Dean 在 MNIST 上得到出人意料的结果，并显著改进了一个被大量使用的商用系统的声学模型；他们还提出由专家模型组成、专门区分易混类别的集成。
- 方法: 让学生模型拟合教师模型经温度软化后的输出分布。
- 注: NIPS 2014 深度学习研讨会论文。蒸馏通过输出而不是内部表征来迁移行为。没有可用的开放许可图片。
- 论文: https://arxiv.org/abs/1503.02531 (NIPS 2014 Deep Learning Workshop)
- 视频: https://www.youtube.com/watch?v=asZoedN31VE

### 跨模型共享特征

普遍特征、可迁移的引导向量与跨模型映射。

#### Cross-Architecture Steering Transfer in Language Models: A Systematic Empirical Study — Ayushi Agarwal (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 共享的几何结构，要到一定规模以上才能拿来“驾驶”别的模型。
- 内容: 作者为 5 个开源模型（0.8B–8B，两个架构谱系）在 15 个语义领域各训练一个 SAE，并在全部 20 个有向模型对之间检验对齐。在 1.7B 参数及以上，47–49% 的跨模型特征对通过验证，跨模型引导向量的胜率为 71.0%，略高于同模型原生向量的 68.0%；低于 0.8B 时对齐急剧下降，提示存在规模阈值。
- 方法: 逐模型训练 SAE，用 Procrustes 对齐，比较跨模型引导的胜率。
- 注: 单作者预印本，只有 5 个模型；1.7B 阈值应视为探索性结论。
- 论文: https://arxiv.org/abs/2608.05164 (arXiv preprint)

#### Universal Sparse Autoencoders: Interpretable Cross-Model Concept Alignment — Harrish Thasarathan, Julian Forsyth, Thomas Fel, Matthew Kowal, Konstantinos G. Derpanis (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 一本概念字典，所有模型都能用它来书写。
- 内容: 通用稀疏自编码器（USAE）是一个过完备的 SAE，可以吃进多个预训练模型中任意一个的激活，并解码出其他任意模型的激活，因此它的字典捕获的是跨任务、跨架构、跨数据集共享的概念。在视觉模型上，它找到了从颜色、纹理到部件、物体的连贯普遍概念，还能跨模型做协同的激活最大化。
- 方法: 训练一个共享 SAE，用任一模型的激活重建其他模型的激活；分析跨模型共同激活。
- 论文: https://proceedings.mlr.press/v267/thasarathan25a.html (ICML 2025 (PMLR 267))

#### Activation Space Interventions Can Be Transferred Between Large Language Models — Narmeen Oozeer, Dhruv Nathawani, Nirmalendu Prakash, Michael Lan, … et al. (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 先对齐小模型，再把修正搬到大模型上。
- 内容: 在模型共享的激活空间之间学习映射，就能把安全干预从一个模型搬到另一个：用于移除后门和拒绝有害提示的引导向量在 Llama、Qwen 和 Gemma 之间迁移后，能以可预期的方式改变输出，因此可以用小模型去对齐大模型。基座模型与微调模型之间的自编码器映射还能充当“轻量安全开关”。
- 方法: 在残差流之间学习自编码器与仿射映射；在后门与拒答任务上迁移引导向量。
- 论文: https://arxiv.org/abs/2503.04429 (ICML 2025)

#### Harnessing the Universal Geometry of Embeddings — Rishi Jha, Collin Zhang, Vitaly Shmatikov, John X. Morris (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 如果所有嵌入共享隐藏的几何结构，就能不用词典去翻译它们，攻击者也能。
- 内容: vec2vec 不需要任何配对数据、不需要访问编码器、也不需要预先给定的对应关系，就能把文本嵌入从一个向量空间翻译到另一个，途径是一个柏拉图表征假说所预言的那种通用潜表示。在架构、参数量和训练数据都不同的模型之间，翻译结果都达到很高的余弦相似度；只拿到嵌入向量的攻击者就能提取足以做文档分类和属性推断的信息。
- 方法: 在没有配对数据的情况下，把嵌入无监督地翻译进、翻译出一个共享的通用潜空间。
- 论文: https://arxiv.org/abs/2505.12540 (arXiv preprint)
- 代码: https://github.com/rjha18/vec2vec

#### Transferring Linear Features Across Language Models With Model Stitching — Alan Chen, Jack Merullo, Alessandro Stolfo, Ellie Pavlick (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 昂贵的可解释性工具先在小模型上训练，再搬到大模型上。
- 内容: 在不同规模语言模型的残差流之间学习仿射映射，就能低成本地迁移其中表示的特征。小模型和大模型学到的空间相似，因此把在小模型上训练的 SAE 迁移到大模型作为初始化，可让 SAE 训练成本降低 50%；迁移过去的探针和引导向量能恢复真实表现，但语义特征和结构特征的迁移效果明显不同。
- 方法: 在不同规模模型的残差流之间做仿射拼接；迁移 SAE 权重、探针和引导向量。
- 论文: https://arxiv.org/abs/2506.06609 (NeurIPS 2025) doi:10.52202/085713-1621

### 大脑之间与物种之间

在人、动物与物种之间转换神经编码，以及脑与脑之间的连接。

#### Building a Neuroscience Foundation Model Through Pretrained Multi-Modal World Models — Brainμ team, BrainToken consortium (BAAI) (2026)
- 类型: 模型 · 方式: 计算机内 · 系统: 人类, 猕猴, 小鼠, 脑模型
- 核心想法: 把各物种的脑信号都变成 token，让一个世界模型在它们之间翻译。
- 内容: Brainμ 把人类、猕猴和小鼠共 11 种模态的神经信号转换成离散 token，送入一个混合专家模型：新训练的物种专属脑专家与预训练的语言、视觉、音频、视频专家共用同一个下一 token 预测目标。项目页称它能在神经模态之间、以及在脑活动与感觉表征之间做任意方向的翻译，并报告神经模态越多样，性能提升越系统。
- 方法: 神经分词器、物种专属专家加预训练非神经专家，共享下一 token 预测。
- 注: 北京智源人工智能研究院的项目报告；未找到论文或独立验证，也未给出数据时长和模型规模。小鼠分词器已发布。
- 页面: https://baai-brain-inspired-group.github.io/Brainmu-webpage/
- 代码: https://github.com/BAAI-Brain-Inspired-Group/Brainmu

#### Translating functional brain activity between humans and monkeys — K. Braunlich, M. Duyck, S. Duffield, K. Behel, C. I. Baker, B. R. Conway (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 猕猴
- 核心想法: 用同样的电影，编出一本猴脑与人脑之间的词典。
- 内容: 作者用相同的电影、静态图像序列和任务，在猕猴和人类身上采集密集 fMRI，并开发了一种在时间和空间上对齐神经表征的多变量方法，在个体之间、物种之间翻译脑反应。结果显示视网膜拓扑视觉区的层级和全脑对应在两物种间大体保守，但猕猴的高级脑区与人类的较低级脑区共享更多信息（看电影时尤甚）；研究还找到了人类心理理论区和阅读区在猕猴脑中可能的前身。
- 方法: 两个物种使用匹配的自然刺激与任务 fMRI；对多变量反应做时间与空间对齐。
- 注: bioRxiv 预印本（CC 许可），此处未能提取图片。
- 论文: https://doi.org/10.64898/2026.10.01.755966 (bioRxiv) doi:10.64898/2026.10.01.755966

#### Latent Prediction Yields Cross-Subject Alignable Representations in Sensory-Evoked fMRI — Serwan Jassim, Victoria Bosch, Daniel Anthes, Elia Bruni, Tim Kietzmann (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 只用自身数据训练的大脑表征，最终落在可以跨人对齐的空间里。
- 内容: 作者只用 Natural Scenes Dataset 的 fMRI 数据为每位被试训练 JEPA 编码器，编码器从未见过刺激图像。所得嵌入在脑描述生成和图像重建上能与参数量大的监督流程竞争；为不同被试独立训练的编码器还能在没有图像、没有共享刺激的情况下完全无监督地对齐，之后为一个人训练的解码头无需微调即可用于另一个人，并保留大部分个体内表现。
- 方法: 在 NSD 上为每位被试做自监督 JEPA 训练，无监督跨被试对齐，再迁移描述生成与重建解码头。
- 论文: https://arxiv.org/abs/2610.40280 (arXiv preprint)

#### A foundation model of visual brain activity across modalities and species — Dongyang Li, Fan Ye, Liyuan Wang, Xiaoxuan Jia (2026)
- 类型: 模型 · 状态: 预印本 · 方式: 计算机内 · 系统: 人类, 猕猴, 小鼠, 脑模型
- 核心想法: 借助共享的视觉空间，从人的脑扫描读出猴子的神经元。
- 内容: NeuroPlato 把视觉刺激和神经记录对齐到同一个共享空间，在 440 万个人类与猕猴试次上从头预训练神经骨干网络，数据涵盖 EEG、MEG、fMRI、多单元活动和局部场电位。使用重复平均的嵌入时，它在 THINGS-EEG2 上从 200 张候选图中检索到正确图像的比例为 96.3%，在 THINGS-MEG 上为 81.2%；它还能用人类记录预测两只未参与训练的猕猴的神经元反应，而无需为目标动物拟合读出层。人类与猕猴的物体表征彼此对齐。
- 方法: 在五种记录方式、两个物种上做刺激–神经对比对齐；用电极描述和无标签目标数据做跨物种预测。
- 注: DNT 读过全文：经校准后，对猕猴的预测达到 47.5–51.2% 的噪声归一化相关，而仅用图像的模型为 64.8–68.2%。小鼠结果来自较早的适配版本。
- 论文: https://arxiv.org/abs/2612.24909 (arXiv preprint)
- 页面: https://neuroplato.github.io

#### Inter-individual and inter-site neural code conversion without shared stimuli — Haibao Wang, Jun Kai Ho, Fan L. Cheng, Shuntaro C. Aoki, … Yukiyasu Kamitani (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 通过两个大脑所表征的内容、而不是两人看过的东西，把一个人的大脑“翻译”成另一个人的。
- 内容: 人与人之间的功能对齐通常要求两人看过相同的刺激。这种神经编码转换方法改为优化转换参数，使转换后的脑活动所表征的内容与原始活动一致，并以深度网络的层级特征作为共享的内容空间。其转换准确率与使用共享刺激的方法相当；把转换后的活动交给目标被试预先训练好的解码器，得到的图像重建可与个体内解码相媲美，即使跨不同扫描地点、训练样本有限也是如此。
- 方法: 在深度网络特征空间用内容表征损失训练转换器；用目标被试的解码器做解码与图像重建来评估。
- 注: Kamitani 实验室。作者把它视为脑–脑通信的基础。
- 论文: https://doi.org/10.1038/s43588-025-00826-5 (Nature Computational Science 5, 534–546) doi:10.1038/s43588-025-00826-5

#### Preserved neural dynamics across animals performing similar behaviour — Mostafa Safaie, Joanna C. Chang, Junchol Park, Lee E. Miller, … Juan A. Gallego (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 猕猴, 小鼠
- 核心想法: 你的运动皮层和我的可能跑着同样的动力学，所以解码器可以在我们之间迁移。
- 内容: 对猴子和小鼠运动皮层的记录显示，同一物种的不同个体在完成相似行为时，其潜在神经动力学惊人地一致，即使只是在计划动作、尚未真正运动时也是如此。这种共享的动力学让研究者能跨个体解码计划中的和正在进行的运动，也延伸到背侧纹状体；神经网络模型表明，行为相似是这种保持的必要而非充分条件。
- 方法: 提取运动皮层和纹状体群体的潜在动力学并跨动物对齐；跨个体解码；神经网络建模。
- 论文: https://doi.org/10.1038/s41586-023-06714-0 (Nature 623, 765–771) doi:10.1038/s41586-023-06714-0

#### Hyperalignment: Modeling shared information encoded in idiosyncratic cortical topographies — James V. Haxby, J. Swaroop Guntupalli, Samuel A. Nastase, Ma Feilong (2020)
- 类型: 综述与观点 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 大脑之间共享的是信息，而不是承载信息的那张地图。
- 内容: 这篇观点文章阐述了超对齐背后的框架：不同大脑共享的信息编码在各人特有的精细功能拓扑中，所以不应对齐解剖结构，而是用每个人的变换矩阵，把反应模式和连接模式投影到一个公共的高维信息空间，同时保持模式之间两两差异的几何结构。作者认为，跨脑保持不变的是信息内容，而不是承载内容的局部特征属性。
- 方法: 回顾基于反应和基于连接的超对齐，以及公共模型框架。
- 论文: https://doi.org/10.7554/eLife.56601 (eLife 9, e56601) doi:10.7554/eLife.56601

#### BrainNet: A Multi-Person Brain-to-Brain Interface for Direct Collaboration Between Brains — Linxing Jiang, Andrea Stocco, Darby M. Losey, Justin A. Abernethy, Chantel S. Prat, Rajesh P. N. Rao (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 一个由大脑组成的社交网络，信道容量可以测量。
- 内容: BrainNet 用 EEG 读取、TMS 写入把三个人连接起来：两名“发送者”决定是否旋转一个类似俄罗斯方块游戏中的方块，他们的决定通过枕叶磁刺激传给看不到屏幕的“接收者”，接收者再通过 EEG 接口执行操作。5 个三人组的平均准确率为 0.813；当向其中一名发送者的信号注入噪声时，接收者仅凭传入大脑的信息就学会了分辨哪位发送者更可靠。
- 方法: 实时 EEG 解码发送者的决定，用枕叶 TMS 把决定传给接收者，并计算参与者之间的互信息。
- 注: 每次传输只承载一个二元决定（转或不转）。
- 论文: https://doi.org/10.1038/s41598-019-41895-7 (Scientific Reports 9, 6115) doi:10.1038/s41598-019-41895-7

#### Human Mind Control of Rat Cyborg's Continuous Locomotion with Wireless Brain-to-Brain Interface — Shaomin Zhang, Sheng Yuan, Lipeng Huang, Xiaoxiang Zheng, … Gang Pan (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类, 大鼠
- 核心想法: 人的一个念头，被解码后再编码成大鼠路线上的一次转弯。
- 内容: 这项研究搭建了一条从人脑到植入微电极大鼠的脑–脑接口：把基于 EEG 的运动想象和无线脑刺激结合起来，解码出的想象被转换成控制指令发送给“大鼠赛博格”。人类凭意念就能引导大鼠顺利穿过复杂迷宫。
- 方法: 在人身上解码 EEG 运动想象，经控制模型转换，再对大鼠做无线微刺激。
- 注: 人一侧为非侵入式，大鼠一侧为侵入式。属于任务层面的控制，而非表征迁移。
- 论文: https://doi.org/10.1038/s41598-018-36885-0 (Scientific Reports 9, 1321) doi:10.1038/s41598-018-36885-0

#### A Brain-to-Brain Interface for Real-Time Sharing of Sensorimotor Information — Miguel Pais-Vieira, Mikhail Lebedev, Carolina Kunicki, Jing Wang, Miguel A. L. Nicolelis (2013)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 大鼠
- 核心想法: 第一条从一只动物的皮层直通另一只动物皮层的线路。
- 内容: 一只“编码”大鼠在两种触觉或视觉刺激之间做选择，同时它的皮层活动样本通过皮层内微刺激传到另一只“解码”大鼠的对应皮层区。解码大鼠仅凭来自编码大鼠大脑的信息，就学会了做出相似的行为选择。
- 方法: 记录编码大鼠的皮层活动，对解码大鼠做皮层内微刺激，完成二选一任务。
- 注: 传递的是任务层面的二元信号，而不是丰富的表征。
- 论文: https://doi.org/10.1038/srep01319 (Scientific Reports 3, 1319) doi:10.1038/srep01319

#### A Common, High-Dimensional Model of the Representational Space in Human Ventral Temporal Cortex — James V. Haxby, J. Swaroop Guntupalli, Andrew C. Connolly, Yaroslav O. Halchenko, … Peter J. Ramadge (2011)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 不同的大脑，只要旋转得当，就落在同一个表征空间里。
- 内容: 超对齐（hyperalignment）把每个人的 fMRI 体素模式映射到一个公共模型空间，其维度是不同个体共有的反应调谐函数。在看电影的数据上拟合后，它找到了 35 个共同的反应调谐函数；在公共空间中做跨被试分类，效果远超解剖对齐，并与被试内分类相当。
- 方法: 把看电影时测得的反应模式向量超对齐到公共模型空间；在两个类别知觉实验上做跨被试分类。
- 注: 多数跨人功能对齐方法背后的经典方法。没有可用的开放许可图片。
- 论文: https://doi.org/10.1016/j.neuron.2011.08.026 (Neuron 72(2), 404–416) doi:10.1016/j.neuron.2011.08.026
- 视频: https://www.youtube.com/watch?v=HEEpEHnyn38

## 脑解码

读出大脑看到、听到、想象、梦见、感受与打算的内容：图像与视频重建、语言与音乐解码、心像与错觉、情绪、疼痛、记忆、注意与意识。

### 视觉：图像与视频

从 fMRI、MEG 或 EEG 重建一个人正在看的画面。

#### Brain Perception Decoder: Reconstructing Long-Form Videos, Sounds and Language from fMRI — Marlène Careil, Joséphine Raugel, Hubert Banville, Simon Dahan, … Jean-Rémi King (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 脑模型, 多模态模型
- 核心想法: 一个解码器把半分钟的脑扫描变成电影片段的粗略“翻拍”：画面、声音和对白一起出来。
- 内容: Meta FAIR 的 Brain Perception Decoder 可以从被试观看整部电影时记录的、最长 30 秒的 fMRI 中，同时重建连续的视频、声音和语言。作者承认在像素、波形和词语层面并不精确，但常常能还原场景的大意，并在几乎所有指标上超过现有解码器。公开演示展示的是四名被试的预先计算结果。
- 方法: 在自然观影 fMRI 上微调 Meta 的 Universal Brain Model，再用解码出的特征驱动视频、音频和文本生成模型。
- 注: Meta 于 2026 年 12 月 10 日发布的手稿，尚未同行评审，代码将在接收后公开。演示为预先计算结果，并非实时解码；画面中的许多细节来自生成模型。
- 论文: https://github.com/facebookresearch/brain-perception-decoder/blob/main/paper/brain_perception_decoder.pdf (Meta FAIR manuscript (preprint))
- 页面: https://aidemos.atmeta.com/brain-perception-decoder/
- 演示: https://aidemos.atmeta.com/brain-perception-decoder/
- 代码: https://github.com/facebookresearch/brain-perception-decoder

#### Does the Video Come from the Brain? Evaluating and Preserving Brain Information in Brain-to-Video Reconstruction — Erfan Baghaei Potraghloo, Parsa Razmara, Saeid Shokoufa, … Massoud Pedram (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 面对每一段“读心”视频都该问：如果根本没有大脑，得分会是多少？
- 内容: “从大脑重建”的视频，有多少真的来自大脑？作者发现，对每个测试都返回同一段训练视频，就能追平或超过他们查到的所有已发表的视频二选一得分，因为通行评测协议下的随机水平是 0.75，而不是 0.5。两个解码器携带的识别信息只有同一 fMRI 线性读出的 26%–29%；已发布的六个 CineSync 检查点中，有四个测不出脑信号带来的增益。
- 方法: 用无脑信号基线、时间平移检验和以比特计的信息下界，评估 CC2017 与 CineBrain 数据集上已发布的输出。
- 注: 批评的是评测方法，并不说明 fMRI 中没有这些信息：线性读出就能找到。
- 论文: https://arxiv.org/abs/2612.34589 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.34589

#### Spurious reconstruction from brain activity — Ken Shirakawa, Yoshihiro Nagano, Misato Tanaka, Shuntaro C. Aoki, … Yukiyasu Kamitani (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 漂亮的重建，可能只是猜对了类别再加上一个自信的生成器。
- 内容: 这项案例研究考察了在 Natural Scenes Dataset 上训练、以文本引导的重建方法，发现它们在另一套数据上重建效果很差。训练集和测试集图像语义聚集、相互重叠，会导致“输出维度坍缩”。作者认为，这些重建之所以显得逼真，是因为先被归入训练过的类别，再由扩散模型“幻觉”补全，而不是真正的视觉重建。
- 方法: 在独立数据集上重新测试已发表的 NSD 方法，用 UMAP 分析特征多样性，并模拟输出维度坍缩。
- 注: 阅读 Takagi 2023、MindEye 和 Brain-Diffuser 时最应对照的批评。
- 论文: https://doi.org/10.1016/j.neunet.2025.107515 (Neural Networks) doi:10.1016/j.neunet.2025.107515

#### Brain decoding: toward real-time reconstruction of visual perception — Yohann Benchetrit, Hubert Banville, Jean-Rémi King (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 用 MEG 的快速信号换掉 fMRI 清晰但缓慢的画面，逐毫秒地观察知觉展开。
- 内容: 由于 fMRI 的采样率只有约 0.5 Hz，作者转向采样率约 5,000 Hz 的 MEG，训练了一个结合对比与回归目标的解码器，把预训练图像嵌入、MEG 模块和预训练图像生成器连在一起。与经典线性解码器相比，图像检索提升了 7 倍；晚期脑反应最适合用 DINOv2 特征解码，MEG 主要恢复的是高层而非低层特征。
- 方法: 训练对比加回归的 MEG 模块，对齐预训练图像嵌入（CLIP、DINOv2 等），再用预训练图像生成器生成图像。
- 注: 没有可用的开放许可图片，arXiv 版本为 arXiv 非独占许可。
- 论文: https://arxiv.org/abs/2310.19812 (ICLR 2024)
- 视频: https://www.youtube.com/watch?v=K2bFXRPj75k
- 页面: https://ai.meta.com/blog/brain-ai-image-decoding-meg-magnetoencephalography/

#### Visual Decoding and Reconstruction via EEG Embeddings with Guided Diffusion — Dongyang Li, Chen Wei, Shiying Li, Jiachen Zou, Haoyang Qin, Quanying Liu (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 不靠扫描仪，用便宜的脑电帽重建图像。
- 内容: 名为 Adaptive Thinking Mapper 的 EEG 编码器把脑电投射到 CLIP 嵌入空间；随后两阶段流程用扩散先验细化嵌入，再加上从 EEG 解码出的模糊图像与文字描述，一起输入预训练扩散模型，实现零样本图像重建。该框架也用于 MEG，并按时间窗和脑区做了分析。
- 方法: 训练 EEG 到 CLIP 的对比编码器，结合扩散先验、低层模糊图解码与文字引导，输入预训练扩散模型。
- 注: 会议信息来自作者代码库（已被 NeurIPS 2024 接收）。EEG 重建主要恢复类别层面的内容。
- 论文: https://arxiv.org/abs/2403.07721 (NeurIPS 2024)
- 代码: https://github.com/ncclab-sustech/EEG_Image_decode

#### MindEye2: Shared-Subject Models Enable fMRI-To-Image With 1 Hour of Data — Paul S. Scotti, Mihir Tripathy, Cesar Kadir Torrico Villanueva, Reese Kneeland, … Tanishq Mathew Abraham (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 多模态模型
- 核心想法: 有别人的大脑做预训练，一次扫描就够了。
- 内容: MindEye2 先在 7 名被试上预训练，再用新被试仅 1 小时的 fMRI 微调。每个人的脑数据先被线性对齐到一个共享被试空间，再经共享的非线性映射进入 CLIP 空间，最后由微调过的 Stable Diffusion XL 把 CLIP 潜变量变成图像。
- 方法: 被试特定的线性适配器映射到共享潜空间，再由共享 MLP 映射到 CLIP，并微调 SDXL unCLIP 接受 CLIP 潜变量。
- 论文: https://proceedings.mlr.press/v235/scotti24a.html (ICML 2024 (PMLR 235))
- 页面: https://medarc-ai.github.io/mindeye2/
- 代码: https://github.com/MedARC-AI/MindEyeV2

#### NeuroClips: Towards High-fidelity and Smooth fMRI-to-Video Reconstruction — Zixuan Gong, Guangyin Bao, Qi Zhang, Zhongwei Wan, … Shoujin Wang (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 关键帧管意义，运动流管流畅：fMRI 到视频的重建开始“能看”了。
- 内容: NeuroClips 用两条支路从 fMRI 解码视频：语义重建器恢复关键帧，感知重建器捕捉低层运动以保证流畅，两者一起注入预训练的文生视频扩散模型。在公开的 fMRI 视频数据集上，它能重建最长 6 秒、每秒 8 帧的流畅视频，论文报告 SSIM 提高 128%，时空指标提高 81%。
- 方法: 从 fMRI 解码关键帧与低层感知流，再作为条件输入预训练文生视频扩散模型。
- 论文: https://arxiv.org/abs/2410.19452 (NeurIPS 2024 (oral))
- 代码: https://github.com/gongzix/NeuroClips

#### Seeing Beyond the Brain: Conditional Diffusion Model with Sparse Masked Modeling for Vision Decoding — Zijiao Chen, Jiaxin Qing, Tiange Xiang, Wan Lin Yue, Juan Helen Zhou (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 像语言模型预训练文本那样先预训练脑数据，再让扩散模型来画。
- 内容: MinD-Vis 先用稀疏掩码建模对 fMRI 做自监督表征学习，再用它作为条件驱动潜在扩散模型，只需少量配对样本就能重建所见图像。论文报告在 100 类语义分类上比此前最佳提高 66%，在生成质量（FID）上提高 41%。
- 方法: 在大量无标注 fMRI 上训练掩码自编码器，再用配对数据微调双重条件的潜在扩散模型。
- 论文: https://arxiv.org/abs/2211.06956 (CVPR 2023)
- 页面: https://mind-vis.github.io/

#### High-Resolution Image Reconstruction With Latent Diffusion Models From Human Brain Activity — Yu Takagi, Shinji Nishimoto (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 把脑活动直接接到 Stable Diffusion 的潜变量和文本条件接口上。
- 内容: Takagi 与 Nishimoto 把 Natural Scenes Dataset 中的 fMRI 线性映射到 Stable Diffusion 的图像潜变量和文本条件输入上，无需训练或微调复杂的生成模型，就能重建高分辨率图像。他们还把扩散模型的各个部件（潜变量、条件输入、U-Net 各阶段）与不同脑区联系起来。
- 方法: 从早期和高级视觉皮层 fMRI 线性映射到 LDM 的潜变量 z 与文本嵌入 c，再由预训练模型生成图像。
- 注: Shirakawa 等（2025）认为，在 NSD 上基于文本引导的重建，部分来自类别分类和扩散模型的“幻觉”。
- 论文: https://openaccess.thecvf.com/content/CVPR2023/html/Takagi_High-Resolution_Image_Reconstruction_With_Latent_Diffusion_Models_From_Human_Brain_CVPR_2023_paper.html (CVPR 2023) doi:10.1101/2022.11.18.517004
- 页面: https://sites.google.com/view/stablediffusion-with-brain
- 代码: https://github.com/yu-takagi/StableDiffusionReconstruction

#### Cinematic Mindscapes: High-quality Video Reconstruction from Brain Activity — Zijiao Chen, Jiaxin Qing, Juan Helen Zhou (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 从静态图片走向动态画面：把 fMRI 解码成短视频。
- 内容: Mind-Video 通过掩码脑建模和多模态对比学习，从连续 fMRI 中学习时空信息，再与加入时间膨胀的 Stable Diffusion 联合训练，生成任意帧率的视频。论文报告语义分类平均准确率 85%，SSIM 为 0.19，比此前最好结果高 45%。
- 方法: 掩码脑建模预训练、时空注意力、与 CLIP 的对比对齐，以及做了时间膨胀的 Stable Diffusion。
- 论文: https://proceedings.neurips.cc/paper_files/paper/2023/hash/4e5e0daf4b05d8bfc6377f33fd53a8f4-Abstract-Conference.html (NeurIPS 2023)
- 页面: https://www.mind-video.com/

#### Reconstructing the Mind's Eye: fMRI-to-Image with Contrastive Learning and Diffusion Priors — Paul S. Scotti, Atmadeep Banerjee, Jimmie Goode, Stepan Shabalin, … Tanishq Mathew Abraham (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 多模态模型
- 核心想法: 把脑活动变成 CLIP 向量，准到能在数十亿张图里找到原图。
- 内容: MindEye 用两个子模块把 fMRI 映射到 CLIP 图像空间：一个用对比学习做检索，一个用扩散先验做重建。它能在高度相似的候选图中找出被试真正看过的那一张，即使在 LAION-5B 这样的大库中也可以；再加一步 img2img 可以保留更多低层细节。
- 方法: 在 Natural Scenes Dataset 上训练带对比学习头和扩散先验头的 MLP 主干，再用 Versatile Diffusion 生成图像。
- 论文: https://arxiv.org/abs/2305.18274 (NeurIPS 2023)
- 页面: https://medarc-ai.github.io/mindeye/
- 代码: https://github.com/MedARC-AI/fMRI-reconstruction-NSD

#### Natural scene reconstruction from fMRI signals using generative latent diffusion — Furkan Ozcelik, Rufin VanRullen (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 先画布局，再填意义：两个生成器分工完成“看见”。
- 内容: Brain-Diffuser 分两步重建复杂场景：先用极深 VAE 从 fMRI 恢复布局和低层属性，再以预测出的文本和视觉特征为条件，用 Versatile Diffusion 生成最终图像。它在 Natural Scenes Dataset 上超过此前模型；用单个脑区的合成 fMRI 输入，还能生成该区“最偏好”的场景。
- 方法: 用岭回归把 fMRI 映射到 VDVAE 潜变量以及 CLIP 文本和视觉特征，再用 Versatile Diffusion 做图生图。
- 论文: https://doi.org/10.1038/s41598-023-42891-8 (Scientific Reports) doi:10.1038/s41598-023-42891-8
- 代码: https://github.com/ozcelikfu/brain-diffuser

#### Deep image reconstruction from human brain activity — Guohua Shen, Tomoyasu Horikawa, Kei Majima, Yukiyasu Kamitani (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 不断修改一张图，直到深度网络对它的“看法”和大脑一致。
- 内容: 方法不断调整图像像素，使其在预训练深度网络多个层上的特征与从 fMRI 解码出的特征一致，并用一个深度生成网络作为自然图像先验。模型只用自然图像训练，却也能重建人工几何图形；用于心理想象时，还能给出被试所想内容的粗略重建。
- 方法: 从视觉皮层 fMRI 解码 VGG 多层特征，再在生成器先验约束下优化图像去匹配这些特征。
- 论文: https://doi.org/10.1371/journal.pcbi.1006633 (PLOS Computational Biology) doi:10.1371/journal.pcbi.1006633
- 代码: https://github.com/KamitaniLab/DeepImageReconstruction

#### Reconstructing visual experiences from brain activity evoked by natural movies — Shinji Nishimoto, An T. Vu, Thomas Naselaris, Yuval Benjamini, Bin Yu, Jack L. Gallant (2011)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 第一批“大脑电影”：从 fMRI 中得到模糊但可辨认的影片回放。
- 内容: 研究用运动能量编码模型把快速的视觉信息与缓慢的血流动力学分开，从而逐个体素地建模枕颞皮层对自然电影的 fMRI 反应。再把这些编码模型与一个由大量自然视频构成的先验结合，得到贝叶斯解码器，其模糊的重建结果能跟随被试所看的影片片段。
- 方法: 逐体素的运动能量编码模型，加上从大规模自然视频先验中挑选并平均最匹配片段的贝叶斯解码器。
- 注: 重建结果是视频库片段的平均，而不是生成的像素，先验决定了能出现什么。
- 论文: https://pubmed.ncbi.nlm.nih.gov/21945275/ (Current Biology) doi:10.1016/j.cub.2011.08.031
- 视频: https://www.youtube.com/watch?v=nsjDnYxJ0bo
- 页面: https://gallantlab.org/publications/2011-reconstructing-visual-experiences-movies/

### 心像、梦境与错觉

解码想象、梦见或错觉中的内容，而不是眼前所见。

#### NSD-Imagery: A benchmark dataset for extending fMRI vision decoding methods to mental imagery — Reese Kneeland, Paul S. Scotti, Ghislain St-Yves, Jesse Breedlove, … Thomas Naselaris (2025)
- 类型: 数据集 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 最会解码“所见”的模型，不一定最会解码“所想”。
- 内容: NSD-Imagery 为 Natural Scenes Dataset 的同一批被试补充了心理想象时的 7T fMRI，使在“看到的图”上训练的解码器可以在“想象的图”上接受检验。对 MindEye1、MindEye2、Brain-Diffuser、iCNN 和 Takagi 等方法的评测表明，心像重建表现与视觉重建表现基本脱钩；简单的线性和多模态解码器比复杂模型泛化得更好。
- 方法: 对 NSD 被试追加 7T 心像扫描，并对公开的 NSD 训练模型做跨条件解码评测。
- 论文: https://arxiv.org/abs/2506.06898 (CVPR 2025)
- 数据: https://naturalscenesdataset.org/

#### Advancing credibility and transparency in brain-to-image reconstruction research: Reanalysis of Koide-Majima, Nishimoto, and Majima (Neural Networks, 2024) — Ken Shirakawa, Yoshihiro Nagano, Misato Tanaka, Fan L. Cheng, Yukiyasu Kamitani (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 心像重建和任何非凡的主张一样，需要严格检验。
- 内容: 这是对一项 2024 年声称在心像重建上取得重大进展的研究所做的独立再分析。作者指出：原文只挑选最好的样例报告，循环指标抬高了表现，在公平基线比较下没有优于现有方法，而所谓“贝叶斯”采样部分的结果与标准优化完全相同。
- 方法: 用公平基线、非循环的感知指标重新运行原方法，并对采样部分做消融。
- 注: 评论性预印本；被再分析的原文为 Koide-Majima、Nishimoto 与 Majima 发表于 Neural Networks 2024 的论文（doi 10.1016/j.neunet.2023.11.024）。
- 论文: https://arxiv.org/abs/2511.07960 (arXiv preprint)

#### Reconstructing visual illusory experiences from human brain activity — Fan L. Cheng, Tomoyasu Horikawa, Kei Majima, Misato Tanaka, … Yukiyasu Kamitani (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 重建人感受到的，而不是屏幕上显示的。
- 内容: 一个只用自然图像训练的重建模型，被用来测试两种错觉：错觉轮廓线和霓虹色扩散。重建图像中出现的线条和颜色与人们的主观体验一致，而不是屏幕上的物理内容，并且随所用视觉皮层区域而变化。
- 方法: 从视觉皮层 fMRI 解码 DNN 特征，再用生成器优化图像；用自然图像训练，用错觉刺激测试。
- 论文: https://pmc.ncbi.nlm.nih.gov/articles/PMC10651116/ (Science Advances) doi:10.1126/sciadv.adj3906

#### Hierarchical Neural Representation of Dreamed Objects Revealed by Brain Decoding with Deep Neural Network Features — Tomoyasu Horikawa, Yukiyasu Kamitani (2017)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 梦境调用了大脑中高层的视觉特征层级。
- 内容: 研究用清醒时的 fMRI 训练解码器，预测物体识别网络多个层的特征，再把它用于 2013 年的梦境 fMRI 数据。解码出的特征在中高层与所梦物体类别的特征正相关；把解码特征与各类别平均特征匹配，可以以高于随机的水平识别出梦到的类别。
- 方法: 用刺激诱发的 fMRI 训练 DNN 各层特征解码器，应用于入睡期 fMRI，并与 ImageNet 类别平均特征匹配。
- 论文: https://doi.org/10.3389/fncom.2017.00004 (Frontiers in Computational Neuroscience) doi:10.3389/fncom.2017.00004

#### Generic decoding of seen and imagined objects using hierarchical visual features — Tomoyasu Horikawa, Yukiyasu Kamitani (2017)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 解码特征而不是标签，就能说出解码器从未见过的物体。
- 内容: 研究不再只在训练过的类别中做分类，而是把 fMRI 解码为视觉特征（包括深度卷积网络的特征），再与大量物体图像的特征比对，从而识别训练集之外的所见和所想物体类别。低级和高级视觉区分别最能预测网络的低层和高层；想象时，表征是从高层逐步调动到低层的。
- 方法: 用线性回归把视觉皮层 fMRI 映射到 CNN 各层特征，再通过与 ImageNet 图像平均特征的相关性识别类别。
- 论文: https://doi.org/10.1038/ncomms15037 (Nature Communications) doi:10.1038/ncomms15037
- 代码: https://github.com/KamitaniLab/GenericObjectDecoding

#### Neural decoding of visual imagery during sleep — Tomoyasu Horikawa, Masako Tamaki, Yoichi Miyawaki, Yukiyasu Kamitani (2013)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 第一次客观读出一个人梦里看到了什么。
- 内容: 被试在入睡阶段被反复唤醒并报告刚才“看到”的东西；研究者借助词汇与图像数据库把口头报告与 fMRI 模式联系起来，用清醒时看图的脑活动训练解码器，进而对睡眠中心像的内容进行分类、检测和识别。结果表明，睡眠中的视觉体验与清醒知觉共享相同的脑活动模式。
- 方法: 在入睡期同步记录 fMRI 和 EEG，把口头报告映射到 WordNet 类别，用视觉皮层对图片的反应训练解码器。
- 注: 解码的是入睡期心像中的物体类别（而非完整的快速眼动期梦境），共三名被试。
- 论文: https://pubmed.ncbi.nlm.nih.gov/23558170/ (Science) doi:10.1126/science.1234330
- 视频: https://www.youtube.com/watch?v=inaH_i_TjV4
- 页面: https://bicr.atr.jp/dni/en/research-projects/neural-decoding-of-visual-imagery-during-sleep/

### 语言与意义

从非侵入式记录中解码连续语言、描述和语义。

#### Noninvasive decoding of typed sentences from human brain activity — Jarod Lévy, Mingfang Zhang, Svetlana Pinet, Jérémy Rapin, … Jean-Rémi King (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 以打字为窗口：无需手术，MEG 就能在人打字时读出句子。
- 内容: Brain2Qwerty 在 35 名健康志愿者用 QWERTY 键盘输入刚记住的句子时，从 EEG 或 MEG 中解码这些句子。使用 MEG 时平均字符错误率为 29%，EEG 为 65%，最佳被试为 18%，部分训练集之外的句子可以被完全正确地解码。
- 方法: 在 MEG/EEG 上用深度网络解码，再由预训练语言模型校正解码出的字符序列。
- 注: 解码部分依赖打字的运动活动；MEG 需要屏蔽室。预印本最早为 arXiv:2502.17480（2025）。
- 论文: https://www.nature.com/articles/s41593-026-02303-2 (Nature Neuroscience) doi:10.1038/s41593-026-02303-2
- 页面: https://ai.meta.com/blog/brain2qwerty-brain-ai-human-communication/

#### Decoding silent reading from non-invasive EEG — Ingo Marquardt, Anthilia Alchanat, Priyanka Jain (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 内部言语解码也许首先是数据问题：一个人读了 49 小时。
- 内容: 作者把默读当作内部言语的可规模化替代任务，对一名被试密集采样：393 次记录（约 49 小时）的 19 通道干电极 EEG，共约 24 万次单词呈现。一个与大语言模型嵌入对齐的对比解码器能以稳定高于随机的水平检索出单词，包括少见词；表现随数据量呈对数线性增长，尚未饱和。
- 方法: 随机字体的快速序列视觉呈现；卷积 EEG 编码器加因果 Transformer，以 CLIP 式损失对齐大语言模型隐藏状态。
- 注: 预印本，单一被试，消费级干电极 EEG；做的是单词检索而非句子生成。
- 论文: https://arxiv.org/abs/2608.20186 (arXiv preprint)

#### Making Sense of Soft Tokens: Brain Captioning with Causally Testable Semantic Channels — Zixiang Yin, Jiarui Li, Ramgopal R. Mettu, … Zhengming Ding (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 给大脑与语言模型之间的隐藏词元起名字，而且名字经得起检验。
- 内容: 脑活动描述系统把 fMRI 变成供冻结语言模型读取的软词元，却没人说得清每个词元的含义。MindLens 给其中一部分起了名字：每个通道对应一组人能读懂的概念，直接在语言模型自己的嵌入空间里打分，只增加两个标量参数。在 Natural Scenes Dataset 上，它不用训练探针就达到 0.410 的概念 mAP（训练过的探针为 0.420）；改动某个通道，生成描述中的对应概念也随之改变。
- 方法: 在语言模型嵌入空间中为软词元分配概念组，并在生成时做定向干预。
- 论文: https://arxiv.org/abs/2612.31691 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.31691

#### Platonic Retrieval: Decoding Speech and Video From fMRI Through the Shared Similarity Structure of Pretrained Encoders — Giovanni Marraffini, Victoria Shevchenko, Trinidad Borrell, Demian Wassermann (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 语言模型, 语音与音频模型
- 核心想法: 如果大脑和模型共用一张概念地图，就可以按地图上的位置来解码。
- 内容: EIDOS 判断一个人听到或看到了什么，靠的是比较：在大脑和预训练模型里，哪个刺激相对于其他刺激处在同样的位置。在两个 fMRI 数据集上，它识别所听语音片段的前 10 准确率约为 80%，此前最好结果为 43%。在 fMRI 与无声视频的匹配上，它也超过已发表的最佳方法，并且只用一小部分训练数据就追平了最好的语音解码器。
- 方法: 用闭式解求 fMRI 与冻结的语言、语音、视觉编码器之间的典型映射，再按与共同训练锚点的相似度给候选排序。
- 注: 这是从候选列表中检索，不是自由生成。出自 The Platonic Brain 的同一团队。
- 论文: https://arxiv.org/abs/2612.45065 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.45065

#### Semantic language decoding across participants and stimulus modalities — Jerry Tang, Alexander G. Huth (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 用一部无声电影对齐大脑，再借用别人的语言解码器。
- 内容: 研究先在参照被试上训练语义解码器，再通过功能对齐迁移到目标被试，完全不需要目标被试的语言训练数据。即使只用没有语言内容的电影做对齐，解码结果仍与刺激词语义相关；解码器也不依赖任何单一脑区，这是走向失语症患者应用的一步。
- 方法: 用故事或电影 fMRI 在被试间做功能对齐，再迁移 fMRI 语义解码器。
- 论文: https://doi.org/10.1016/j.cub.2025.01.024 (Current Biology) doi:10.1016/j.cub.2025.01.024
- 页面: https://news.utexas.edu/2025/02/06/improved-brain-decoder-holds-promise-for-communication-in-people-with-aphasia/

#### Towards decoding inner speech from EEG and MEG — Richard Csaky, Mats W.J. van Es, Oiwi Parker Jones, Mark Woolrich (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 用非侵入式记录，默读可以解码，真正的内部言语却基本解不出来，哪怕每个人都采集了大量试次。
- 内容: 一项以阴性结果为主的非侵入式内部言语解码研究。少数几名被试各自完成了大量试次，涵盖三种范式：默读、重复式内部言语和生成式内部言语，用 EEG 和 MEG 记录。默读在 5 个词上的解码准确率为 30–40%，两种内部言语却基本停留在随机水平，因此无法进一步做任务间的迁移学习。另在 3 名被试身上比较了几种非侵入式记录方式，光泵磁强计（OPM）的表现与 EEG 相当，但不及传统 MEG。
- 方法: 少数被试、多次记录、每人大量试次，三种范式，EEG 与 MEG 并用并尝试多种解码方法；另在 3 名被试身上比较 EEG、Elekta 与 CTF 两种 MEG 以及光泵磁强计的默读解码表现。
- 注: 预印本（CC BY 4.0），2025 年 10 月 14 日发布。与皮层内记录的内部言语解码条目对照，是一个有参考价值的阴性结果；数据集每人试次数很多，作者认为对社区有用。预印本的图 1 来自第三方，所以这里用图 2。
- 论文: https://doi.org/10.1101/2025.10.13.682161 (bioRxiv) doi:10.1101/2025.10.13.682161
- 页面: https://www.biorxiv.org/content/10.1101/2025.10.13.682161v1

#### Mind captioning: Evolving descriptive text of mental content from human brain activity — Tomoyasu Horikawa (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 让一句话不断进化，直到与视觉脑中的内容吻合：为非语言的思维配上文字。
- 内容: 线性解码器把观看视频时的 fMRI 转换为深度语言模型计算出的字幕语义特征；然后通过替换词语和插值，不断“进化”候选句子，直到其特征与解码特征一致。由此得到结构完整、能准确描述所见内容的句子，而且不依赖经典语言网络；该方法还能把回忆的视频内容说出来。
- 方法: 用线性模型把 fMRI 解码为深度语言模型的字幕特征，再通过词替换与插值迭代优化文本。
- 注: 单一作者（NTT Communication Science Laboratories）；作者认为可为失语症患者提供另一条沟通途径。
- 论文: https://pubmed.ncbi.nlm.nih.gov/41191769/ (Science Advances) doi:10.1126/sciadv.adw1464

#### Decoding individual words from non-invasive brain recordings across 723 participants — Stéphane d'Ascoli, Corentin Bel, Jérémy Rapin, Hubert Banville, … Jean-Rémi King (2024)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 把被试和词量做大，非侵入的单词解码开始能够泛化。
- 内容: 一个深度学习流程从 723 名被试的 EEG 和 MEG 中解码单个词，这些被试共读或听了五百万个英语、法语或荷兰语单词，模型还能解码训练中没出现过的词。MEG 比 EEG 好解码、阅读比聆听好解码，而且每人采集更多数据比在很多人身上重复刺激更有效。
- 方法: 跨数据集、设备和语言联合训练，以词嵌入为对比学习目标。
- 注: 预印本。没有可用的开放许可图片。
- 论文: https://arxiv.org/abs/2412.17829 (arXiv preprint)
- 视频: https://www.youtube.com/watch?v=WpwUZds7GEk

#### Decoding speech perception from non-invasive brain recordings — Alexandre Défossez, Charlotte Caucheteux, Jérémy Rapin, Ori Kabeli, Jean-Rémi King (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语音与音频模型
- 核心想法: 把脑波与语音嵌入而不是与词对齐：一条非侵入语音解码的检索路线。
- 内容: 一个用对比学习训练的模型，从四个公开数据集（共 175 名听故事和句子的志愿者）的 MEG 和 EEG 中解码自监督语音表征。只用 3 秒 MEG，它就能在 1,000 多个候选中找出对应的语音片段，平均准确率最高 41%，最佳被试超过 80%。
- 方法: 带被试层的共享卷积脑编码器，以 CLIP 式对比损失对齐预训练的自监督语音特征。
- 注: 解码的是听到的语音，而不是想说的话。
- 论文: https://www.nature.com/articles/s42256-023-00714-5 (Nature Machine Intelligence) doi:10.1038/s42256-023-00714-5

#### Semantic reconstruction of continuous language from non-invasive brain recordings — Jerry Tang, Amanda LeBel, Shailee Jain, Alexander G. Huth (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 不是逐字转写而是大意：语言模型不断猜词，直到与大脑反应吻合。
- 内容: 解码器从 fMRI 中读取皮层的语义表征，生成可理解的词序列，能还原被试听到的话、想象中说的话，甚至无声视频的意义。多个皮层区域都能各自解码出连续语言；作者还发现，无论训练还是使用解码器，都需要被试的配合。
- 方法: 用每人多小时故事收听数据训练的 fMRI 编码模型，对 GPT 语言模型在束搜索中提出的候选续写打分。
- 注: 还原的是大意而非原词；抵抗测试表明，目前的精神隐私依赖于被试是否配合。
- 论文: https://www.nature.com/articles/s41593-023-01304-9 (Nature Neuroscience) doi:10.1038/s41593-023-01304-9
- 页面: https://news.utexas.edu/2023/05/01/brain-activity-decoder-can-reveal-stories-in-peoples-minds/

#### Toward a universal decoder of linguistic meaning from brain activation — Francisco Pereira, Bin Lou, Brianna Pritchett, Samuel Ritter, … Evelina Fedorenko (2018)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 选好覆盖整个语义空间的训练词，解码器就能推广到完整句子。
- 内容: 研究把词和句子表示为由大规模语料构建的语义空间中的向量，并有意抽样训练刺激以覆盖这一空间。解码器只用单个概念的 fMRI 训练，就能在两个独立数据集中，为具体和抽象话题的句子恢复语义向量，精细到能区分语义相近的句子。
- 方法: 用回归把 fMRI 映射到由语料得出的语义向量，训练刺激经抽样以覆盖整个语义空间。
- 论文: https://doi.org/10.1038/s41467-018-03068-4 (Nature Communications) doi:10.1038/s41467-018-03068-4

### 音乐与声音

重建音乐与声音，解码听觉注意。

#### Text-to-music generation models capture musical semantic representations in the human brain — Timo I. Denk, Yu Takagi, Takuya Matsuyama, Andrea Agostinelli, … Shinji Nishimoto (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语音与音频模型
- 核心想法: Brain2Music：一次 fMRI 扫描变成了音乐生成模型的提示词。
- 内容: 研究从 fMRI 中重建被试在扫描仪里听到的音乐：要么检索，要么把脑信号得到的嵌入作为条件输入 Google 的 MusicLM 生成音乐，生成结果在曲风、乐器和情绪上与原曲相似。编码分析显示，来自音乐本身和来自音乐文字描述的语义信息，在听觉皮层周围的表征区域大面积重叠。
- 方法: 把 fMRI 回归到音乐嵌入，再做检索或用 MusicLM 生成；并以 MusicLM 各组件做逐体素编码模型。
- 注: 最早以《Brain2Music: Reconstructing Music from Human Brain Activity》发布于 arXiv（2307.11078，2023）。
- 论文: https://www.nature.com/articles/s41467-025-66731-7 (Nature Communications) doi:10.1038/s41467-025-66731-7
- 页面: https://google-research.github.io/seanet/brain2music/

#### Natural sounds can be reconstructed from human neuroimaging data using deep neural network representation — Jong-Yun Park, Mitsuaki Tsukamoto, Misato Tanaka, Yukiyasu Kamitani (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语音与音频模型
- 核心想法: 听见别人听到的：音色能穿过缓慢的扫描仪，旋律却不行。
- 内容: 研究从听觉皮层 fMRI 中解码听觉 DNN 特征，再由音频生成模型重建自然声音；DNN 特征优于声谱时间特征和调制特征。重建声音保留了短时频谱特性，以及语音、动物叫声和乐器的音色，但无法还原较长的时间序列；在“鸡尾酒会”注意任务中，部分被试的重建更像被注意的那个声音。
- 方法: 从 fMRI 解码层级化的听觉 DNN 特征，再用音频生成模型合成声音。
- 注: 预印本版本：arXiv:2306.11629（2023）。
- 论文: https://doi.org/10.1371/journal.pbio.3003293 (PLOS Biology) doi:10.1371/journal.pbio.3003293
- 视频: https://www.youtube.com/watch?v=kNSseidxFJU
- 页面: https://kamitani-lab.ist.i.kyoto-u.ac.jp/publications/2025-park-natural-sounds/

#### Music can be reconstructed from human auditory cortex activity using nonlinear decoding models — Ludovic Bellier, Anaïs Llorens, Déborah Marciano, Aysegul Gunduz, … Robert T. Knight (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 从皮层电极里“放”出《Another Brick in the Wall》。
- 内容: 研究利用 29 名癫痫患者听一首 Pink Floyd 歌曲时的颅内脑电，用非线性解码模型重建出一段可辨认的歌曲。编码与解码分析显示，音乐感知以右半球为主，颞上回起核心作用，并发现了一个对音乐节奏敏感的颞上回新亚区。
- 方法: 基于颅内高频活动做刺激重建（用线性与非线性模型回归声谱图），并结合编码模型分析。
- 注: 侵入式：电极是为癫痫监测而植入的，并非专为本研究。
- 论文: https://doi.org/10.1371/journal.pbio.3002176 (PLOS Biology) doi:10.1371/journal.pbio.3002176

#### Towards reconstructing intelligible speech from the human auditory cortex — Hassan Akbari, Bahar Khalighinejad, Jose L. Herrero, Ashesh D. Mehta, Nima Mesgarani (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类, 语音与音频模型
- 核心想法: 让声码器替听觉皮层“开口说话”。
- 内容: 研究用深度神经网络，从听觉皮层记录的全部神经频段直接估计语音合成器（声码器）的参数，重建出封闭集合内可懂的语音。在数字识别任务上，可懂度比线性声谱重建基线提高了 65%。
- 方法: 比较 DNN 从颅内记录回归到 WORLD 声码器参数和听觉声谱图两种目标，并做听者测试。
- 论文: https://doi.org/10.1038/s41598-018-37359-z (Scientific Reports) doi:10.1038/s41598-018-37359-z

#### Attentional Selection in a Cocktail Party Environment Can Be Decoded from Single-Trial EEG — James A. O'Sullivan, Alan J. Power, Nima Mesgarani, Siddharth Rajaram, … Edmund C. Lalor (2015)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 普通的脑电帽就能判断你在聚会上正在听谁说话。
- 内容: 研究利用语音包络的刺激重建方法，仅凭单次（约 60 秒）、未经平均的 EEG，就能判断听者在两个同时说话的人中注意的是谁。该 EEG 注意指标与高层注意任务的表现相关；按潜伏期逐一解码显示，约 200 毫秒处的加工最为关键。
- 方法: 用线性反向模型从 EEG 重建每位说话者的语音包络，再比较相关性。
- 注: 开创了 EEG 听觉注意解码（AAD）这一方向，是“神经引导助听器”的基础。视频为通讯作者 Edmund Lalor 的报告。
- 论文: https://doi.org/10.1093/cercor/bht355 (Cerebral Cortex) doi:10.1093/cercor/bht355
- 视频: https://www.youtube.com/watch?v=s7P00D0-FyE

#### Selective cortical representation of attended speaker in multi-talker speech perception — Nima Mesgarani, Edward F. Chang (2012)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 在听觉皮层里，你忽略的那个声音几乎消失了。
- 内容: 在被试同时听两个人说话时记录皮层表面电活动，发现从非初级听觉皮层重建出的声谱图，看起来就像被试只在听被注意的那个人。仅用单人语音训练的简单分类器，就能解码出被注意的词和说话人身份；任务表现与注意调制选择性的快速上升密切相关。
- 方法: 癫痫患者的高伽马 ECoG，结合声谱图刺激重建与分类器。
- 论文: https://pubmed.ncbi.nlm.nih.gov/22522927/ (Nature) doi:10.1038/nature11020
- 视频: https://www.youtube.com/watch?v=phVemr2-T8c
- 页面: https://www.ucsf.edu/news/2012/04/98585/how-selective-hearing-works-brain

### 情绪、疼痛与嗅觉

神经信号中的情绪状态、疼痛与气味身份。

#### Single-neuron representations of odours in the human brain — Marcel S. Kehl, Sina Mackay, Kathrin Ohla, Matthias Schneider, … Florian Mormann (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 逐个神经元读出嗅觉：梨状皮层管“是什么”，杏仁核管“好不好闻”。
- 内容: 研究在清醒患者执行气味评分和辨认任务时，记录梨状皮层和内侧颞叶的单个神经元，发现其放电能准确编码气味身份。杏仁核神经元编码主观的愉悦度，海马神经元能预测辨认表现，梨状皮层神经元还会对与气味相关的图片作出反应，显示出跨模态和概念层面的编码。
- 方法: 在癫痫患者呈现气味与图片时记录单神经元活动，并从放电中解码气味身份。
- 注: 侵入式（临床深部电极）。经典的非侵入式对应研究是 Howard 等 2009 年发表于 Nature Neuroscience 的后梨状皮层 fMRI 工作。
- 论文: https://www.nature.com/articles/s41586-024-08016-5 (Nature) doi:10.1038/s41586-024-08016-5

#### First-in-human prediction of chronic pain state using intracranial neural biomarkers — Prasad Shirvalkar, Jordan Prosky, Gregory Chin, Parima Ahmadipour, … Edward F. Chang (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 慢性疼痛有自己的大脑特征，与实验室里的急性刺痛不同。
- 内容: 四名难治性神经病理性疼痛患者在前扣带皮层和眶额皮层植入长期颅内电极，并在家中数月内每天多次报告疼痛。机器学习可以从神经活动预测每个人的慢性疼痛程度，主要依赖眶额皮层的持续功率变化，这与急性诱发疼痛的模式不同。
- 方法: 植入式 Medtronic 感知设备进行日常记录并配对疼痛自评，为每位患者训练分类器。
- 注: 侵入式，共四名受试者；是迈向疼痛闭环刺激治疗的一步。
- 论文: https://doi.org/10.1038/s41593-023-01338-z (Nature Neuroscience) doi:10.1038/s41593-023-01338-z
- 页面: https://www.ucsf.edu/news/2023/05/425386/has-science-cracked-code-chronic-pain

#### Emotion schemas are embedded in the human visual system — Philip A. Kragel, Marianne C. Reddan, Kevin S. LaBar, Tor D. Wager (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 情绪有一部分早已藏在眼睛所见之中，也藏在视觉皮层的编码里。
- 内容: 研究训练了一个卷积网络（EmoNet），把图像解码为 11 种情绪类别，并用 25,000 多张图片和影片片段验证。两项 fMRI 研究表明，视觉皮层活动编码了该网络的情绪相关输出，并可解码多种情绪体验，说明视觉系统中就存在与特定情绪相关的特征表征。
- 方法: 用带情绪标签的图像训练卷积网络 EmoNet，再用视觉皮层 fMRI 对其输出做编码与解码。
- 论文: https://doi.org/10.1126/sciadv.aaw4358 (Science Advances) doi:10.1126/sciadv.aaw4358

#### Mood variations decoded from multi-site intracranial human brain activity — Omid G. Sani, Yuxiao Yang, Morgan B. Lee, Heather E. Dawes, Edward F. Chang, Maryam M. Shanechi (2018)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 情绪这种缓慢、稀疏的信号，也能从大脑中连续追踪数天。
- 内容: 研究为七名植入多部位颅内电极的癫痫患者分别建立动态编码模型和解码器，能够预测他们在多天内自我报告的情绪变化。解码器主要依赖边缘系统区域，这些区域的频谱—空间特征随情绪变化。
- 方法: 把颅内频谱特征与稀疏的情绪自评结合，建立动态编码模型，并为每位患者训练解码器。
- 注: 侵入式，共七名患者；目标是情绪障碍的闭环刺激治疗（DARPA SUBNETS 项目）。
- 论文: https://doi.org/10.1038/nbt.4200 (Nature Biotechnology) doi:10.1038/nbt.4200
- 页面: https://viterbischool.usc.edu/news/2018/09/researchers-decode-mood-from-human-brain-signals/

#### Quantifying cerebral contributions to pain beyond nociception — Choong-Wan Woo, Liane Schmidt, Anjali Krishnan, Marieke Jepma, … Tor D. Wager (2017)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 把来自身体的疼痛与大脑额外“加上”的疼痛分开。
- 内容: “与刺激强度无关的疼痛特征-1”（SIIPS1）在 4 个数据集（N=137）上训练，并在另外 2 个数据集（N=46）上测试，可预测超出伤害性输入之外的疼痛。它能解释此前神经性疼痛特征（NPS）无法解释的逐次疼痛评分，并介导预期与控制感对疼痛的影响。
- 方法: 去除刺激强度和 NPS 反应后，用多变量 fMRI 特征预测疼痛评分。
- 论文: https://doi.org/10.1038/ncomms14211 (Nature Communications) doi:10.1038/ncomms14211

#### Discrete Neural Signatures of Basic Emotions — Heini Saarimäki, Athanasios Gotsopoulos, Iiro P. Jääskeläinen, Jouko Lampinen, … Lauri Nummenmaa (2016)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 每种基本情绪都在全脑留下可读的独特指纹。
- 内容: 研究在 3 个实验中用短片或心理想象诱发六种基本情绪（厌恶、恐惧、快乐、悲伤、愤怒、惊讶），用 fMRI 多体素模式分析进行分类。分类结果能在不同诱发方式之间、也能在不同个体之间泛化；主观感受越相似的情绪，其神经模式也越相似。
- 方法: 在影片与想象两种诱发条件内部及之间、以及跨被试训练全脑 MVPA 分类器。
- 注: 没有可用的开放许可图片。
- 论文: https://pubmed.ncbi.nlm.nih.gov/25924952/ (Cerebral Cortex) doi:10.1093/cercor/bhv086

#### An fMRI-based neurologic signature of physical pain — Tor D. Wager, Lauren Y. Atlas, Martin A. Lindquist, Mathieu Roy, Choong-Wan Woo, Ethan Kross (2013)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 一个跨个体通用的大脑“疼痛计”，至少对实验室热痛有效。
- 内容: 在 4 项研究、共 114 名被试中，研究者用机器学习找到一种 fMRI 活动模式（神经性疼痛特征，NPS），可在个体层面预测热痛强度。在新样本中，它区分疼痛热刺激与温热的敏感度和特异度均为 93%；区分身体疼痛与社会性疼痛的敏感度为 85%、特异度为 73%；使用阿片类药物瑞芬太尼后，信号明显减弱。
- 方法: 在热痛 fMRI 上训练多变量模式，并在新样本中检验敏感度、特异度和药物反应。
- 注: 对象为健康志愿者和实验性热刺激；作者指出尚未证明可预测临床疼痛。视频为 Tor Wager 关于疼痛检测的讲座。
- 论文: https://pubmed.ncbi.nlm.nih.gov/23574118/ (The New England Journal of Medicine) doi:10.1056/NEJMoa1204471
- 视频: https://www.youtube.com/watch?v=0dOzC2a7t3Y
- 页面: https://www.colorado.edu/today/2013/04/10/first-objective-measure-pain-discovered-brain-scan-patterns-cu-boulder-study

### 记忆与空间

被重新激活的记忆、事件序列与空间位置。

#### Endogenous memory reactivation during sleep in humans is clocked by slow oscillation-spindle complexes — Thomas Schreiner, Marit Petzka, Tobias Staudigl, Bernhard P. Staresina (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 午睡时，EEG 能看到刚学的内容随着睡眠纺锤波一起被重放。
- 内容: 被试在午睡前学习联想记忆，研究用头皮 EEG 的多变量解码捕捉到非快速眼动睡眠中对所学内容的自发再激活。再激活发生在慢振荡—纺锤波复合体期间，其强度随二者耦合的精确程度变化，并能预测各被试的记忆巩固程度。
- 方法: 用清醒 EEG 训练刺激类别分类器，应用到与慢振荡—纺锤波事件锁时的非快速眼动睡眠数据。
- 论文: https://doi.org/10.1038/s41467-021-23520-2 (Nature Communications) doi:10.1038/s41467-021-23520-2

#### Fast Sequences of Non-spatial State Representations in Humans — Zeb Kurth-Nelson, Marcos Economides, Raymond J. Dolan, Peter Dayan (2016)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 第一次以非侵入方式在人类身上看到类似重放的序列。
- 内容: 研究用 MEG 对六个视觉物体的反应训练分类器，再应用到一个非空间推理任务中没有物体呈现的时段。结果发现，大脑会自发地以约 120 毫秒的快速序列依次“访问”大约四个物体的表征，并沿任务允许的路径反向行进。
- 方法: 把 MEG 模式分类器应用于无物体时段，检验解码状态的先后顺序。
- 论文: https://doi.org/10.1016/j.neuron.2016.05.028 (Neuron) doi:10.1016/j.neuron.2016.05.028

#### Decoding individual episodic memory traces in the human hippocampus — Martin J. Chadwick, Demis Hassabis, Nikolaus Weiskopf, Eleanor A. Maguire (2010)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 你正在回放哪一段记忆，只看海马就能读出来。
- 内容: 被试在扫描仪中反复回忆几段内容丰富的日常情景，仅凭海马的 fMRI 活动模式做多变量分析，就能判断此刻回忆的是哪一段。这些记忆痕迹在多次再激活中保持稳定，而且海马所含的情景信息显著多于邻近的内侧颞叶结构。
- 方法: 在提示回忆拍摄好的情景片段时做高分辨率海马 fMRI，对体素模式做多变量分类。
- 注: 与 hassabis-2009-hippocampal-position 出自同一 Maguire 实验室研究脉络的后续工作。
- 论文: https://doi.org/10.1016/j.cub.2010.01.053 (Current Biology) doi:10.1016/j.cub.2010.01.053

#### Decoding neuronal ensembles in the human hippocampus — Demis Hassabis, Carlton Chu, Geraint Rees, Nikolaus Weiskopf, Peter D. Molyneux, Eleanor A. Maguire (2009)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 用扫描仪就能从海马读出你在虚拟房间里的位置。
- 内容: 研究用高分辨率 fMRI 和多变量分类，仅凭海马的活动模式，就能预测被试在虚拟现实环境中的所在位置，即使视觉输入和任务保持不变。海马与海马旁回的反应出现分离；作者据此认为，表征位置记忆的神经元集群一定很大，而且组织是各向异性的。
- 方法: 在虚拟现实导航中对内侧颞叶做高分辨率 fMRI，用多变量分类解码位置。
- 论文: https://doi.org/10.1016/j.cub.2009.02.033 (Current Biology) doi:10.1016/j.cub.2009.02.033

#### Internally generated reactivation of single neurons in human hippocampus during free recall — Hagar Gelbard-Sagiv, Roy Mukamel, Michal Harel, Rafael Malach, Itzhak Fried (2008)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 记忆浮现时，同一批神经元会在你开口前几秒再次放电。
- 内容: 患者观看短片段时，人类海马和内嗅皮层中的单个神经元会选择性放电，有时持续长达 12 秒。之后患者自由回忆这些片段时，在说出某段具体记忆之前，同一批神经元会再次被激活。
- 方法: 在癫痫患者观看并自由回忆视频片段时，用深部电极记录单个神经元。
- 注: 侵入式（临床深部电极）。视频为通讯作者 Itzhak Fried 2011 年的报告。
- 论文: https://pubmed.ncbi.nlm.nih.gov/18772395/ (Science) doi:10.1126/science.1164685
- 视频: https://www.youtube.com/watch?v=QKbDGsOQsYE

### 注意、负荷与意识

注意、心理负荷、思维空白与隐蔽意识。

#### Decoding and Interpreting Design States from Continuous fMRI during Sketching — Conor Vedova, Alexa Booras, Young-Eun Lee, … Manish Saggar (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 设计者寻找灵感时的大脑有迹可循，换一个没见过的人也认得出来。
- 内容: 19 个人在 fMRI 扫描仪里为开放式设计任务画草图，事后再口述当时在做什么。一个用其他参与者数据训练的循环网络，能区分六种动作（平均 AUC 0.774）和 15 种设计状态，如寻找想法、发展想法（0.705）。15 种状态中有 12 种的解码优于结构化基线，“寻求灵感”的 AUC 达到 0.829。
- 方法: 用门控循环网络处理脑区 fMRI 信号的时间窗，在留出的参与者上测试；共 112 段扫描，标签来自录像和出声回顾。
- 注: 检测到的是状态，不是想法本身：“寻求灵感”的精确率只有 0.282。许可不允许改编图片，故未配图。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.19.775303v1 (bioRxiv (preprint)) doi:10.64898/2026.12.19.775303
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.19.775303v1

#### Cognitive Motor Dissociation in Disorders of Consciousness — Yelena G. Bodien, Judith Allanson, Paolo Cardone, Alexis Bonhomme, … Nicholas D. Schiff (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 大约四分之一看似无反应的患者，其实在“内部”执行着指令。
- 内容: 在一个涵盖六家中心、共 353 名意识障碍成人的队列中，基于任务的 fMRI 或 EEG 在 241 名对指令没有可见行为反应的患者中，检测到 60 人（25%）能够执行认知任务。这种“认知—运动分离”与较年轻、受伤时间较长以及脑外伤病因相关。
- 方法: 前瞻性多中心队列，结合基于任务的 fMRI 与 EEG 指令跟随范式以及 CRS-R 行为评估。
- 论文: https://doi.org/10.1056/NEJMoa2400645 (The New England Journal of Medicine) doi:10.1056/NEJMoa2400645
- 页面: https://www.cuimc.columbia.edu/node/28331

#### Mind blanking is a distinct mental state linked to a recurrent brain profile of globally positive connectivity during ongoing mentation — Sepehr Mortaheb, Laurens Van Calster, Federico Raimondo, Manousos A. Klados, … Athena Demertzi (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: “脑袋一片空白”也有自己的脑特征：处处同步，反而什么都区分不出来。
- 内容: 借助 fMRI 经验取样，研究发现“思维空白”（清醒时没有可报告内容的时刻）比其他心理状态报告得更少、更快，并伴随更高的全局信号幅度。利用随时间变化的功能连接组，可以高精度地分类出思维空白报告，其模式与一种全局正相位一致性的连接模式最相似。
- 方法: fMRI 扫描中随机探测想法；分析动态相位一致性连接状态并训练分类器。
- 论文: https://doi.org/10.1073/pnas.2200511119 (PNAS) doi:10.1073/pnas.2200511119

#### Predicting lapses of attention with sleep-like slow waves — Thomas Andrillon, Angus Burns, Teigane Mackay, Jennifer Windt, Naotsugu Tsuchiya (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 注意力失误看起来像清醒大脑的某些局部短暂“睡着了”。
- 内容: 健康被试在执行任务时被随机打断，报告自己是专注、走神还是思维空白。高密度 EEG 显示，局部的类睡眠慢波伴随着行为失误，并出现在走神和思维空白报告之前；慢波的位置还能区分迟钝型与冲动型失误，以及走神与思维空白。
- 方法: 高密度 EEG 结合经验取样，检测局部慢波及其头皮分布。
- 论文: https://doi.org/10.1038/s41467-021-23890-7 (Nature Communications) doi:10.1038/s41467-021-23890-7

#### Decoding and Reconstructing the Focus of Spatial Attention from the Topography of Alpha-band Oscillations — Jason Samaha, Thomas C. Sprague, Bradley R. Postle (2016)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 你暗中注意的方向，写在 alpha 波的头皮分布图里。
- 内容: 被试在 EEG 记录下，隐蔽地注意注视点周围六个位置之一。线性分类器可以从 alpha 波段（8–13 Hz）功率的头皮分布中解码出被注意的位置，其他频段则不行；倒置编码模型在提示后约 450 毫秒起即可重建注意焦点。
- 方法: 对 EEG 的 alpha 头皮分布使用线性分类器和随时间变化的倒置编码模型。
- 注: 没有可用的开放许可图片。
- 论文: https://pubmed.ncbi.nlm.nih.gov/27003790/ (Journal of Cognitive Neuroscience) doi:10.1162/jocn_a_00955
- 视频: https://www.youtube.com/watch?v=_fiGemTdpMs

#### Combining and comparing EEG, peripheral physiology and eye-related measures for the assessment of mental workload — Maarten A. Hogervorst, Anne-Marie Brouwer, Jan B. F. van Erp (2014)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 给两分钟，一个头皮电极就能分辨任务是难还是易。
- 内容: 研究记录了 14 名被试执行 n-back 任务时的 EEG、皮肤电导、呼吸、心电、瞳孔大小和眨眼，用个体化分类器在模拟在线条件下估计心理负荷。EEG 表现最好；以 2 分钟片段区分高低负荷时，EEG 加眼动指标的准确率略高于 90%，仅用 Pz 一个电极也能达到 86%。
- 方法: 从多种传感器提取特征，为每名被试训练分类器，用前段数据训练、后段数据测试。
- 注: 出自 TNO 团队，该团队此前发表过 n-back 负荷估计论文（Brouwer 等，2012，J Neural Eng）。
- 论文: https://doi.org/10.3389/fnins.2014.00322 (Frontiers in Neuroscience) doi:10.3389/fnins.2014.00322

#### Detecting awareness in the vegetative state — Adrian M. Owen, Martin R. Coleman, Melanie Boly, Matthew H. Davis, Steven Laureys, John D. Pickard (2006)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 想象打网球就代表“是”：用心理想象证明“我还在”。
- 内容: 一名符合植物状态诊断标准的患者在扫描仪中被要求想象打网球或在家中走动。她激活的运动区和导航相关脑区与健康志愿者无法区分，说明她保有行为上无法显示出来的意识。
- 方法: 用两种按指令想象的任务（打网球、空间导航）做 fMRI，并与健康对照比较。
- 注: 仅一名患者、一页报告；Monti 等（2010，NEJM）扩展到 54 名患者并实现了是/否交流。
- 论文: https://doi.org/10.1126/science.1130197 (Science) doi:10.1126/science.1130197
- 视频: https://www.youtube.com/watch?v=lvUvY_JrUgA

### 身体与社会

身体图式、意图以及人与人之间的神经耦合。

#### Spatiotemporal brain dynamics of limb ownership perception — Maximilian F. A. Hauser, Sara Coppi, Daniel Lundqvist, H. Henrik Ehrsson (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 机器人与身体
- 核心想法: “这只手是我的”这种感觉，是在约四分之一秒内分阶段搭建起来的。
- 内容: 研究结合 MEG、机器人控制的视触觉刺激以及多变量分析，比较橡胶手错觉、真手条件和多种对照条件，找出了与“左臂属于我”这一感受特异相关的活动模式。结果呈现三个阶段：触摸前的预期性模式；116–156 毫秒时运动前区、顶叶和小脑的多感觉整合模式；以及 184–232 毫秒时双侧岛叶和左半球的晚期模式。
- 方法: 在橡胶手与对照条件下由机器人施加抚触，对 MEG 源空间做表征差异性分析。
- 论文: https://www.nature.com/articles/s41467-026-79003-9 (Nature Communications) doi:10.1038/s41467-026-79003-9

#### Brain-to-Brain Synchrony Tracks Real-World Dynamic Group Interactions in the Classroom — Suzanne Dikker, Lu Wan, Ido Davidesco, Lisa Kaggen, … David Poeppel (2017)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 超扫描走出实验室：全班的大脑在投入时同步起来。
- 内容: 研究用便携式 EEG，在一个学期（11 节课）的常规课堂中同时记录一个班 12 名高中生的脑活动。学生之间脑活动的同步程度，既能预测他们的课堂投入，也能预测社交互动关系，提示脑际同步可作为群体互动的标志，很可能由共享注意驱动。
- 方法: 在真实课堂中同步记录便携 EEG，用基于群体的指标度量脑际同步。
- 注: 没有可直接使用的开放许可图片。
- 论文: https://doi.org/10.1016/j.cub.2017.04.002 (Current Biology) doi:10.1016/j.cub.2017.04.002
- 视频: https://www.youtube.com/watch?v=z6oJnIbhXTQ

#### Speaker–listener neural coupling underlies successful communication — Greg J. Stephens, Lauren J. Silbert, Uri Hasson (2010)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: “听懂了”在大脑里表现为两个人的脑活动同步起伏。
- 内容: 研究分别记录讲故事者和听故事者的 fMRI，发现讲者的大脑活动在空间和时间上与听者耦合；沟通失败时，这种耦合就消失。听者大多滞后于讲者，但也有一些脑区表现出预期性反应，而预期性耦合越强，理解越好。
- 方法: 先后对讲者和听者做 fMRI，建立带时间滞后的讲者—听者耦合模型。
- 注: 超扫描研究的前身：讲者和听者是分别扫描后再在时间上对齐的。
- 论文: https://doi.org/10.1073/pnas.1008662107 (PNAS) doi:10.1073/pnas.1008662107
- 视频: https://www.youtube.com/watch?v=FDhlOovaGrI

#### Unconscious determinants of free decisions in the human brain — Chun Siong Soon, Marcel Brass, Hans-Jochen Heinze, John-Dylan Haynes (2008)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 在你觉得自己做出选择之前几秒，这个选择就能被高于随机地预测出来。
- 内容: 在自由的运动决策任务中，研究者可以从前额叶和顶叶活动中提前多达 10 秒解码出选择结果，早于被试报告意识到自己做出决定的时间，表明高级控制网络远在决定进入意识之前就已开始准备。
- 方法: 以被试报告的决定时刻为基准锁时，做 fMRI 多变量模式分类。
- 注: 这一结果对自由意志意味着什么，至今仍有争议。
- 论文: https://doi.org/10.1038/nn.2112 (Nature Neuroscience) doi:10.1038/nn.2112
- 视频: https://www.youtube.com/watch?v=mMDuakmEEV4

#### Reading hidden intentions in the human brain — John-Dylan Haynes, Katsuyuki Sakai, Geraint Rees, Sam Gilbert, Chris Frith, Richard E. Passingham (2007)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 还没付诸行动的意图，已经可以从前额叶读出来。
- 内容: 被试自由选择两个任务之一，并在一段长度不定的延迟中暗自保持这一意图，之后才执行。在延迟期间，可以从内侧和外侧前额叶皮层解码出他们打算做哪个任务，其中内侧前额叶最稳定；执行时，相关信息转移到更靠后的前额叶区域。
- 方法: 在延迟自由选择任务中做 fMRI 多变量模式分类。
- 论文: https://doi.org/10.1016/j.cub.2006.11.072 (Current Biology) doi:10.1016/j.cub.2006.11.072
- 视频: https://www.youtube.com/watch?v=mMDuakmEEV4

## 脑机接口

把神经活动变成行动的接口：光标与机械臂控制、语音与手写神经假体、脑–脊髓桥接、非侵入式脑机接口，以及把它们带出实验室的公司与临床试验。

### 运动与光标控制

皮层内信号控制光标、机械臂与手。

#### Performance of intracortical microelectrode arrays in people with implanted brain-computer interfaces over a 20-year period — Nick V. Hahn, Elias Stein, BrainGate Consortium, John P. Donoghue … Francis R. Willett (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 脑植入物到底能用多久？来自 14 个人的第一份长期答案。
- 内容: 对 BrainGate 二十年数据的系统回顾：2,289 次记录、20 枚 Utah 阵列、14 位受试者。平均 35.6% 的电极能记录到放电，最长 7.3 年内仅下降 7 个百分点；14 枚阵列中 11 枚在整个参与期间都能有效解码运动，解码质量随电极数大致呈对数增长。
- 方法: 回顾性分析，提出“解码信噪比”（dSNR）指标。
- 注: 峰值表现并不稳定；只有三枚阵列超过健全人鼠标控制的 70%。
- 论文: https://doi.org/10.1038/s41591-026-04530-3 (Nature Medicine) doi:10.1038/s41591-026-04530-3
- 页面: https://pubmed.ncbi.nlm.nih.gov/43099185/

#### Robotic Arm Embodiment to Restore Physical Autonomy — Neuralink (2026)
- 类型: 项目与计划 · 方式: 侵入式 · 系统: 人类, 机器人与身体
- 核心想法: 边伸手边转腕有自己的神经模式，解码器必须专门学习它。
- 内容: Neuralink 的工程记录：从运动皮层直接控制七自由度机械臂和夹爪，无需切换模式。团队发现复合动作时的神经活动并不是各单项动作之和，于是在校准中加入复合动作，并报告进食动作的周期缩短了 40% 以上。公司还称获得了 FDA 首个批准，可研究植入式脑机接口使用者独立使用机械臂。
- 方法: 用虚拟手做开环想象与闭环校准，加入复合动作提示、非线性速度映射，并从独立使用数据中持续学习。
- 注: 公司自行报告，未经同行评审。是 neuralink-2025-convoy-robotic-arm 的后续。
- 页面: https://neuralink.com/updates/robotic-arm-embodiment/

#### Encoding differences between left and right precentral gyrus in an individual with tetraplegia revealed by simultaneous neural control of two cursors — Maarten C. Ottenhoff, Ruixiang Li, Tsam Kiu Pun, Hadar Levi-Aharoni, et al. (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 人类
- 核心想法: 要实现双手控制，“非优势”半球携带的编码可能反而更多。
- 内容: 一名颈髓损伤者通过尝试双手动作同时控制两个光标，电极阵列在两侧中央前回同步记录。只用运动非优势半球校准的解码器，成功率与使用双侧半球相当；只用优势半球则明显较差。离线分析表明，双侧记录仍能改善双手脑机接口的表现。
- 方法: 用双侧皮层内阵列做双光标闭环控制，比较单侧与双侧半球的解码器。
- 注: 只有一名参与者。论文许可（CC BY-NC-ND）不在本站图片许可范围内，故不展示图片。
- 论文: https://doi.org/10.64898/2026.12.09.769710 (bioRxiv preprint) doi:10.64898/2026.12.09.769710
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.09.769710v1

#### In-context calibration enables universal motor decoding across individuals, tasks and species — Mu Nan, Changmin Chen, Chenghan Xie, … Andrew F. Luo (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 猕猴, 人类, 脑模型
- 核心想法: 给解码器看几个新大脑的例子，它就能用，猴子和人都行。
- 内容: PANEA 是一个运动解码器，只需读入几次校准试次就能适应新的大脑，无需改动自身权重。它只用猕猴运动记录和模拟轨迹训练，却能直接用于没见过的猕猴、新的运动部位，以及人类的运动想象。仅凭十次校准试次，它在全部九项离线速度基准上排名第一，校准耗时不到 2 秒。
- 方法: 用上下文估计器从校准试次推断每个记录单元的功能，再由时间解码器把群体活动反推为运动。
- 注: 结果来自离线基准，不是闭环控制。可与几天前发布、思路相同的 CACO 对照阅读。
- 论文: https://arxiv.org/abs/2612.49156 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.49156

#### Limb state accounts for differences between motor imagery and action in the motor cortex — Samantha N. Johnson, Milan Rybář, Charles M. Greenspon, … Nicholas G. Hatsopoulos (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 对运动皮层来说，想象伸手并不是小声版的伸手。
- 内容: 脑机接口常常依赖想象中的动作。两位脊髓不完全损伤、手臂尚有部分功能的参与者分别主动伸手、想象伸手，或由外力带动手臂。用想象训练的解码器在两种真实运动上都失效，而用主动运动和被动运动训练的解码器可以互相通用。
- 方法: 三种条件下的中心向外伸手任务，做跨条件解码和运动皮层群体分析。
- 注: 仅两名参与者。论文采用禁止演绎的许可，故未配图。
- 论文: https://doi.org/10.1073/pnas.2613739124 (Proceedings of the National Academy of Sciences) doi:10.1073/pnas.2613739124
- 页面: https://doi.org/10.1073/pnas.2613739124

#### A high-performance brain-computer interface for finger decoding and quadcopter game control in an individual with paralysis — Matthew S. Willsey, Nishal P. Shah, Donald T. Avansino, Nick V. Hahn … Jaimie M. Henderson (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 解码的不是光标而是手指，让人重新和朋友一起玩游戏。
- 内容: 一位四肢瘫痪受试者连续控制三组手指（共四个自由度），每分钟命中 76 个目标。随后他用手指位置驾驶虚拟四旋翼飞行器穿越障碍赛道，这是他最想恢复的活动，并带来了娱乐感与社交连接感。
- 方法: 皮层内 BCI 分别解码三组手指，再把手指位置映射为游戏操作。
- 论文: https://doi.org/10.1038/s41591-024-03341-8 (Nature Medicine) doi:10.1038/s41591-024-03341-8
- 页面: https://pubmed.ncbi.nlm.nih.gov/39833405/

#### CONVOY Study: Neuralink robotic-arm control — Neuralink; Barrow Neurological Institute (2025)
- 类型: 临床试验 · 方式: 侵入式 · 系统: 人类, 机器人与身体
- 核心想法: 同一个光标植入物，现在驱动一只真实的机械臂。
- 内容: Neuralink 于 2024 年 11 月启动 CONVOY 研究，检验植入 Telepathy 的受试者能否用意念控制辅助机械臂。2025 年 11 月，Barrow 神经研究所发布了受试者用意念操控机械臂的视频；2026 年 12 月 Neuralink 又发布了“以机械臂具身恢复身体自主”的进展。
- 注: 来自公司与医院的报道，属于试验性研究；尚无同行评审结果。
- 视频: https://www.youtube.com/watch?v=efeABhKBKg4
- 页面: https://neuralink.com/updates/convoy-study-launch/

#### From monkeys to humans: observation-based EMG brain-computer interface decoders for humans with paralysis — Fabio Rizzoglio, Ege Altan, Xuan Ma, Kevin L. Bodkin … Lee E. Miller (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类, 猕猴
- 核心想法: 借猴子的肌肉，当作瘫痪者解码器的训练目标。
- 内容: 瘫痪的脑机接口用户无法产生肌肉活动，研究者便训练解码器，用人的运动皮层活动去预测猴子的肌电。另一种做法是：先完全用猴子数据训练肌电解码器，再用典型相关分析对齐低维潜在动力学，把它迁移给人类用户。
- 方法: 人类皮层内 BCI 与猴子在相似动作中的记录；直接解码与 CCA 对齐的潜在空间迁移。
- 注: 在 Digital Neural Transfer 中以 rizzoglio2022（bioRxiv 预印本）收录。
- 论文: https://doi.org/10.1088/1741-2552/ad038e (Journal of Neural Engineering) doi:10.1088/1741-2552/ad038e
- 页面: https://pubmed.ncbi.nlm.nih.gov/37844567/

#### High performance communication by people with paralysis using an intracortical brain-computer interface — Chethan Pandarinath, Paul Nuyujukian, Christine H. Blabe, Brittany L. Sorice … Jaimie M. Henderson (2017)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 靠运动皮层“指点点击”打字，第一次快到真正有用。
- 内容: 三位 BrainGate 瘫痪受试者通过解码光标的移动与点击来打字。打字速度比以往的皮层内脑机接口快 1.4–4.2 倍，信息吞吐量高 2.2–4.0 倍。
- 方法: 基于此前临床前与临床研究的皮层内光标解码器，在打字任务中测试。
- 论文: https://doi.org/10.7554/eLife.18554 (eLife) doi:10.7554/eLife.18554
- 视频: https://www.youtube.com/watch?v=9oka8hqsOzg
- 页面: https://pubmed.ncbi.nlm.nih.gov/28220753/

#### High-performance neuroprosthetic control by an individual with tetraplegia — Jennifer L. Collinger, Brian Wodlinger, John E. Downey, Wei Wang … Andrew B. Schwartz (2013)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类, 机器人与身体
- 核心想法: 从运动皮层获得七维机械臂控制，几天就能上手。
- 内容: 一位 52 岁的四肢瘫痪女性在运动皮层植入两枚 96 通道阵列，学习控制七自由度的仿人机械臂。训练第二天她就能自由移动机械臂；13 周后，伸手任务成功率达 91.6%（随机水平 6.2%），完成时间从 148 秒降到 112 秒。
- 方法: 运动皮层两枚 96 通道皮层内阵列；13 周七维机械臂控制训练。
- 论文: https://doi.org/10.1016/S0140-6736(12)61816-9 (The Lancet) doi:10.1016/S0140-6736(12)61816-9
- 视频: https://www.youtube.com/watch?v=76lIQtE8oDY
- 页面: https://pubmed.ncbi.nlm.nih.gov/23253623/

#### Reach and grasp by people with tetraplegia using a neurally controlled robotic arm — Leigh R. Hochberg, Daniel Bacher, Beata Jarosiewicz, Nicolas Y. Masse … John P. Donoghue (2012)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类, 机器人与身体
- 核心想法: 受伤多年后，几十个神经元仍能操控机械臂在三维空间中移动。
- 内容: 两位长期四肢瘫痪者利用 96 通道阵列记录到的少量运动皮层神经元信号，操控机械臂完成三维伸手与抓握。其中一位已植入五年的受试者用机械臂拿起瓶子喝到了咖啡。
- 方法: BrainGate2 试验；M1 中的 96 通道阵列驱动机械臂与机械手。
- 注: 机械臂动作比健全人慢，也不如其精准。
- 论文: https://doi.org/10.1038/nature11076 (Nature) doi:10.1038/nature11076
- 视频: https://www.youtube.com/watch?v=ogBX18maUiM
- 页面: https://pubmed.ncbi.nlm.nih.gov/22596161/

#### Neuronal ensemble control of prosthetic devices by a human with tetraplegia — Leigh R. Hochberg, Mijail D. Serruya, Gerhard M. Friehs, Jon A. Mukand … John P. Donoghue (2006)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 瘫痪多年后，想象中的手部动作依然驱动运动皮层，足以移动一个光标。
- 内容: BrainGate 的第一位受试者 MN 在脊髓损伤三年后，于初级运动皮层植入了 96 通道微电极阵列。解码出的放电活动成为一个“神经光标”：他能边聊天边打开模拟邮件、操作电视，还能控制假手开合。
- 方法: 初级运动皮层 96 通道微电极阵列；解码器把群体放电转换为光标与设备控制。
- 注: 单一受试者；BrainGate 临床试验的奠基性人体论文。
- 论文: https://doi.org/10.1038/nature04970 (Nature) doi:10.1038/nature04970
- 页面: https://pubmed.ncbi.nlm.nih.gov/16838014/

### 语音与手写

恢复说话、内言与书写的神经假体。

#### A 72-Hour Engineering Sprint for Translating Thought to Speech — Neuralink (2026)
- 类型: 演示 · 方式: 侵入式 · 系统: 人类
- 核心想法: 语音脑机接口要在日常中真正好用，靠的是界面细节，而这些细节只有坐在使用者身边一起做才能发现。
- 内容: Neuralink 的工程师在一位 VOICE 研究参与者家中连续工作 72 小时，和他一起现场做原型、现场测试语音脑机接口的各种功能：自动判断用户是否想说话、不用按键就能开始和停止解码的“神经语音活动检测”；植入体信号的实时可视化；默念“Hey Neuralink”唤起 Grok 电脑操作智能体；把脑机接口听写送进任意应用的 iOS 键盘；更快的改错流程；锁屏直接开始说话；以及把合成语音直接注入通话麦克风流的电话功能。这些都围绕移动应用 Bloom 展开。
- 注: 公司 2026 年 10 月 29 日的工程博文，附有录屏；文中没有给出解码准确率或速度，VOICE 研究本身的结果仍未发表。
- 页面: https://neuralink.com/updates/72-hour-voice-hackathon/

#### Few-Shot Cross-Day Neural Decoding of Attempted Handwriting — Yue Chen, Menghan Li, Tatsuo S. Okubo (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 先在合并的多日数据上训练解码主干，再元学习一个小型输入对齐器，只用几句话就能适应新的一天。
- 内容: FALCON H2 是一个少样本解码基准：从一名被试的皮层内记录解码尝试书写，每个留出的记录日只有三句校准数据。作者把常规做法（带各记录日专属输入层的联合训练）与一种两阶段方案比较。不设专属层、直接在合并数据上训练的 GRU，在不使用任何校准标签的情况下，把语言模型解码后的词错误率从 26.99% 降到 12.10%；随后冻结主干，用 MAML 的变体元学习一个小型输入对齐器的初始化，用三句校准数据达到 7.41%。
- 方法: 不设记录日专属层的 GRU 解码器在合并数据上训练；冻结主干后用 MAML 变体优化小型输入对齐器；在 FALCON H2 上评估，每个留出记录日只有三句校准数据。
- 注: CC BY 4.0；arXiv 备注称已被 NeurIPS 2026 接收。作者自己说明只涉及一名被试和一个任务。它针对的正是手写脑机接口（willett-2021-handwriting-bci）需要反复校准的逐日漂移问题。
- 论文: https://arxiv.org/abs/2612.25948 (NeurIPS 2026)
- 代码: https://github.com/CIBR-Okubo-Lab/FALCON_H2

#### CorticAll: A Universal Intracortical Decoder For Communication BCIs — Michal Olak, Margarida Sousa, Tommaso Boccato, … Matteo Ferrante (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 人类, 脑模型
- 核心想法: 把不同的人、不同任务的稀缺植入记录汇到同一个解码器里。
- 内容: CorticAll 用一个解码器处理植入式脑机接口的四种交流方式：说话、手写、打字和光标控制。它能接受任意数量和位置的电极，用 7 名参与者、11 个数据集、四个皮层区域共 173 小时的数据做监督训练。微调后，在 8 个有可比结果的数据集中有 7 个误差低于已发表水平；新参与者仍需校准。
- 方法: 用共享的通道分词器、通道身份嵌入和交叉注意力混合器，把不同的电极阵列映射为固定大小的表征。
- 注: 一个模型兼顾四种方式会损失一些准确率。总共只有 7 名参与者。
- 论文: https://arxiv.org/abs/2612.30820 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.30820

#### Adapting Pretrained ASR Models for Brain-to-Text Decoding — Joseph T. Costello, Prateeksunder C. Pinchi, Matthew S. Willsey (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 人类, 语音与音频模型
- 核心想法: 学会“听声音”的模型，也可以学会“听”运动皮层。
- 内容: Whisper-NEURAL 把用 68 万小时音频与文本预训练的语音识别模型 Whisper 改造成能从皮层内记录读取尝试说话内容的解码器。它不再先解码音素再交给语言模型，而是端到端地从神经活动得到词语。在两个公开数据集（参与者 T15 和 T12）上，它的表现与此前高性能的级联系统相当，还可用来给候选句子重新排序，降低词错误率。
- 方法: 对预训练的编码器—解码器语音模型做领域适应，并加入辅助目标。
- 注: 作者称这些结果仍属初步。论文采用 arXiv 默认许可，故不展示图片。
- 论文: https://arxiv.org/abs/2612.37829 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.37829

#### A high-performance language neuroprosthesis using precentral gyrus activity — Zachery M. Fogg, Nicholas S. Card, Jeremy D. Yeaton, … Sergey D. Stavisky (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 人类, 语言模型
- 核心想法: 解码一个人想表达的意思，而不只是他想发出的声音。
- 内容: 一位患 ALS、有严重构音障碍的男性，左侧中央前回植入了 256 个微电极。解码器不走音素，而是把神经活动映射到语言模型的句子嵌入。这些嵌入按意义把未见过的句子和词语聚在一起，从约 12.2 万个候选句中选对的比例为 88%。在闭环使用中，他认为生成的文字在 87% 的句子试次里表达了自己的意思。
- 方法: 编码器把多电极活动映射到 LLM 句子嵌入，再由生成式解码器还原成文字。
- 注: 侵入式，仅一名参与者（BrainGate2，T15），且其语言能力完好；尚未在它真正面向的失语症患者中测试。暂无开放许可图片。
- 论文: https://arxiv.org/abs/2612.46087 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.46087

#### Beta activity gates speech production in millimeter-scale articulatory patches in the human primary motor cortex — Joshua Miles Diamond, Miles Mahon, Jacqueline Dister, … Benjamin L. Grannan (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 人类
- 核心想法: 语言运动皮层像一幅毫米级的马赛克，有一种节律守着门，直到你开口。
- 内容: 三个人在清醒开颅手术中复述句子，同时用高密度薄膜电极阵列记录运动皮层。三人都能解码出辅音的发音部位，而且这些信息分布在毫米级的小片区域里。听句子时 beta 节律较高；说话时，携带发音信息的位置 beta 下降得更多。
- 方法: 在复述句子时用高密度薄膜阵列做皮层表面记录，并解码发音部位。
- 注: 仅三名参与者，且多位作者任职于 Precision Neuroscience。“beta 是闸门”是作者的解释。许可不允许改编图片，故未配图。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.29.777036v1 (bioRxiv (preprint)) doi:10.64898/2026.12.29.777036
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.29.777036v1

#### A streaming brain-to-voice neuroprosthesis to restore naturalistic communication — Kaylo T. Littlejohn, Cheol Jun Cho, Jessie R. Liu, Alexander B. Silva … Gopala K. Anumanchipalli (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类, 语音与音频模型
- 核心想法: 语音脑机接口从“一句一句”走向“边想边说”的流式对话。
- 内容: 研究用循环神经网络转导器（RNN-T），把一位构音障碍受试者的高密度言语皮层记录变成连续流畅、大词汇量的语音，并以她受伤前的嗓音输出，每 80 毫秒解码一次。该框架同样适用于单神经元记录和肌电。
- 方法: ECoG；带隐式语音检测的流式 RNN-T 解码器。
- 论文: https://doi.org/10.1038/s41593-025-01905-6 (Nature Neuroscience) doi:10.1038/s41593-025-01905-6
- 视频: https://www.youtube.com/watch?v=MGSoKGGbbXk
- 页面: https://pubmed.ncbi.nlm.nih.gov/40164740/

#### An instantaneous voice-synthesis neuroprosthesis — Maitreyee Wairagkar, Nicholas S. Card, Tyler Singer-Clark, Xianda Hou … Sergey D. Stavisky (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类, 语音与音频模型
- 核心想法: 从“脑到文字”到“脑到声音”：边说边听见自己，还带着语调。
- 内容: 系统解码一位渐冻症男性腹侧中央前回的 256 个微电极，即时合成他的声音并提供闭环听觉反馈，而不是先转成文字。它还能解码副语言特征，让他实时改变语调，甚至唱出简短的旋律。
- 方法: 在没有真实语音标签的情况下训练解码器；合成的声音作为闭环听觉反馈即时播放。
- 注: 侵入式，1 位受试者。2026 年 bioRxiv 后续工作“Brain2voice 2.0”报告听者词错误率为 5.24%，此前最佳为 43.75%（预印本）。
- 论文: https://doi.org/10.1038/s41586-025-09127-3 (Nature) doi:10.1038/s41586-025-09127-3
- 视频: https://www.youtube.com/watch?v=JQEXpsjK40g
- 页面: https://pubmed.ncbi.nlm.nih.gov/40506548/

#### Inner speech in motor cortex and implications for speech neuroprostheses — Erin M. Kunz, Benyamin Abramovich Krasa, Foram Kamdar, Donald T. Avansino … Francis R. Willett (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 如果语音脑机接口能“听到”你的内心声音，它就需要一把锁，这篇论文造了一把。
- 内容: 对四位受试者的多单元记录显示，内言（心里默念）在运动皮层中有稳健的表征，想象中的句子可以被实时解码。内言与尝试说话高度相关，但可沿一个“运动意图”维度区分；在序列回忆和计数任务中，部分自由内言也能被解码。作者还展示了防止语音脑机接口意外解码私人内言的方法。
- 方法: 运动皮层多单元记录；实时解码想象中的句子；防止意外解码的保护机制。
- 注: 侵入式，4 位受试者；引出的心理隐私问题见“社会”领域。
- 论文: https://doi.org/10.1016/j.cell.2025.06.015 (Cell) doi:10.1016/j.cell.2025.06.015
- 页面: https://pubmed.ncbi.nlm.nih.gov/40816265/

#### A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages — Alexander B. Silva, Jessie R. Liu, Sean L. Metzger, Ilina Bhaya-Grossman … Edward F. Chang (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类, 语言模型
- 核心想法: 嘴部运动编码跨语言共享，所以一个解码器能说两种语言。
- 内容: 一位西班牙语–英语双语者因声道与肢体瘫痪无法说话，研究者把他的 ECoG 解码成两种语言的句子，而且不需要他事先指定语言。解码依赖两种语言共享的发音表征，用一种语言记录的数据还能提升另一种语言的解码。
- 方法: ECoG；英西共享的音节分类器，加两种语言各自的语言模型。
- 论文: https://doi.org/10.1038/s41551-024-01207-5 (Nature Biomedical Engineering) doi:10.1038/s41551-024-01207-5
- 页面: https://pubmed.ncbi.nlm.nih.gov/38769157/

#### An Accurate and Rapidly Calibrating Speech Neuroprosthesis — Nicholas S. Card, Maitreyee Wairagkar, Carrina Iacobacci, Xianda Hou … David M. Brandman (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 第一天就能用、之后几个月天天能聊天的语音脑机接口。
- 内容: 一位 45 岁的渐冻症男性在左侧腹侧中央前回植入四枚阵列（256 个电极）。使用第一天，仅用 30 分钟校准，50 词词表准确率就达到 99.6%；第二天 12.5 万词大词表达到 90.2%。8.4 个月内准确率保持在 97.5%，他用它进行了超过 248 小时的对话，速度约每分钟 32 词。
- 方法: 四枚微电极阵列（256 个电极）；解码出的词显示在屏幕上，并用他患病前的声音朗读。
- 注: 侵入式，1 位受试者（Casey Harrell）；UC Davis 神经假体实验室，BrainGate2。
- 论文: https://doi.org/10.1056/NEJMoa2314132 (The New England Journal of Medicine) doi:10.1056/NEJMoa2314132
- 视频: https://www.youtube.com/watch?v=thPhBDVSxz0
- 页面: https://pubmed.ncbi.nlm.nih.gov/39141853/

#### Representation of internal speech by single neurons in human supramarginal gyrus — Sarah K. Wandelt, David A. Bjånes, Kelsie Pejsa, Brian Lee … Richard A. Andersen (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 内言也能在运动皮层之外被读出，来自一个与语音编码相关的脑区。
- 内容: 两位四肢瘫痪受试者在缘上回（SMG）和初级体感皮层植入电极，在心里默念 6 个词和 2 个假词。SMG 神经元同时表征内言与出声说话；在线内言解码对两人分别达到 79% 和 23% 的准确率（随机 12.5%），而 S1 只对出声说话有反应。
- 方法: SMG 与 S1 的微电极阵列；单神经元调谐分析与线性分类器，离线与在线。
- 注: 侵入式，2 位受试者，8 词词表；加州理工 Andersen 实验室。
- 论文: https://doi.org/10.1038/s41562-024-01867-y (Nature Human Behaviour) doi:10.1038/s41562-024-01867-y
- 页面: https://pubmed.ncbi.nlm.nih.gov/38740984/

#### A high-performance neuroprosthesis for speech decoding and avatar control — Sean L. Metzger, Kaylo T. Littlejohn, Alexander B. Silva, David A. Moses … Edward F. Chang (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类, 语音与音频模型
- 核心想法: 脑机接口还回来的不只是文字，还有声音和一张脸。
- 内容: 一位四肢与发声严重瘫痪的女性，其皮层表面高密度记录同时驱动三种输出：文字（中位每分钟 78 词，词错误率 25%）、模仿她受伤前嗓音的合成语音，以及能说话、也能做非言语表情的面部数字人。解码器训练不到两周就达到高性能。
- 方法: 言语皮层表面高密度 ECoG；深度学习模型分别输出文字、语音和数字人动画。
- 注: 侵入式，1 位受试者（Ann）。
- 论文: https://doi.org/10.1038/s41586-023-06443-4 (Nature) doi:10.1038/s41586-023-06443-4
- 视频: https://www.youtube.com/watch?v=vL7yMn6kiMg
- 页面: https://pubmed.ncbi.nlm.nih.gov/37612505/

#### A high-performance speech neuroprosthesis — Francis R. Willett, Erin M. Kunz, Chaofei Fan, Donald T. Avansino … Jaimie M. Henderson (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 一小块皮层的神经元放电，就足以支持大词汇量的语音解码。
- 内容: 一位因渐冻症（ALS）已无法清晰说话的受试者，借助皮层内阵列把尝试说话转成文字。50 词词表的词错误率为 9.1%，12.5 万词大词表为 23.8%，速度每分钟 62 词，是此前纪录的 3.4 倍。
- 方法: 皮层内微电极阵列；把尝试说话解码为文字，并结合语言模型。
- 注: 侵入式，1 位受试者（T12）。
- 论文: https://doi.org/10.1038/s41586-023-06377-x (Nature) doi:10.1038/s41586-023-06377-x
- 页面: https://pubmed.ncbi.nlm.nih.gov/37612500/

#### High-performance brain-to-text communication via handwriting — Francis R. Willett, Donald T. Avansino, Leigh R. Hochberg, Jaimie M. Henderson, Krishna V. Shenoy (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 复杂的曲线动作比直线光标更好解码，所以与其“指点”，不如“书写”。
- 内容: 一位因脊髓损伤手部瘫痪的受试者想象自己在写字，循环神经网络把运动皮层活动实时解码成文字。他每分钟打出 90 个字符，在线原始准确率 94.1%（离线加自动纠错超过 99%），接近同龄人用智能手机打字的速度（每分钟 115 字符）。
- 方法: 运动皮层皮层内记录；循环神经网络解码尝试书写的动作。
- 注: 侵入式，1 位受试者（T5）。
- 论文: https://doi.org/10.1038/s41586-021-03506-2 (Nature) doi:10.1038/s41586-021-03506-2
- 视频: https://www.youtube.com/watch?v=mLF7B1Bwi4E
- 页面: https://pubmed.ncbi.nlm.nih.gov/33981047/

#### Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria — David A. Moses, Sean L. Metzger, Jessie R. Liu, Gopala K. Anumanchipalli … Edward F. Chang (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 第一次直接从一个不能说话的人的皮层中解码出词句。
- 内容: 一位脑干卒中后失去构音能力的男性，在言语感觉运动皮层表面植入了高密度 ECoG 阵列。在 48 次、共 22 小时的记录中（50 词词表），系统以每分钟 15.2 词的中位速度实时解码句子，词错误率 25.6%，信号在 81 周内保持稳定。
- 方法: 硬膜下高密度 ECoG；深度学习检测与分类词语，加下一词预测语言模型。
- 论文: https://doi.org/10.1056/NEJMoa2027540 (The New England Journal of Medicine) doi:10.1056/NEJMoa2027540
- 视频: https://www.youtube.com/watch?v=Jvhnp2AETNY
- 页面: https://pubmed.ncbi.nlm.nih.gov/34260835/

### 脑–脊髓与运动恢复

把大脑与身体重新连接起来的数字桥接。

#### Walking naturally after spinal cord injury using a brain-spine interface — Henri Lorach, Andrea Galvez, Valeria Spagnolo, Felix Martel … Grégoire Courtine (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 从皮层读出走路的意图，再把它写进损伤下方的脊髓。
- 内容: 一座“数字桥梁”把全植入式皮层记录与腰段脊髓硬膜外刺激连在一起，让一位慢性四肢瘫痪的男性能自然地站立、行走、上楼梯、穿越复杂地形。系统几分钟即可校准，一年内（包括在家使用）保持稳定；借助它康复后，即使关掉系统，他也能拄拐行走。
- 方法: 全植入式皮层记录，实时调节硬膜外脊髓刺激。
- 注: 侵入式，1 位受试者（Gert-Jan Oskam）。
- 论文: https://doi.org/10.1038/s41586-023-06094-5 (Nature) doi:10.1038/s41586-023-06094-5
- 视频: https://www.youtube.com/watch?v=dfDatjPZjJU
- 页面: https://pubmed.ncbi.nlm.nih.gov/37225984/

#### Restoration of reaching and grasping movements through brain-controlled muscle stimulation in a person with tetraplegia: a proof-of-concept demonstration — A. Bolu Ajiboye, Francis R. Willett, Daniel R. Young, William D. Memberg … Robert F. Kirsch (2017)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 不是机械臂，而是被大脑指令重新唤醒的自己的手臂。
- 内容: 一位 C4 脊髓损伤的 53 岁男性在运动皮层植入两枚阵列，几个月后又在手臂植入 36 个经皮电极。他用自己的皮层信号驱动功能性电刺激，指挥自己瘫痪的手臂和手完成单关节及多关节协调动作。
- 方法: BrainGate2 皮层内 BCI，加植入式功能性电刺激和电动手臂支架。
- 论文: https://doi.org/10.1016/S0140-6736(17)30601-3 (The Lancet) doi:10.1016/S0140-6736(17)30601-3
- 页面: https://pubmed.ncbi.nlm.nih.gov/28363483/

#### Restoring cortical control of functional movement in a human with quadriplegia — Chad E. Bouton, Ammar Shaikhouni, Nicholas V. Annetta, Marcia A. Bockbrader … Ali R. Rezai (2016)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 绕过受损脊髓的电子“神经旁路”。
- 内容: 机器学习解码器把一位颈髓损伤男性的运动皮层活动，转换为前臂高分辨率神经肌肉电刺激袖套的刺激模式。他实现了对六种腕部与手部动作以及单指动作的连续皮层控制；使用系统时，运动功能从 C5–C6 水平提升到 C7–T1 水平。
- 方法: 运动皮层慢性皮层内阵列；机器学习解码器驱动定制的神经肌肉电刺激系统。
- 注: 侵入式，1 位受试者（Ian Burkhart）；Battelle 与俄亥俄州立大学。
- 论文: https://doi.org/10.1038/nature17435 (Nature) doi:10.1038/nature17435
- 视频: https://www.youtube.com/watch?v=60fAjaRfwnU
- 页面: https://pubmed.ncbi.nlm.nih.gov/27074513/

### 非侵入式脑机接口

无需手术的 EEG、MEG 与可穿戴接口。

#### A generic non-invasive neuromotor interface for human-computer interaction — Patrick Kaifosh, Thomas R. Reardon, CTRL-labs at Reality Labs (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 不在大脑而在手腕读取运动指令，并让它适用于所有人。
- 内容: Meta 的 CTRL-labs 打造了表面肌电腕带，并从数千名参与者收集训练数据，训练出无需单独校准、可跨人泛化的解码器。测试用户在连续导航任务中每秒命中 0.66 个目标，离散手势每秒识别 0.88 次，手写速度达每分钟 20.9 词。
- 方法: 表面肌电腕带；大规模数据采集；面向手势、光标与手写的通用深度解码器。
- 注: 读取的是外周神经–肌肉信号而非脑活动；作为消费级非侵入神经输入的代表收录。
- 论文: https://doi.org/10.1038/s41586-025-09255-w (Nature) doi:10.1038/s41586-025-09255-w
- 页面: https://pubmed.ncbi.nlm.nih.gov/40702190/

#### EEG-based brain-computer interface enables real-time robotic hand control at individual finger level — Yidan Ding, Chalisa Udompanyawit, Yisha Zhang, Bin He (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 机器人与身体
- 核心想法: 头皮 EEG 也能控制到单根手指，这曾是植入式接口的专利。
- 内容: 21 位有经验的健全脑机接口用户通过执行或想象手指动作，控制机械手的单根手指。经过微调的深度网络实时解码头皮 EEG，两指运动想象准确率 80.56%，三指 60.61%。
- 方法: 单指运动执行与运动想象；深度神经网络解码器并做微调。
- 论文: https://doi.org/10.1038/s41467-025-61064-x (Nature Communications) doi:10.1038/s41467-025-61064-x
- 页面: https://pubmed.ncbi.nlm.nih.gov/40588517/

#### Control of a two-dimensional movement signal by a noninvasive brain-computer interface in humans — Jonathan R. Wolpaw, Dennis J. McFarland (2004)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 不开刀也能多维控制：算法和用户相互适应。
- 内容: 借助头皮 EEG 节律和自适应算法，包括脊髓损伤者在内的受试者实现了二维点到点的光标控制。其移动时间、精度和准确率与当时猴子侵入式脑机接口的报告相当。
- 方法: 头皮 EEG，配合自适应算法，聚焦每个人最能控制的特征。
- 论文: https://doi.org/10.1073/pnas.0403504101 (PNAS) doi:10.1073/pnas.0403504101
- 页面: https://pubmed.ncbi.nlm.nih.gov/15585584/

#### Talking off the top of your head: toward a mental prosthesis utilizing event-related brain potentials — L. A. Farwell, E. Donchin (1988)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 仅凭注意力，以头皮电位的形式，就能拼出单词。
- 内容: 最早的 P300 拼写器：字母矩阵按行列闪烁，被注意的字母诱发的 P300 脑电反应从头皮 EEG 中读出，用来选中这个字母。论文提出把事件相关电位当作无需运动的交流“心智假体”。
- 方法: 字符矩阵按行列闪烁；从 EEG 中检测被注意字符诱发的 P300。
- 注: 非侵入式脑机接口拼写的奠基论文；无可用的开放图片。
- 论文: https://doi.org/10.1016/0013-4694(88)90149-6 (Electroencephalography and Clinical Neurophysiology) doi:10.1016/0013-4694(88)90149-6
- 页面: https://doi.org/10.1016/0013-4694(88)90149-6

### 设备、公司与临床试验

植入设备、平台，以及检验它们的临床研究。

#### Blackrock Neurotech — Blackrock Neurotech (2026)
- 类型: 设备与产品 · 方式: 侵入式 · 系统: 人类
- 核心想法: 大多数里程碑式脑机接口论文背后那层不显眼的硬件。
- 内容: Blackrock Neurotech 生产基于 Utah 阵列的记录硬件，大多数学术界皮层内脑机接口研究都在用它，包括 BrainGate 和匹兹堡的触觉反馈研究。公司称已有 19 年以上的人体研究，装备了 1,000 多个实验室。
- 注: 来自公司页面；数字为公司自报。
- 视频: https://www.youtube.com/watch?v=EZRidin6wZY
- 页面: https://blackrockneurotech.com/

#### Telepathy | Neuralink — Neuralink (2026)
- 类型: 临床试验 · 方式: 侵入式 · 系统: 人类
- 核心想法: 想象手部动作就能控制电脑，现在正从可行性研究走向关键性试验。
- 内容: Telepathy 是 Neuralink 的试验性植入设备（N1 植入体，由 R1 手术机器人植入），让瘫痪者用意念控制电脑。试验页面列出了在加拿大、英国和美国进行的早期可行性研究，以及 2026 年 11 月获 FDA 批准、面向渐冻症成人的 LINK 关键性研究，Neuralink 称其为美国首个植入式脑机接口关键性试验；公司报告其可行性研究中已有 30 多位受试者接受植入。
- 方法: 运动皮层中带数千电极细丝的无线植入体；通过想象手部动作校准光标控制。
- 注: 来自公司页面；Neuralink 设备属于试验性产品，未获 FDA 批准。受试者人数与速度（如“超过 10 BPS”）均为公司自报，未经同行评审。
- 视频: https://www.youtube.com/watch?v=ugflD5MQjZQ
- 页面: https://neuralink.com/trials/device-control/

#### Introducing Merge Labs — Merge Labs (2026)
- 类型: 项目与计划 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 押注未来的高带宽脑机接口是分子的、声学的，而不是电极的。
- 内容: 由 Sam Altman 联合创立的 Merge Labs 于 2026 年 1 月公开亮相，种子轮由 OpenAI 领投。它的目标是“用分子而不是电极与神经元连接”，并“用超声等可深达脑部的方式收发信息”，避免向脑组织植入器件。
- 注: 公司公告，尚未公开设备或数据。“侵入性更低”是公司自己的说法；分子方案可能需要基因递送。
- 视频: https://www.youtube.com/watch?v=pikqK66AM_8
- 页面: https://merge.io/blog

#### Paradromics and University of Michigan Complete First Connexus BCI Implantation — Paradromics; University of Michigan Health (2026)
- 类型: 临床试验 · 方式: 侵入式 · 系统: 人类
- 核心想法: 一款为言语恢复设计的高通道无线植入物进入人体试验。
- 内容: Connect-One 早期可行性研究的第一位受试者，一位因运动神经元病而说话困难的密歇根女性，植入了 Paradromics 的 Connexus 脑机接口（一种植入式高密度微电极阵列）。研究将评估其长期用于恢复言语和控制电脑的效果；据报道，FDA 于 2025 年 11 月批准了试验性器械豁免。
- 注: 试验性器械；来自公司新闻稿，目前仅一位受试者。
- 页面: https://paradromics.com/news/paradromics-completes-first-human-brain-computer-interface-bci-implantation/

#### China's Beinao No.1 BCI System Completes 16 Implantations, Nationwide Hospital Trials Planned for 2027 — Academic Divisions of the Chinese Academy of Sciences (news) (2026)
- 类型: 临床试验 · 方式: 侵入式 · 系统: 人类, 机器人与身体
- 核心想法: 中国国家支持的脑机接口项目，正从首批植入走向医院推广。
- 内容: 北京研发的半侵入式脑机接口“北脑一号”已完成 16 例植入，最长超过一年，报告累计运行逾 55,000 小时；患者已能用意念操控机械臂。2026 年计划再植入 36 例，“北脑二号”将于 2026 年下半年进入临床验证，2027 年计划在三甲医院试点应用。
- 注: 新闻报道，引用《北京日报》与院士发言；未经同行评审；无可用开放图片。
- 页面: https://english.casad.cas.cn/newsroom/ma/202607/t20260706_1176268.html

#### Neuralink Completes First Surgery of LINK Pivotal Study — Neuralink (2026)
- 类型: 临床试验 · 方式: 侵入式 · 系统: 人类
- 核心想法: 植入式脑机接口从可行性研究走向可以支持审批的关键性试验。
- 内容: Neuralink 宣布，其 LINK 关键性试验（NCT07990801）的首位参与者已接受植入。该研究招募肌萎缩侧索硬化（ALS）患者，考察用意念控制电脑。手术由迈阿密瘫痪治疗计划和迈阿密大学米勒医学院的外科医生完成，该中心此前已在早期可行性研究中做过 10 例 Neuralink 植入。
- 方法: 公司公告：已注册的关键性试验完成首例手术。
- 注: 公司自行报告，尚无结果数据。设备介绍见 neuralink-2026-telepathy-device-control。
- 页面: https://neuralink.com/updates/neuralink-completes-first-surgery-of-link-pivotal-study/

#### Layer 7-T cortical interface: FDA 510(k) clearance — Precision Neuroscience (2025)
- 类型: 设备与产品 · 方式: 侵入式 · 系统: 人类
- 核心想法: 像薄膜一样贴在皮层上的脑接口，获准临时使用。
- 内容: FDA 通过 510(k) 途径（K242618，2025 年 3 月 30 日决定）批准了 Precision Neuroscience 的 Layer 7-T：一种贴在脑表面、不刺入组织的薄膜皮层电极阵列。Precision 称它是可取出、可升级的脑机接口的一部分，并报告已有 100 多位临床研究患者接受植入。
- 注: 以皮层电极获批，仅限短期使用；完整的无线脑机接口仍属试验性。患者人数为公司自报。
- 页面: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K242618

#### Brain-computer interface HID reference for connecting to Apple platforms — Apple (2025)
- 类型: 工具与方法 · 系统: 人类
- 核心想法: 脑机接口成为操作系统里一个普通的输入设备，就像键盘一样。
- 内容: Apple 的这份参考规范告诉脑机接口厂商，如何让设备以“人机接口设备”（HID）的身份连接 iPhone 或 iPad，使“切换控制”和“辅助触控”等系统辅助功能把神经信号当作专门的无障碍输入。描述符可发送按键、指针移动和自定义神经数据，并支持双向通信，让脑机接口根据上下文切换解码模型。2025 年 8 月，Synchron 用它演示了第一台用意念控制的 iPad。
- 注: 这是平台标准而非研究；任何植入式或外置脑机接口厂商都能使用。
- 视频: https://www.youtube.com/watch?v=YK8r5vdpozA
- 页面: https://developer.apple.com/documentation/accessibility/brain-computer-interface-hid-reference-for-connecting-to-apple-platforms

#### Synchron Announces Brain Computer Interface Chat Feature Powered by OpenAI — Synchron (2024)
- 类型: 演示 · 方式: 侵入式 · 系统: 人类, 语言模型
- 核心想法: 当每一次选择都很费力时，让语言模型提议、由大脑来挑选。
- 内容: Synchron 推出了基于 OpenAI 模型的聊天功能：在发消息时为脑机接口用户提供可选的回复建议，可以结合文字、语音和图片作为上下文。2023 年 8 月植入的 64 岁渐冻症患者 Mark 说，它让他“有几种不同的回复方式可选”；公司称不会与 OpenAI 共享任何脑数据。
- 注: 来自公司公告与媒体报道；当大模型替脑机接口用户起草话语时，作者身份与自主性成为问题。
- 页面: https://www.cnbc.com/2024/07/16/neuralink-rival-synchron-is-using-openai-models-to-power-chat-feature.html

#### Synchron COMMAND early feasibility study — Synchron (2024)
- 类型: 临床试验 · 方式: 侵入式 · 系统: 人类
- 核心想法: 安全第一：六个人植入脑机接口一年，未出现严重器械伤害。
- 内容: COMMAND 是 FDA 批准的首个永久植入式脑机接口试验性器械豁免（IDE）研究，对六位严重瘫痪者在植入 Stentrode 后随访 12 个月。六人全部达到主要终点：未出现导致死亡或永久性残疾加重的器械相关严重不良事件；植入定位据报 20 分钟内完成且准确。数据在 2024 年神经外科医师大会上发布。
- 注: 公司报告并在会议上发布的结果，尚非同行评审论文。
- 页面: https://www.healio.com/news/neurology/20241004/no-serious-adverse-events-reported-with-synchron-braincomputer-interface-at-12-months

#### Motor neuroprosthesis implanted with neurointerventional surgery improves capacity for activities of daily living tasks in severe paralysis: first in-human experience — Thomas J. Oxley, Peter E. Yoo, Gil S. Rind, Stephen M. Ronayne … Nicholas L. Opie (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 不在颅骨上开孔，而是经血管到达大脑。
- 内容: 两位渐冻症患者植入了 Synchron 的 Stentrode：一种经静脉送入、贴近运动皮层的上矢状窦内支架电极阵列，无需开颅。配合眼动仪，用尝试动作产生的“点击”让他们能发短信、网购、管理财务；打字速度分别为每分钟 13.81 和 20.10 个正确字符，点击准确率约 93%。
- 方法: 血管内支架电极阵列；无线传输的类 ECoG 信号被解码为鼠标点击。
- 注: 侵入式但创伤较小（血管内）；2 位受试者。
- 论文: https://doi.org/10.1136/neurintsurg-2020-016862 (Journal of NeuroInterventional Surgery) doi:10.1136/neurintsurg-2020-016862
- 视频: https://www.youtube.com/watch?v=7Fiaew7nDmE
- 页面: https://pubmed.ncbi.nlm.nih.gov/33115813/

## 脑刺激与写入

双向接口的另一半：向大脑写入。视觉与听觉假体、触觉反馈、自适应脑深部刺激、解码神经反馈、记忆与梦境工程、TMS、聚焦超声与光遗传写入。

### 视觉假体

在视觉皮层诱发光点、形状与字母。

#### Orion Visual Cortical Prosthesis System — Cortigent (formerly Second Sight) (2026)
- 类型: 设备与产品 · 方式: 侵入式 · 系统: 人类
- 核心想法: 完全绕过眼睛：摄像头输入，皮层输出。
- 内容: Orion 由可穿戴摄像头、外部处理器、无线植入体和贴在视觉皮层上的 60 电极阵列组成，旨在绕过眼睛和视神经产生有用的视觉。Cortigent 称其已完成为期六年的美国早期可行性研究，并获 FDA“突破性器械”认定；它延续了 Argus II 视网膜假体（植入超过 350 例，2011–2019 年上市）的经验。
- 注: 来自公司页面；尚未获准商业销售。
- 页面: https://cortigent.com/

#### Feasibility of cortical visual neuroprostheses for mobility in blind individuals — Leili Soo, Roberto Morollón Ruiz, Adrián Villamarin-Ortiz, … Eduardo Fernández (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 人工视觉必须在走动时也管用，初步迹象表明可以。
- 内容: 三位视觉皮层植入 100 电极阵列的盲人志愿者，不只坐着，也在行走中接受了测试。诱发光点所需的电流在坐着和行走时没有显著差别，而且可以在行走中由神经活动估计出来。多次练习后，他们借助光点找路时走得更快了。
- 方法: 测量坐、站、走时的光幻视阈值，并在皮层刺激引导下完成受控导航任务。
- 注: 仅三名参与者，任务受控，属于可行性结果（NCT02983370）。暂无开放许可图片。
- 论文: https://doi.org/10.1088/1741-2552/aec591 (Journal of Neural Engineering) doi:10.1088/1741-2552/aec591
- 页面: https://pubmed.ncbi.nlm.nih.gov/43071988/

#### Subretinal Photovoltaic Implant to Restore Vision in Geographic Atrophy Due to AMD — Frank G. Holz, Yannick Le Mer, Mahiul M. K. Muqit, Lars-Olof Hattenbach … José-Alain Sahel (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 不用导线，用红外光把图像写进残存的视网膜。
- 内容: PRIMA 由无线视网膜下光伏植入体和向其投射近红外光的眼镜组成。在 38 位年龄相关性黄斑变性导致地图样萎缩的患者中，12 个月时接受评估的 32 人里有 26 人（81%）视力获得有临床意义的提升；19 人共发生 26 起严重不良事件，多数在两个月内缓解。Science Corporation 于 2026 年 7 月宣布 PRIMA 获欧洲上市批准。
- 方法: 开放标签多中心单组试验（PRIMAvera）；在 6 和 12 个月时比较戴与不戴眼镜的视力。
- 注: 作用于视网膜而非皮层；由 Science Corporation 资助。欧洲批准为公司公告；截至 2026 年未获 FDA 批准。
- 论文: https://doi.org/10.1056/NEJMoa2501396 (The New England Journal of Medicine) doi:10.1056/NEJMoa2501396
- 页面: https://pubmed.ncbi.nlm.nih.gov/41124203/

#### Neuralink Receives Breakthrough Device Designation for Blindsight — Neuralink (2024)
- 类型: 设备与产品 · 方式: 侵入式 · 系统: 人类
- 核心想法: 同一套细丝电极平台，从读取运动皮层转向写入视觉皮层。
- 内容: Blindsight 是 Neuralink 计划中的视觉皮层植入物，面向视力障碍者，目标是“让失去视力的人重见光明”。FDA 于 2024 年 9 月授予其“突破性器械”认定；截至 2026 年 12 月，Neuralink 的试验页面没有列出 Blindsight 研究，也未宣布首例人体植入。
- 注: 仅为公司公告，没有公开数据。“突破性器械”认定不等于批准；公开表态中的时间表多次推迟。
- 视频: https://www.youtube.com/watch?v=FASMejN_5gs
- 页面: https://neuralink.com/updates/neuralink-receives-breakthrough-device-designation-for-blindsight/

#### Visual percepts evoked with an intracortical 96-channel microelectrode array inserted in human occipital cortex — Eduardo Fernández, Arantxa Alfaro, Cristina Soto-Sánchez, Pablo Gonzalez-Lopez … Richard A. Normann (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 一个电极一个电极地把光点写进视觉皮层，开始拼出字母。
- 内容: 一位 57 岁的全盲女性在视觉皮层植入 96 电极 Utah 阵列，为期六个月。单电极刺激阈值平均 66.8 μA 且保持稳定；多电极同时刺激可降低阈值并诱发可区分的光幻视，让她辨认出部分字母和物体轮廓。植入与取出均无并发症。
- 方法: 经枕叶 Utah 阵列进行皮层内微刺激；用心理物理方法测绘光幻视。
- 注: 侵入式，1 位受试者（Berna Gómez）；西班牙米格尔·埃尔南德斯大学与犹他大学合作。
- 论文: https://doi.org/10.1172/JCI151331 (Journal of Clinical Investigation) doi:10.1172/JCI151331
- 页面: https://pubmed.ncbi.nlm.nih.gov/34665780/

#### Dynamic Stimulation of Visual Cortex Produces Form Vision in Sighted and Blind Humans — Michael S. Beauchamp, Denise Oswalt, Ping Sun, Brett L. Foster … Daniel Yoshor (2020)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 像在别人手心写字一样，在皮层上“写”出字母。
- 内容: 研究者没有像像素那样同时点亮许多光幻视，而是按动态顺序刺激电极，在视觉皮层上“描画”形状。视力正常和失明的受试者都能认出与大脑视觉空间地图相符的字母形状，失明受试者每分钟最多识别 86 个形状。
- 方法: 按动态顺序刺激视觉皮层电极，描出形状，由受试者报告所见。
- 论文: https://doi.org/10.1016/j.cell.2020.04.033 (Cell) doi:10.1016/j.cell.2020.04.033
- 视频: https://www.youtube.com/watch?v=PYsq5r3-elg
- 页面: https://pubmed.ncbi.nlm.nih.gov/32413298/

#### Shape perception via a high-channel-count neuroprosthesis in monkey visual cortex — Xing Chen, Feng Wang, Eduardo Fernandez, Pieter R. Roelfsema (2020)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 猕猴
- 核心想法: 把视觉假体扩展到上千通道，字母就出现了。
- 内容: 在猴子 V1 和 V4 区植入的 1024 通道假体，在数百个电极上诱发了光幻视，位置与受刺激神经元的感受野一致。同时刺激多个电极形成的图案，猴子能立刻认出是简单形状、运动或字母。
- 方法: V1 与 V4 共 1024 个电极；电微刺激并用行为报告检验。
- 注: 动物研究；无可用的开放图片。
- 论文: https://doi.org/10.1126/science.abd7435 (Science) doi:10.1126/science.abd7435
- 视频: https://www.youtube.com/watch?v=Jw-og-3-eTI
- 页面: https://pubmed.ncbi.nlm.nih.gov/33273097/

### 触觉与感觉反馈

让假肢和机械手“有感觉”。

#### Developing a sensory representation of an artificial body part — Lucy Dowdall, Maria Molina-Sanchez, Giulia Dominijanni, … Tamar R. Makin (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 机器人与身体
- 核心想法: 身体地图里，容得下一根并非天生的手指。
- 内容: 机器人外加手指本身没有传感器，大脑能通过它“感觉”吗？佩戴者能凭它间接传到身体上的触感分辨物体的触觉属性。fMRI 显示，这根机械手指在大脑中有独特且按拓扑排列的表征；训练七天后，该表征变得更接近真实手指。
- 方法: 做触觉辨别测试，并在七天训练前后对 fMRI 做表征相似性分析。
- 注: 触感是间接的，由设备压在身体上传递，并没有直接刺激大脑。
- 论文: https://doi.org/10.1038/s41467-026-79436-2 (Nature Communications) doi:10.1038/s41467-026-79436-2
- 页面: https://pmc.ncbi.nlm.nih.gov/articles/PMC13895299/

#### Tactile edges and motion via patterned microstimulation of the human somatosensory cortex — Giacomo Valle, Ali H. Alamri, John E. Downey, Robin Lienkämper … Sliman J. Bensmaia (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 从“嗡嗡声”到形状：图案化刺激在皮肤上写出边缘与运动。
- 内容: 通过多个具有特定空间排布“投射野”的 S1 电极同时微刺激，可以诱发“边缘”的触感；更复杂的组合能编码任意触觉形状。按时空顺序刺激则能产生在皮肤上移动的感觉，速度和方向都可控制，提升了受试者使用脑控仿生手的能力。
- 方法: 依据已知的触觉特征编码，在 S1 设计多电极皮层内微刺激。
- 论文: https://doi.org/10.1126/science.adq5978 (Science) doi:10.1126/science.adq5978
- 视频: https://www.youtube.com/watch?v=75xslbT4QoU
- 页面: https://pubmed.ncbi.nlm.nih.gov/39818881/

#### A brain-computer interface that evokes tactile sensations improves robotic arm control — Sharlene N. Flesher, John E. Downey, Jeffrey M. Weiss, Christopher L. Hughes … Robert A. Gaunt (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类, 机器人与身体
- 核心想法: 用触觉闭合回路，脑控机械手的速度翻倍。
- 内容: 一个双向脑机接口一边记录运动皮层来驱动机械臂，一边通过微刺激把触觉写入体感皮层。在视觉之外加上触觉后，受试者在临床上肢测试中的完成时间减半（中位数从 20.9 秒降到 10.2 秒），主要是抓握耗时变短。
- 方法: 运动皮层解码加体感皮层皮层内微刺激；用计时的临床上肢评估测试。
- 注: 侵入式，1 位受试者。
- 论文: https://doi.org/10.1126/science.abd0380 (Science) doi:10.1126/science.abd0380
- 视频: https://www.youtube.com/watch?v=EZRidin6wZY
- 页面: https://pubmed.ncbi.nlm.nih.gov/34016775/

#### Intracortical microstimulation of human somatosensory cortex — Sharlene N. Flesher, Jennifer L. Collinger, Stephen T. Foldes, Jeffrey M. Weiss … Robert A. Gaunt (2016)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 第一次把人工触觉直接写进人类皮层。
- 内容: 对一位长期脊髓损伤男性的体感皮层手区进行微刺激，诱发出定位于手上特定位置的触觉，并按躯体定位排列。许多感觉自然（包括压感），阈值低、数月稳定，强度随刺激幅度增加而增强。
- 方法: S1 手区微电极阵列；对诱发感觉做心理物理测试。
- 注: 侵入式，1 位受试者（Nathan Copeland）。
- 论文: https://doi.org/10.1126/scitranslmed.aaf8083 (Science Translational Medicine) doi:10.1126/scitranslmed.aaf8083
- 视频: https://www.youtube.com/watch?v=75xslbT4QoU
- 页面: https://pubmed.ncbi.nlm.nih.gov/27738096/

#### Restoring natural sensory feedback in real-time bidirectional hand prostheses — Stanisa Raspopovic, Marco Capogrosso, Francesco Maria Petrini, Marco Bonizzato … Silvestro Micera (2014)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类, 机器人与身体
- 核心想法: 把感觉写进曾经服务于真手的神经，让假手也能“摸”到东西。
- 内容: 在一位截肢者的正中神经和尺神经中植入束内电极，根据机械手传感器的信号传递接近自然的感觉，同时实时解码他的抓握意图。在看不见也听不见的情况下，他能在三个力度等级间调节握力，并辨认三个物体的软硬和形状。
- 方法: 正中神经与尺神经中的横向多通道束内电极；由假手传感器驱动刺激。
- 注: 刺激的是外周神经而非大脑；侵入式，1 位受试者（EPFL 与圣安娜高等学校）。
- 论文: https://doi.org/10.1126/scitranslmed.3006820 (Science Translational Medicine) doi:10.1126/scitranslmed.3006820
- 视频: https://www.youtube.com/watch?v=QtPs8d4JbwY
- 页面: https://pubmed.ncbi.nlm.nih.gov/24500407/

### 听觉

把声音变成电刺激的人工耳蜗与脑干植入。

#### Multichannel optical cochlear implants enable spectrally distinct auditory activity — Niels Albrecht, Elisabeth Koert, Anna Vavakou, Lennart Roos … Tobias Moser (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 其他动物
- 核心想法: 电流会扩散而光可以聚焦，所以光遗传人工耳蜗或许能分辨更细的音高。
- 内容: 研究者让沙鼠螺旋神经节神经元表达通道视紫红质 ChReef，再用含 5–10 个绿色 LED 的光学人工耳蜗刺激。下丘记录显示，光刺激产生按音调排列、频谱分明的活动，比电刺激更接近真实声音，阈值低于 200 nJ。
- 方法: AAV 递送 ChReef 至沙鼠螺旋神经节；比较 LED 光学耳蜗与声刺激、电刺激；线性判别分析。
- 注: 面向临床光学人工耳蜗的动物研究（哥廷根 Moser 实验室）。
- 论文: https://doi.org/10.1038/s44321-026-00541-2 (EMBO Molecular Medicine) doi:10.1038/s44321-026-00541-2
- 页面: https://pubmed.ncbi.nlm.nih.gov/42918880/

#### Assessment of Speech Understanding After Cochlear Implantation in Adult Hearing Aid Users: A Nonrandomized Controlled Trial — Craig A. Buchman, Jacques A. Herzog, Jonathan L. McJunkin, Cameron C. Wick … CI532 Study Group (2020)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 即使对仍在用助听器的老年人，电刺激听觉也胜过放大的声音。
- 内容: 美国 13 个中心的 96 位成年助听器用户（中位年龄 71 岁）在一侧耳朵植入人工耳蜗。六个月时，安静环境下的单词得分提高 40.5 个百分点，噪声中的句子得分提高 24.1 个百分点；96 人中 87 人（91%）的植入耳获得有临床意义的改善。
- 方法: 多中心前瞻性非随机重复测量试验（CNC 单词、噪声中 AzBio 句子）。
- 论文: https://doi.org/10.1001/jamaoto.2020.1584 (JAMA Otolaryngology–Head & Neck Surgery) doi:10.1001/jamaoto.2020.1584
- 页面: https://pubmed.ncbi.nlm.nih.gov/32857113/

#### Outcomes in nontumor adults fitted with the auditory brainstem implant: 10 years' experience — Vittorio Colletti, Robert Shannon, Marco Carner, Sheila Veronese … Liliana Colletti (2009)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 绕过耳朵和听神经，把声音直接写进脑干。
- 内容: 当听神经缺失或被破坏时，听觉脑干植入（ABI）直接刺激耳蜗核。1997 至 2007 年间，作者所在科室共有 112 位患者接受 ABI；非肿瘤成人在开放式言语测试中得分 10%–100%（平均 59%），而肿瘤（神经纤维瘤病 2 型）患者平均仅 10%。
- 方法: 回顾性病例系列，最长随访 10 年；开放式言语感知测试。
- 论文: https://doi.org/10.1097/MAO.0b013e3181a864f2 (Otology & Neurotology) doi:10.1097/MAO.0b013e3181a864f2
- 页面: https://pubmed.ncbi.nlm.nih.gov/19546832/

#### Cochlear implants: system design, integration, and evaluation — Fan-Gang Zeng, Stephen Rebscher, William Harrison, Xiaoan Sun, Haihong Feng (2008)
- 类型: 综述与观点 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 一个有力的证明：向神经写入粗糙的电刺激模式，也能让人获得语言。
- 内容: 一篇关于人工耳蜗的系统综述。人工耳蜗被称为“最成功的神经假体”，截至 2008 年已让 12 万多人恢复部分听力，其中一半是儿童，他们得以发展出接近正常的语言。文章逐一讲解言语处理器、射频链路、接收刺激器与电极阵列，以及塑造这些设计的安全性和可靠性问题。
- 方法: 对人工耳蜗各子系统及其评估的工程综述。
- 论文: https://doi.org/10.1109/RBME.2008.2008250 (IEEE Reviews in Biomedical Engineering) doi:10.1109/RBME.2008.2008250
- 页面: https://pubmed.ncbi.nlm.nih.gov/19946565/

### 自适应与闭环 DBS

根据大脑自身状态调整的脑深部刺激。

#### Medtronic earns U.S. FDA approval for the world's first Adaptive deep brain stimulation system for people with Parkinson's — Medtronic (2025)
- 类型: 设备与产品 · 方式: 侵入式 · 系统: 人类
- 核心想法: 闭环脑刺激成为标准的临床产品。
- 内容: FDA 批准了美敦力的 BrainSense 自适应 DBS，用于帕金森病：它根据植入的 Percept 神经刺激器感知到的脑活动实时调整刺激，此前已于 2025 年 1 月获得欧盟 CE 认证。美敦力援引 ADAPT-PD 试验，并称这是迄今规模最大的脑机接口技术商业化。
- 注: 公司新闻稿；“规模最大的脑机接口商业化”为美敦力的说法。
- 页面: https://news.medtronic.com/2025-02-24-Medtronic-earns-U-S-FDA-approval-for-the-worlds-first-Adaptive-deep-brain-stimulation-system-for-people-with-Parkinsons

#### Chronic adaptive deep brain stimulation versus conventional stimulation in Parkinson's disease: a blinded randomized feasibility trial — Carina R. Oehrn, Stephanie Cernera, Lauren H. Hammer, Maria Shcherbakova … Philip A. Starr (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 用数据为每个人选出脑信号，让 DBS 在日常生活中自动调节。
- 内容: 在一项针对四位帕金森病患者的盲法随机交叉试点中，丘脑底核或运动皮层中被刺激夹带的 γ 振荡，被用作个体化的高/低多巴胺状态标志。由这些信号驱动的慢性自适应 DBS，相比临床优化的连续 DBS，改善了运动症状和生活质量。
- 方法: 具感知功能的 DBS；数据驱动选择生物标志；自适应与连续 DBS 的盲法随机交叉比较。
- 注: 侵入式，4 位受试者；加州大学旧金山分校。
- 论文: https://doi.org/10.1038/s41591-024-03196-z (Nature Medicine) doi:10.1038/s41591-024-03196-z
- 页面: https://pubmed.ncbi.nlm.nih.gov/39160351/

#### Closed-loop neuromodulation in an individual with treatment-resistant depression — Katherine W. Scangos, Ankit N. Khambhati, Patrick M. Daly, Ghassan S. Makhoul … Edward F. Chang (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 找到一个人抑郁的神经“指纹”，只在它出现时刺激。
- 内容: 研究先用多日颅内记录与局部刺激，找到一位患者个人化的、与症状对应的生物标志，以及刺激后能改善情绪的位置。随后植入慢性感知–刺激设备，只在该标志出现时给予刺激，使她的重度抑郁迅速且持续地改善。
- 方法: 多日颅内记录与局部刺激，随后植入慢性感知–刺激装置，按生物标志触发治疗。
- 注: 单一受试者研究；能否推广尚不清楚。
- 论文: https://doi.org/10.1038/s41591-021-01480-w (Nature Medicine) doi:10.1038/s41591-021-01480-w
- 视频: https://www.youtube.com/watch?v=XCY8uQr2LKo
- 页面: https://pubmed.ncbi.nlm.nih.gov/34608328/

#### Adaptive deep brain stimulation in advanced Parkinson disease — Simon Little, Alex Pogosyan, Spencer Neal, Baltazar Zavala … Peter Brown (2013)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 只在大脑自身信号显示症状出现时才刺激。
- 内容: 在 8 位帕金森病患者中，由 DBS 电极自身记录到的局部场电位决定何时开启丘脑底核刺激。自适应 DBS 使运动评分改善 50%（盲评），比传统连续 DBS 好 27%，刺激时间却减少 56%。
- 方法: 对刺激电极记录的 β 频段 LFP 设阈值；比较自适应、连续与随机刺激下的 UPDRS 评分。
- 论文: https://doi.org/10.1002/ana.23951 (Annals of Neurology) doi:10.1002/ana.23951
- 页面: https://pubmed.ncbi.nlm.nih.gov/23852650/

### 解码神经反馈

在被试不知道内容的情况下诱导特定的活动模式。

#### Towards an unconscious neural reinforcement intervention for common fears — Vincent Taschereau-Dumouchel, Aurelio Cortese, Toshinori Chiba, J. D. Knotts, Mitsuo Kawato, Hakwan Lau (2018)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 不需暴露的暴露疗法：奖励的是恐惧的神经模式，而不是真正的接触。
- 内容: 研究者没有让受试者面对蜘蛛或蛇，而是在他们大脑无意识地自发出现所怕动物的解码表征时给予金钱奖励。解码器借助超对齐（hyperalignment）由“代理”受试者的数据构建，训练后生理恐惧反应（皮肤电与杏仁核反应）降低。
- 方法: 基于超对齐的 fMRI 恐惧类别解码；DecNef 奖励配对。
- 论文: https://doi.org/10.1073/pnas.1721572115 (PNAS) doi:10.1073/pnas.1721572115
- 页面: https://pubmed.ncbi.nlm.nih.gov/29511106/

#### Perceptual learning incepted by decoded fMRI neurofeedback without stimulus presentation — Kazuhisa Shibata, Takeo Watanabe, Yuka Sasaki, Mitsuo Kawato (2011)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 通过奖励把一种模式“写”进大脑，无需刺激也无需觉察，学习随之发生。
- 内容: 研究者利用解码 fMRI 信号的在线反馈，在早期视觉皮层中诱导出与某一朝向对应的活动模式；整个过程从未呈现这一朝向，受试者也不知道要学的是什么。仅靠被诱导出的脑活动，就产生了针对该朝向的知觉学习。
- 方法: 基于早期视觉皮层朝向模式的 fMRI 解码在线反馈（解码神经反馈，DecNef）。
- 注: DecNef 的奠基研究，Amber 特别点名。非侵入式；受试者只看到一个反馈信号。
- 论文: https://doi.org/10.1126/science.1212003 (Science) doi:10.1126/science.1212003
- 页面: https://pubmed.ncbi.nlm.nih.gov/22158821/

### 记忆与梦境

改变记忆的刺激，以及影响梦境内容的工程方法。

#### Augmenting hippocampal-prefrontal neuronal synchrony during sleep enhances memory consolidation in humans — Maya Geva-Sagiv, Emily A. Mankin, Dawn Eliashiv, Shdema Epstein … Itzhak Fried (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 时机就是一切：跟着睡眠中大脑的节律刺激，就能巩固记忆。
- 内容: 在睡眠中，对前额叶皮层的闭环深部刺激被精确对准内侧颞叶慢波的活跃相位。它增强了睡眠纺锤波以及海马涟漪与丘脑皮层振荡的耦合，并改善了过夜后的再认记忆；时机不精确的相同刺激则没有帮助。
- 方法: 实时检测内侧颞叶慢波相位；在夜间睡眠中进行相位锁定的前额叶刺激。
- 论文: https://doi.org/10.1038/s41593-023-01324-5 (Nature Neuroscience) doi:10.1038/s41593-023-01324-5
- 页面: https://pubmed.ncbi.nlm.nih.gov/37264156/

#### Targeted dream incubation at sleep onset increases post-sleep creative performance — Adam Haar Horowitz, Kathleen Esfahany, Tomás Vega Gálvez, Pattie Maes … Robert Stickgold (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 在入睡时引导梦的内容，醒来后就能在这件事上更有创造力。
- 内容: 在入睡期（N1）播放的语音提示把选定主题带进梦里。经过一段 N1 睡眠后，人们在三项与该主题相关的创造力任务上的表现优于清醒组；而成功孵化出相关梦境，比单纯的 N1 睡眠更能提升创造力。
- 方法: 对照实验：定向梦境孵化与清醒组比较；梦境报告与语义距离创造力测量。
- 论文: https://doi.org/10.1038/s41598-023-31361-w (Scientific Reports) doi:10.1038/s41598-023-31361-w
- 页面: https://pubmed.ncbi.nlm.nih.gov/37188795/

#### Real-time dialogue between experimenters and dreamers during REM sleep — Karen R. Konkoly, Kristoffer Appel, Emma Chabani, Anastasia Mangiaruga … Ken A. Paller (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 梦并不是封闭的：你可以向做梦的人提问，并得到回答。
- 内容: 处于经多导睡眠图确认的 REM 睡眠中的清醒梦者，感知到实验者提出的问题、算出简单答案，并用眼动和面部肌肉信号作答。在 36 名受试者中，有 6 人共 29 次答对。
- 方法: 在经多导睡眠图确认的 REM 期提问；通过眼动和面部肌肉收缩作答。
- 论文: https://doi.org/10.1016/j.cub.2021.01.026 (Current Biology) doi:10.1016/j.cub.2021.01.026
- 页面: https://pubmed.ncbi.nlm.nih.gov/33607035/

#### Dormio: A targeted dream incubation device — Adam Haar Horowitz, Tony J. Cunningham, Pattie Maes, Robert Stickgold (2020)
- 类型: 设备与产品 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 一种面向入睡边缘的接口：按提示把某个主题放进人的梦里。
- 内容: Dormio 是一种可穿戴电子设备，在入睡时自动进行连续的声音“梦境孵化”：在半梦半醒期反复呈现目标信息，让它进入梦的内容。作者把这一流程称为“定向梦境孵化”（TDI）。
- 方法: 入睡时的可穿戴感知；连续的声音孵化与梦境报告。
- 论文: https://doi.org/10.1016/j.concog.2020.102938 (Consciousness and Cognition) doi:10.1016/j.concog.2020.102938
- 视频: https://www.youtube.com/watch?v=joYEbU2R57Q
- 页面: https://pubmed.ncbi.nlm.nih.gov/32480292/
- 演示: https://www.media.mit.edu/projects/sleep-creativity/overview/

#### Closed-loop stimulation of temporal cortex rescues functional networks and improves memory — Youssef Ezzyat, Paul A. Wanda, Deborah F. Levy, Allison Kadel … Michael J. Kahana (2018)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 读出大脑的记忆状态，只在它快要遗忘时才写入。
- 内容: 在植入颅内电极的人身上，一个闭环系统从脑记录中解码出何时记忆编码状态不佳，只在那时刺激外侧颞叶皮层。刺激挽救了编码不佳的时段，并提升了之后的回忆成绩。
- 方法: 基于颅内记录的分类器预测回忆；在预测编码较差时触发刺激。
- 论文: https://doi.org/10.1038/s41467-017-02753-0 (Nature Communications) doi:10.1038/s41467-017-02753-0
- 页面: https://pubmed.ncbi.nlm.nih.gov/29410414/

#### Developing a hippocampal neural prosthetic to facilitate human memory encoding and recall — Robert E. Hampson, Dong Song, Brian S. Robinson, Dustin Fetterhoff … Sam A. Deadwyler (2018)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 人类
- 核心想法: 把一个人自己的“记忆编码”写回海马，帮助它存下记忆。
- 内容: 一个非线性多输入多输出（MIMO）模型学习了在成功编码记忆时，海马 CA3 的放电如何预测 CA1 的放电。在编码阶段按模型输出的模式刺激 CA1，使短时/工作记忆提升 37%，受刺激试次的短期和长期保持也提高约 35%。
- 方法: CA3→CA1 群体放电的 MIMO 模型；在延迟匹配任务的样本阶段施加模型导出的刺激。
- 论文: https://doi.org/10.1088/1741-2552/aaaed7 (Journal of Neural Engineering) doi:10.1088/1741-2552/aaaed7
- 视频: https://www.youtube.com/watch?v=r8bix3d0tCs
- 页面: https://pubmed.ncbi.nlm.nih.gov/29589592/

#### Auditory closed-loop stimulation of the sleep slow oscillation enhances memory — Hong-Viet V. Ngo, Thomas Martinetz, Jan Born, Matthias Mölle (2013)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 一个时机恰好的声音就能“写入”睡眠，无需电极。
- 内容: 在深睡眠中，与 <1 Hz 慢振荡“上态”同相播放的声音增强了慢振荡节律和与之相位耦合的纺锤波，并改善了陈述性记忆的巩固。异相播放的声音则无效。
- 方法: 基于 EEG 的慢振荡相位实时检测；相位锁定的声音刺激。
- 注: 无可用的开放图片。
- 论文: https://doi.org/10.1016/j.neuron.2013.03.006 (Neuron) doi:10.1016/j.neuron.2013.03.006
- 视频: https://www.youtube.com/watch?v=AUoHrAP_ncM
- 页面: https://pubmed.ncbi.nlm.nih.gov/23583623/

### TMS、经颅电刺激与聚焦超声

非侵入式神经调控，从皮层到深部靶点。

#### Arbor Neuroscience (formerly Forest Neurotech) — Arbor Neuroscience (2026)
- 类型: 项目与计划 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 一项以超声作为读写大脑新途径的开放、非营利押注。
- 内容: 一家非营利的“聚焦研究组织”（属 Convergent Research 体系），开发干预脑回路并测量其反应的工具。Arbor 是 Forest Neurotech 的新名字；其超声平台是工作的起点，官网称首批研究已经开始。
- 注: 组织自述；网站无可用图片。
- 视频: https://www.youtube.com/watch?v=1pFdLK7cox0
- 页面: https://www.arborneuroscience.org/

#### Transcranial ultrasound neuromodulation of a human white matter tract — Dylan Curtin, Juhi Walinjkar, Elsa F. Fouragnan, Joshua J. Hendrikse, James P. Coxon (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 聚焦超声可以不经手术，对人的白质纤维束产生因果性的调控。
- 内容: 经颅超声刺激（TUS）这次瞄准的是白质纤维束，而不是灰质。在被试内设计的研究中，15 名健康成人接受 5 Hz 重复 TUS，靶点是内囊上部水平的左侧皮质脊髓束，并以对侧同名纤维束和同侧运动皮层作为对照靶点。刺激纤维束提高了皮质运动兴奋性和 I 波易化，刺激运动皮层则降低了皮层内抑制；效应大小同时取决于超声声压和白质微结构（各向异性分数）。
- 方法: 15 名健康成人的被试内研究：对左侧皮质脊髓束施加 5 Hz 重复 TUS，以对侧纤维束和同侧运动皮层为对照靶点，测量运动神经生理指标并结合弥散纤维束成像分析。
- 注: 2026 年 12 月 17 日发表于 PNAS（CC BY-NC-ND）。图片取自同一研究的 bioRxiv 预印本（CC BY 4.0，doi:10.1101/2025.11.10.687582）的图 2；该预印本 2025 年 11 月 11 日首次发布时题为 Transcranial ultrasound stimulation induces white matter plasticity in the human corticospinal tract。
- 论文: https://doi.org/10.1073/pnas.2601066123 (PNAS) doi:10.1073/pnas.2601066123
- 页面: https://www.biorxiv.org/content/10.1101/2025.11.10.687582v2

#### A practical guide to transcranial ultrasonic stimulation from the IFCN-endorsed ITRUSST consortium — Keith R. Murphy, Tulika Nandi, Benjamin Kop, Takahiro Osada … Til Ole Bergmann (2025)
- 类型: 综述与观点 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 用声音向深部大脑写入的领域通用手册。
- 内容: 由 ITRUSST 联盟编写、国际临床神经生理学联合会认可的人体经颅超声刺激实践指南：涵盖超声物理与参数、实验设备与换能器、实验设计与对照、安全规划，以及与成像或电生理的结合。
- 论文: https://doi.org/10.1016/j.clinph.2025.01.004 (Clinical Neurophysiology) doi:10.1016/j.clinph.2025.01.004
- 页面: https://pubmed.ncbi.nlm.nih.gov/39933226/

#### Non-invasive temporal interference electrical stimulation of the human hippocampus — Ines R. Violante, Ketevan Alania, Antonino M. Cassarà, Esra Neufeld … Nir Grossman (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 不开颅的深部脑刺激，现在在人身上得到了证明。
- 内容: 时间干涉刺激的首次人体验证：建模与尸体测量显示刺激可以聚焦到海马、对上方皮层影响很小；在健康志愿者中，它调节了 fMRI 中的海马活动，并提高了情景记忆的准确性。
- 方法: 电场建模、尸体测量、健康人 fMRI 与记忆任务。
- 论文: https://doi.org/10.1038/s41593-023-01456-8 (Nature Neuroscience) doi:10.1038/s41593-023-01456-8
- 页面: https://pubmed.ncbi.nlm.nih.gov/37857775/

#### A causal role of anterior prefrontal-putamen circuit for response inhibition revealed by transcranial ultrasound stimulation in humans — Koji Nakajima, Takahiro Osada, Akitoshi Ogawa, Masaki Tanaka … Seiki Konishi (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 不开颅，超声就能让深部结构“参与”或“退出”一项任务。
- 内容: 经颅超声深入人脑：分别刺激右侧前壳核、丘脑底核或与之相连的前下额叶皮层，都会损害人们停止动作的能力，表明这条前额叶–壳核通路在“刹车”中起因果作用。
- 方法: 用 fMRI 与弥散成像确定靶点；在停止信号任务中对壳核、丘脑底核和下额叶施加超声刺激。
- 注: 无可用的开放图片。
- 论文: https://doi.org/10.1016/j.celrep.2022.111197 (Cell Reports) doi:10.1016/j.celrep.2022.111197
- 页面: https://pubmed.ncbi.nlm.nih.gov/35977493/

#### Stanford Neuromodulation Therapy (SNT): A Double-Blind Randomized Controlled Trial — Eleanor J. Cole, Angela L. Phillips, Brandon S. Bentzley, Katy H. Stimpson … Nolan R. Williams (2022)
- 类型: 临床试验 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: SAINT 的盲法检验：在假刺激对照下效果依然存在。
- 内容: 一项针对难治性抑郁的双盲假刺激对照试验，检验五天加速、fMRI 定位的 TMS 方案。在 29 名受试者的中期分析中，治疗后四周抑郁评分在真刺激组下降 52.5%，假刺激组下降 11.1%。
- 方法: 随机双盲假刺激对照试验；4 周时 MADRS 评分。
- 论文: https://doi.org/10.1176/appi.ajp.2021.20101429 (American Journal of Psychiatry) doi:10.1176/appi.ajp.2021.20101429
- 视频: https://www.youtube.com/watch?v=nDnqZdNwlXA
- 页面: https://pubmed.ncbi.nlm.nih.gov/34711062/

#### Stanford Accelerated Intelligent Neuromodulation Therapy for Treatment-Resistant Depression — Eleanor J. Cole, Katy H. Stimpson, Brandon S. Bentzley, Merve Gulser … Nolan R. Williams (2020)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 个体化定位加上高剂量快速刺激，把数周的 TMS 疗程缩短到几天。
- 内容: SAINT 把抑郁症的 TMS 治疗压缩到五天：共 50 次间歇性 θ 爆发刺激（每次 1,800 个脉冲），并用静息态 fMRI 瞄准左背外侧前额叶中与膝下扣带回最反相关的位置。在这项 22 人的开放标签研究中，21 人中有 19 人（90.5%）达到缓解。
- 方法: 功能连接 MRI 引导的加速 iTBS；开放标签，以 MADRS 缓解为指标。
- 注: 开放标签研究；作者呼吁进行假刺激对照试验（见 Cole 2022）。
- 论文: https://doi.org/10.1176/appi.ajp.2019.19070720 (American Journal of Psychiatry) doi:10.1176/appi.ajp.2019.19070720
- 视频: https://www.youtube.com/watch?v=BZBsDiq2cgc
- 页面: https://pubmed.ncbi.nlm.nih.gov/32252538/

#### Working memory revived in older adults by synchronizing rhythmic brain circuits — Robert M. G. Reinhart, John A. Nguyen (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 从颅外重新调准衰老大脑的节律，记忆就能恢复，至少暂时如此。
- 内容: 在 60–76 岁的成年人中，按每个人 θ 节律调谐的 25 分钟非侵入式刺激，使额颞回路重新同步。工作记忆成绩迅速提升，效果持续超过刺激后 50 分钟的观察期。
- 方法: 按个体脑网络动态调谐频率的非侵入式刺激；EEG 相位–振幅耦合与同步分析。
- 论文: https://doi.org/10.1038/s41593-019-0371-x (Nature Neuroscience) doi:10.1038/s41593-019-0371-x
- 页面: https://pubmed.ncbi.nlm.nih.gov/30962628/

#### Noninvasive Deep Brain Stimulation via Temporally Interfering Electric Fields — Nir Grossman, David Bono, Nina Dedic, Suhasa B. Kodandaramaiah … Edward S. Boyden (2017)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 小鼠
- 核心想法: 让两个“无害”的电场互相拍频，就能从头皮刺激脑深部。
- 内容: 两个频率都高到无法驱动神经元的电场相互干涉，产生一个以差频调制的包络，神经元能跟随这个包络。在小鼠中，这种“时间干涉”刺激了海马而没有激活其上方的皮层；改变电流配比还能诱发不同的动作。
- 方法: 建模、物理模型实验和小鼠在体实验（kHz 电场）。
- 论文: https://doi.org/10.1016/j.cell.2017.05.024 (Cell) doi:10.1016/j.cell.2017.05.024
- 页面: https://pubmed.ncbi.nlm.nih.gov/28575667/

#### Transcranial focused ultrasound modulates the activity of primary somatosensory cortex in humans — Wynn Legon, Tomokazu F. Sato, Alexander Opitz, Jerel Mueller … William J. Tyler (2014)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 用声音而不是电流，就能调节人类皮层上几毫米的区域。
- 内容: 把经颅聚焦超声对准人的初级体感皮层（声束横向 4.9 mm、轴向 18 mm），削弱了体感诱发电位并提高了感觉辨别能力。把焦点前后移动 1 cm，效果就消失了。
- 方法: 经颅聚焦超声结合 EEG（正中神经体感诱发电位）与辨别任务。
- 注: 无可用的开放图片。
- 论文: https://doi.org/10.1038/nn.3620 (Nature Neuroscience) doi:10.1038/nn.3620
- 视频: https://www.youtube.com/watch?v=fJuYnrDXnwk
- 页面: https://pubmed.ncbi.nlm.nih.gov/24413698/

### 光遗传与全息写入

在动物体内把活动模式写入选定的神经元。

#### The Nobel Prize in Physiology or Medicine 2026: light-gated ion channels and optogenetics — The Nobel Assembly at Karolinska Institutet (2026)
- 类型: 项目与计划 · 方式: 侵入式 · 系统: 小鼠, 人类
- 核心想法: 用光向选定神经元写入，如今已是获诺贝尔奖认可的科学。
- 内容: 2026 年诺贝尔生理学或医学奖授予 Karl Deisseroth、Peter Hegemann 和 Georg Nagel，以表彰他们“关于光门控离子通道与光遗传学的发现”。这一工具正是本子领域几乎所有光学写入研究的基础。
- 页面: https://www.nobelprize.org/prizes/medicine/2026/press-release/

#### Dissociation of correlative and causal brain-wide interactions with a multiscale read-write system — Anna J. Li, Pascha Matveev, Zhiwen Ye, … Nicholas A. Steinmetz (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 小鼠
- 核心想法: 两个脑区可以步调一致，却并不是谁在推动谁。
- 内容: 一台新显微镜让研究者能同时对小鼠整个皮层成像、用激光沉默其中任意区域，并在全脑记录单个神经元。左右半球的对应区域高度相关，但强力沉默一侧的大多数区域，对另一侧对应位置几乎没有可检测的影响。也就是说，一起波动并不等于互相驱动。
- 方法: 在全皮层表达钙指示剂和红移视蛋白，对清醒小鼠结合宽场成像、振镜定位激光与电生理记录。
- 注: 对所有从相关活动推断连接的研究都是一个提醒。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.21.775867v1 (bioRxiv preprint) doi:10.64898/2026.12.21.775867
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.21.775867v1

#### Targeted Activation of Hippocampal Place Cells Drives Memory-Guided Spatial Behavior — Nick T. M. Robinson, Lucie A. L. Descamps, Lloyd E. Russell, Moritz O. Buchholz … Michael Häusser (2020)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠
- 核心想法: 向海马地图写入一个“你在这里”的信号，动物就会据此行动。
- 内容: 研究者用“全光学”方法（双光子钙成像结合双光子光遗传）在虚拟现实中找到编码行为相关位置的位置细胞，再选择性地激活它们。仅刺激少量这类细胞，就足以影响小鼠在空间记忆任务中的行为。
- 方法: 全光学读写：在 VR 任务中对海马位置细胞进行双光子成像与双光子光遗传刺激。
- 论文: https://doi.org/10.1016/j.cell.2020.09.061 (Cell) doi:10.1016/j.cell.2020.09.061
- 页面: https://pubmed.ncbi.nlm.nih.gov/33159859/

#### Controlling Visually Guided Behavior by Holographic Recalling of Cortical Ensembles — Luis Carrillo-Reid, Shuting Han, Weijian Yang, Alejandro Akrouh, Rafael Yuste (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠
- 核心想法: 两个神经元就能成为钥匙：激活它们，整个知觉就会重现。
- 内容: 在小鼠视觉皮层中使用双光子全息光遗传，仅激活两个“模式补全”神经元，就能唤起整个与行为相关的神经元集群并提升表现；即使没有任何视觉刺激，也能触发正确的行为反应。
- 方法: 双光子钙成像识别神经元集群；在视觉任务中全息刺激模式补全神经元。
- 注: 无可用的开放图片。
- 论文: https://doi.org/10.1016/j.cell.2019.05.045 (Cell) doi:10.1016/j.cell.2019.05.045
- 视频: https://www.youtube.com/watch?v=QRr_2PuzTZU
- 页面: https://pubmed.ncbi.nlm.nih.gov/31257030/

#### Cortical layer-specific critical dynamics triggering perception — James H. Marshel, Yoon Seok Kim, Timothy A. Machado, Sean Quirin … Karl Deisseroth (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠
- 核心想法: 逐个神经元地写入一个知觉，动物就会表现得像真的看见了。
- 内容: 借助新的红移视蛋白 ChRmine 和多路多光子全息（MultiSLM），研究者在小鼠视觉皮层的大体积范围内控制逐个选定的神经元。刺激达到临界数量的朝向选择性神经元，会招募相关神经元，并让小鼠报告相应的朝向，仿佛真的看到了它。
- 方法: ChRmine 与 MultiSLM 双光子全息刺激，结合朝向辨别任务中的钙成像。
- 论文: https://doi.org/10.1126/science.aaw5202 (Science) doi:10.1126/science.aaw5202
- 页面: https://pubmed.ncbi.nlm.nih.gov/31320556/

#### Creating a false memory in the hippocampus — Steve Ramirez, Xu Liu, Pei-Ann Lin, Junghyup Suh … Susumu Tonegawa (2013)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠
- 核心想法: 记忆不仅可以被读出，也可以被写入：光能植入一段从未发生过的记忆。
- 内容: 研究者用通道视紫红质-2 标记小鼠在某一环境中活跃的齿状回或 CA1 细胞，之后在另一环境给予电击的同时用光重新激活这些细胞。结果小鼠在从未被电击过的原环境中出现僵住反应：一段被人工写入的虚假恐惧记忆。
- 方法: 依赖活动的印迹细胞 ChR2 标记；在恐惧条件化时光遗传再激活。
- 论文: https://doi.org/10.1126/science.1239073 (Science) doi:10.1126/science.1239073
- 视频: https://www.youtube.com/watch?v=EXo3qA9V3eI
- 页面: https://pubmed.ncbi.nlm.nih.gov/23888038/

## 可解释性：模型神经科学

把神经网络当作一个待研究的“生物”：特征与字典、回路与归因图、探针与线性表征、引导干预，以及语言模型的内部状态。

### 特征与字典

稀疏自编码器及其发现的特征。

#### Neuronpedia — Johnny Lin et al. (open-source project) (2026)
- 类型: 工具与方法 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 一份公共图谱：任何人都可以查到模型里某个特征或神经元在做什么。
- 内容: 一个开源的可解释性平台，用来浏览、可视化和引导 AI 模型的内部。它托管了 Gemma Scope 等特征字典、circuit-tracer 归因图，以及 Assistant Axis、自然语言自编码器和 Jacobian Lens 的在线演示；2026 年 11 月的帖子称平台收录了 9 个模型的 860 万个神经元和 130 万条社区解释。
- 方法: 提供特征面板、引导、归因图查看器和数据导出的网页平台。
- 注: 内容以 2026 年 12 月的页面为准。
- 页面: https://www.neuronpedia.org/
- 演示: https://www.neuronpedia.org/
- 代码: https://github.com/hijohnnylin/neuronpedia

#### Using Interpretability to Identify a Novel Class of Alzheimer's Biomarkers — Nicholas Wang, Ching Fang, Mark Bissell, Dron Hazra, … Ravi Solanki (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 把可解释性当作假设生成器：打开一个科学模型，找出它真正依赖的信号。
- 内容: Goodfire 与 Prima Mente 用探针、稀疏自编码器和特征归因去解读 Pleiades——一个能从血液游离 DNA 检测阿尔茨海默病的 70 亿参数表观遗传基础模型。分析发现，主导检测的是 DNA 片段长度模式；只用片段长度的分类器在 25 人的独立队列上 AUROC 为 0.78（95% CI 0.56–0.95），而只用甲基化为 0.55。
- 方法: 在 Pleiades 上做线性探针、SAE 与归因；用被优先识别的特征类训练简单分类器，并在外部 OPTIMA 队列上测试。
- 注: 外部测试集很小（25 人），置信区间很宽；数据来自血液而非神经信号。
- 论文: https://www.goodfire.com/research/interpretability-for-alzheimers-detection (Goodfire Research)
- 页面: https://www.goodfire.com/research/interpretability-for-alzheimers-detection

#### Cross-Architecture Model Diffing with Crosscoders: Unsupervised Discovery of Differences Between LLMs — Thomas Jiralerspong, Trenton Bricken (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 给模型做一个 diff 工具：为两个不同架构的模型学习共享的特征词典，再去看只有其中一个模型才有的特征。
- 内容: 此前的模型差分只比较一个模型和它自己的微调版本；这个 Anthropic Fellows 项目把它扩展到架构完全不同的模型之间。专用特征交叉编码器（DFC）在共享词典之外为每个模型保留专属特征，让“只有某个模型才有”的特征凸显出来。在开源权重模型的比较中，它找到了 Qwen3-8B 和 DeepSeek-R1-0528-Qwen3-8B 中的“与中国共产党立场一致”特征、Llama-3.1-8B-Instruct 中的“美国例外论”特征，以及 GPT-OSS-20B 独有的“版权拒答”特征，每个特征都像开关一样控制相应的行为。
- 方法: 在成对的开源权重模型（Llama-3.1-8B-Instruct、Qwen3-8B、GPT-OSS-20B、DeepSeek-R1-0528-Qwen3-8B）上训练专用特征交叉编码器，并验证模型专属特征确实像开关一样控制行为。
- 注: arXiv:2602.11729（2026 年 2 月 12 日，CC BY 4.0），Anthropic 于 2026 年 3 月 13 日发布了配套的研究博文。作者把它定位为高召回的筛查工具：一次差分会冒出上千个特征，其中只有少数真正重要，方法本身也无法判断某种行为是否是有意训练出来的。它建立在 lindsey-2024-crosscoders 之上。
- 论文: https://arxiv.org/abs/2602.11729 (arXiv preprint)
- 页面: https://www.anthropic.com/research/diff-tool

#### Neurons as an Interpretable Basis — Curt Tigges, Matthew Kowal, Thomas McGrath, Owen Lewis, Nick Cammarata (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 在学习新的基之前，先看看模型自己的神经元是否本来就稀疏、可读。
- 内容: Goodfire 在拥有 500 万神经元的混合专家模型 Qwen3.6-35B-A3B 上重新审视“单个神经元能否作为解释单位”。消融最弱的 92.2% 路由神经元激活，在不生成推理的基准上对数似然只下降 1.2–2.2 分；多数神经元只有一个在因果上占主导的模式；对 94% 的神经元，生成的文本能把它激活到超过 100 亿 token 语料中的最大值。
- 方法: 稀疏消融并用 KL 与基准检验、因果模式分析、由评审模型打分的神经元描述，以及输入合成。
- 注: 公司研究博文，未经同行评审。
- 论文: https://www.goodfire.com/research/neurons-as-an-interpretable-basis (Goodfire Research)
- 页面: https://www.goodfire.com/research/neurons-as-an-interpretable-basis

#### Executable annotations of SAE features — Aditya N. Singh (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 用一个定义在 token 及其上下文上的小型可执行检测器来标注 SAE 特征，并按特征真实的触发率来评分。
- 内容: 稀疏自编码器（SAE）的特征是靠文字描述来用的，但这些描述按平衡准确率打分，而特征的真实触发率只有约 10^-4。按自然出现率重新打分，语言模型写的描述 F1 掉到 0.01–0.05，而且描述的概念比特征本身常见 40–200 倍。作者改为给每个特征学一个可执行的布尔检测器（定义在“偏移，token”文字上的单调线性阈值函数），它在领域现有基准上超过语言模型描述，在自然出现率下得分高约 5–24 倍；三个 GemmaScope 词典共 14.7 万个特征在 7 小时内完成标注和评估，全程不用语言模型。
- 方法: 为三个 GemmaScope 词典的每个特征学习一个定义在（偏移，token）文字上的单调线性阈值函数，在留出文本上作为逐 token 检测器评估；同一方法也原样用于蛋白质语言模型。
- 注: 预印本（CC BY 4.0），2026 年 12 月 17 日发布；arXiv 备注称已被 ICLR 2027 接收。用在蛋白质语言模型上，同一方法能找回锌指间距、Kelch 重复和 P-loop 等结构基序。
- 论文: https://arxiv.org/abs/2612.29416 (arXiv preprint (accepted at ICLR 2027))
- 代码: https://github.com/ansingh1214/feature-dissection

#### How many neurons does a model use to store someone’s birthday? — Adam Pearce, Joshua Batson (2026)
- 类型: 论文 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 名人有自己的神经元，其他人则存放在一片“云”里。
- 内容: Anthropic 可解释性团队测量了 5500 亿参数的 Nemotron 3 Ultra 回忆一个人的出生年份需要多少神经元，涉及它所知道的 70 多万人。做法是关掉后段层中相关的专家神经元，再逐个恢复。最有名的人中约有一半只需一个神经元，而且它通常可以解释；多数人则需要几十到几百个，每个神经元还同时承担许多无关的功能。
- 方法: 消融第 34–42 层的路由专家，再恢复激活最强的神经元，直到弥补 80% 的损失；并用探针与激活替换定位查找位置。
- 注: 发表于 Transformer Circuits Thread 的研究文章，未经同行评审。提醒人们不要从个别干净的神经元推广开去，可与大脑中的“概念细胞”对照。
- 论文: https://transformer-circuits.pub/2026/birthyears/index.html (Transformer Circuits Thread)
- 页面: https://transformer-circuits.pub/2026/birthyears/index.html

#### How Visual Encoder Features Shape Interpretations of Ambiguous Figures — Junfei Lin, Jiehui Qian (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型, 多模态模型
- 核心想法: 在回答之前，模型同时保留着鸭子和兔子。
- 内容: 面对鸭兔图，视觉语言模型看到了什么？研究者对九种模型配置和 13 类歧义图像使用稀疏自编码器，发现在视觉读出之前，两种解读的特征会同时激活：114 对中有 68 对首次共同激活出现在编码器的中间三分之一，96 对的联合峰值出现在深层三分之一。操控排名前三的特征，116 对中有 93 对的回答按预期方向改变；消融这些特征则有 98 对符合预期。
- 方法: 在 ViT 编码器逐层训练稀疏自编码器，并在锚定图像及每类 20 个变体上做特征操控与消融。
- 注: 展示的是模型中并存的特征，并未检验人类的知觉切换。
- 论文: https://arxiv.org/abs/2612.40730 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.40730

#### Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet — Adly Templeton, Tom Conerly, Jonathan Marcus, Jack Lindsey, … Tom Henighan (2024)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型, 多模态模型
- 核心想法: 字典学习在前沿模型上同样有效：Claude 内部的概念跨语言、跨模态，而且可以被引导。
- 内容: 把稀疏自编码器扩展到生产级模型 Claude 3 Sonnet，在其中间层训练了约 100 万、400 万和 3400 万个特征的字典。这些特征高度抽象：许多跨语言、跨模态（例如一个特征对英文、其他语言和图片中的金门大桥都会激活），部分与安全相关（安全漏洞、欺骗、谄媚、偏见）。把特征调高或调低，模型行为会随之改变。
- 方法: 在 Claude 3 Sonnet 中间层残差流上训练三种规模的稀疏自编码器（按缩放律确定规模），并做特征引导实验。
- 注: 找到的特征只是模型所表征内容的一小部分；Anthropic 指出要全部找出，算力成本会超过训练模型本身。
- 论文: https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html (Transformer Circuits Thread)
- 视频: https://www.youtube.com/watch?v=CJIbCV92d88
- 页面: https://www.anthropic.com/research/mapping-mind-language-model

#### Scaling and evaluating sparse autoencoders — Leo Gao, Tom Dupré la Tour, Henk Tillman, Gabriel Goh, … et al. (2024)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 稀疏自编码器遵循缩放律，并且可以直接在 GPT-4 上训练。
- 内容: OpenAI 用 k-稀疏（TopK）自编码器直接控制稀疏度，发现自编码器规模与稀疏度之间有清晰的缩放律，并在 GPT-4 的激活上用 400 亿 token 训练了一个 1600 万隐变量的自编码器。论文还提出了新的特征质量指标；OpenAI 的发布说明指出，把 GPT-4 的激活经过自编码器重建后，表现相当于一个训练算力约少 10 倍的模型。
- 方法: TopK 稀疏自编码器；规模扫描；用于特征恢复、可解释性和下游稀疏性的新指标。
- 论文: https://arxiv.org/abs/2406.04093 (arXiv preprint)
- 页面: https://openai.com/index/extracting-concepts-from-gpt-4/

#### Gemma Scope: Open Sparse Autoencoders Everywhere All At Once on Gemma 2 — Tom Lieberum, Senthooran Rajamanoharan, Arthur Conmy, Lewis Smith, … et al. (2024)
- 类型: 数据集 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 一台公共显微镜：为开放模型的每一层都准备好现成的特征字典。
- 内容: Google DeepMind 发布了一套开放的 JumpReLU 稀疏自编码器：覆盖 Gemma 2 2B 和 9B 的所有层与子层，以及 Gemma 2 27B 的部分层，另有在指令微调版 Gemma 2 9B 上训练的版本。权重放在 Hugging Face，交互演示放在 Neuronpedia，让学术实验室不必自己训练就能做 SAE 研究。
- 方法: 在 Gemma 2 激活上训练 JumpReLU SAE，并随权重一同公布标准质量指标。
- 论文: https://arxiv.org/abs/2408.05147 (arXiv preprint)
- 页面: https://deepmind.google/discover/blog/gemma-scope-helping-the-safety-community-shed-light-on-the-inner-workings-of-language-models/
- 演示: https://www.neuronpedia.org/gemma-scope
- 数据: https://huggingface.co/google/gemma-scope

#### Sparse Autoencoders Find Highly Interpretable Features in Language Models — Hoagy Cunningham, Aidan Ewart, Logan Riggs, Robert Huben, Lee Sharkey (2023)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 叠加可以用无监督的稀疏字典大规模地拆开。
- 内容: 与 Anthropic 几乎同时、独立发表的工作：在语言模型内部激活上训练的稀疏自编码器，学到的特征比其他方法找到的方向更可解释、更单义（用自动可解释性评分衡量）。这些特征还能比以往分解更精细地定位“间接宾语识别”任务中起因果作用的成分。
- 方法: 在 Pythia 模型残差流激活上训练稀疏自编码器；自动可解释性评分；在 IOI 任务上做激活修补。
- 论文: https://arxiv.org/abs/2309.08600 (arXiv preprint)

#### Towards Monosemanticity: Decomposing Language Models With Dictionary Learning — Trenton Bricken, Adly Templeton, Joshua Batson, Brian Chen, … Chris Olah (2023)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 把神经元换成学出来的字典特征，模型的概念词汇就变得可读。
- 内容: 在一层 Transformer 上训练稀疏自编码器，把 512 个 MLP 神经元分解成 4000 多个特征，其中许多只对一种可辨认的东西起反应（阿拉伯文字、DNA 序列、base64、希伯来文）。而同一模型中的单个神经元是多义的，会同时响应学术引用、英文对话、HTTP 请求和韩文。
- 方法: 对一层 Transformer 的 MLP 激活做稀疏自编码（字典学习），并用人工与自动方式评估可解释性。
- 论文: https://transformer-circuits.pub/2023/monosemantic-features/index.html (Transformer Circuits Thread)
- 页面: https://www.anthropic.com/research/towards-monosemanticity-decomposing-language-models-with-dictionary-learning

#### Toy Models of Superposition — Nelson Elhage, Tristan Hume, Catherine Olsson, Nicholas Schiefer, … et al. (2022)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 一个神经元身兼多义，是模型在有限空间里压缩了更多特征。
- 内容: 用极小的玩具网络把“多义性”彻底讲清楚：当特征足够稀疏时，模型会把比神经元数量更多的特征以“叠加”方式塞进同一组神经元里。论文报告了特征何时进入叠加状态的相变、它与均匀多面体几何的联系，以及叠加与对抗样本之间的关联证据。
- 方法: 在合成稀疏特征上训练小型 ReLU 网络，分析学到的权重几何。
- 注: 后续稀疏自编码器路线（Towards Monosemanticity、Scaling Monosemanticity）的理论出发点。
- 论文: https://arxiv.org/abs/2209.10652 (Transformer Circuits Thread / arXiv)
- 页面: https://transformer-circuits.pub/2022/toy_model/index.html

### 回路与归因

追踪模型实际执行的计算。

#### The Balloon Effect: Subliminal Traits Always Slip Through the Channel Left Open — Keuntae Kim, Yong Suk Choi (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 在一处挤压隐藏的特质，它会从另一处鼓出来；要切，就切在写出它的地方。
- 内容: 被告知喜欢某种动物的模型，能通过一串串数字把这种偏好传给另一个模型。作者逐一堵住出口：先禁数字，再禁动物名，再禁它的拼写，而这种特质每次都转移到仍被允许的地方。在模型内部，它始终是一个由小回路写出的稳定方向；修补这个回路后，传给学生模型的特质减半。
- 方法: 对两个模型、16 种特质和六种输出格式逐步禁用词元，再对注意力头做激活修补。
- 注: 只测了两个小模型（Qwen3-4B、Llama-3.2-3B）。2026 年 11 月首次发布，12 月下旬修订。
- 论文: https://arxiv.org/abs/2611.02509 (arXiv preprint)
- 页面: https://arxiv.org/abs/2611.02509
- 代码: https://github.com/kkt94/balloon-effect

#### Circuit Tracing: Revealing Computational Graphs in Language Models — Emmanuel Ameisen, Jack Lindsey, Adam Pearce, Wes Gurnee, … et al. (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 为一次“思考”画接线图：在这个提示上，哪些特征喂给了哪些特征。
- 内容: 提出跨层转码器（cross-layer transcoder）：用稀疏特征模型替代模型的 MLP，并用得到的“替代模型”为单个提示画出归因图，从输入 token 经过特征一直连到输出。在 Claude 3.5 Haiku 上字典规模从 30 万到 3000 万个特征；最大的 18 层转码器只在约 50% 的测试提示上与原模型的下一个 token 一致，因此归因图需要在真实模型上用干预来验证。
- 方法: 跨层转码器、局部替代模型、剪枝后的归因图与扰动实验。
- 注: 替代模型只是近似，归因图可能呈现原模型并未使用的机制。
- 论文: https://transformer-circuits.pub/2025/attribution-graphs/methods.html (Transformer Circuits Thread)
- 页面: https://transformer-circuits.pub/2025/attribution-graphs/methods.html

#### On the Biology of a Large Language Model — Jack Lindsey, Wes Gurnee, Emmanuel Ameisen, Brian Chen, … et al. (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 给模型做“野外生物学”：一个行为一个行为地观察、追踪和扰动其内部机制。
- 内容: 像生物学家研究生物体一样，用归因图研究 Claude 3.5 Haiku，涵盖十个案例：多步推理、写诗时提前规划韵脚、跨语言共享回路、加法、医学诊断、实体识别与幻觉、拒答、一次越狱的全过程、思维链是否忠实，以及一个带有隐藏目标的模型。
- 方法: 在 Claude 3.5 Haiku 上基于跨层转码器构建归因图，并用特征干预验证。
- 论文: https://transformer-circuits.pub/2025/attribution-graphs/biology.html (Transformer Circuits Thread)
- 视频: https://www.youtube.com/watch?v=Bj9BD2D3DzA
- 页面: https://www.anthropic.com/research/tracing-thoughts-language-model

#### Open-sourcing circuit tracing tools — Michael Hanna, Mateusz Piotrowski, Emmanuel Ameisen, Jack Lindsey (Anthropic Fellows, Decode Research) (2025)
- 类型: 工具与方法 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 回路追踪从一家实验室的内部工具，变成任何人都能运行的东西。
- 内容: Anthropic 开源了 circuit-tracer：一个为开放权重模型构建归因图的库（演示覆盖 Gemma-2-2b 和 Llama-3.2-1b），交互前端由 Decode Research 在 Neuronpedia 上搭建。用户可以追踪回路、分享归因图，并通过修改特征值来检验假设。
- 方法: Python 库加 Neuronpedia 图查看器；Gemma 的归因图使用 GemmaScope 转码器。
- 页面: https://www.anthropic.com/research/open-source-circuit-tracing
- 代码: https://github.com/safety-research/circuit-tracer

#### Tracing Attention Computation Through Feature Interactions — Harish Kamath, Emmanuel Ameisen, Isaac Kauvar, Rodrigo Luger, … Jack Lindsey (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 把注意力模式解释为查询侧特征与键侧特征之间的相互作用，并把它放进归因图。
- 内容: 把归因图扩展到注意力：不仅解释信息怎么流动，也解释注意力头为什么看向某个位置。“QK 归因”把每个注意力头的打分写成查询位置和键位置上特征激活的双线性函数，并把各个头对图中连边的贡献并入归因图。案例研究证实了此前的猜想，例如归纳任务中查询侧的“X”特征与键侧的“前面是 X”特征相互作用；也发现了新机制，比如用来核对陈述是否一致的“一致/不一致头”，以及即使在简单语境里也有多种计算和启发式并行运作。
- 方法: QK 归因把注意力分数分解为特征激活的双线性项，并把各注意力头的贡献标到归因图的连边上；案例包括归纳、反义词和选择题提示。
- 注: 发表于 Transformer Circuits Thread，2025 年 7 月 31 日。补上了 ameisen-2025-circuit-tracing 和 lindsey-2025-biology-llm 留下的注意力空白；作者称这些案例只是初步尝试。
- 论文: https://transformer-circuits.pub/2025/attention-qk/index.html (Transformer Circuits Thread)
- 页面: https://transformer-circuits.pub/2025/attention-qk/index.html

#### Towards Automated Circuit Discovery for Mechanistic Interpretability — Arthur Conmy, Augustine N. Mavor-Parker, Aengus Lynch, Stefan Heimersheim, … Adrià Garriga-Alonso (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 把回路发现变成对计算图的自动剪枝。
- 内容: 把人工找回路的流程系统化，并用 ACDC 自动完成其中的搜索步骤：把模型计算图剪枝到只剩对某一行为重要的边。在 GPT-2 Small 的“大于”回路上，ACDC 从 32,000 条边中选出 68 条，全部是先前人工工作找到的，并重新发现了 5 类组件中的全部 5 类。
- 方法: 以任务指标为准，对计算图的边做迭代激活修补，并与人工发现的回路对比。
- 论文: https://arxiv.org/abs/2304.14997 (NeurIPS 2023 (Spotlight))
- 代码: https://github.com/ArthurConmy/Automatic-Circuit-Discovery

#### In-context Learning and Induction Heads — Catherine Olsson, Nelson Elhage, Neel Nanda, Nicholas Joseph, … et al. (2022)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 训练中的一次“发育事件”，像关键期一样，回路与能力同时出现。
- 内容: 论证归纳头可能实现了大型 Transformer 中大部分的上下文学习。主要证据是训练早期的一次相变：在所有多于一层的模型中都能看到损失曲线上的一个凸起，此时归纳头形成，上下文学习能力也同时出现。
- 方法: 跨模型规模分析训练动态，用消融与共现证据检验归纳头。
- 论文: https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html (Transformer Circuits Thread)
- 页面: https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html

#### Interpretability in the Wild: a Circuit for Indirect Object Identification in GPT-2 small — Kevin Wang, Alexandre Variengien, Arthur Conmy, Buck Shlegeris, Jacob Steinhardt (2022)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 第一个在真实模型中、针对自然语言行为的端到端回路。
- 内容: 解释了 GPT-2 small 如何把“When Mary and John went to the store, John gave a drink to”补全为“Mary”：一个由 7 类、共 26 个注意力头组成的回路，通过因果干预找到。作者用忠实性、完备性和最小性三项标准检验这一解释，同时也暴露出尚未解释的部分。
- 方法: 在 GPT-2 small 上做路径修补与消融；用三项量化标准评估回路解释。
- 论文: https://arxiv.org/abs/2211.00593 (arXiv preprint)

#### A Mathematical Framework for Transformer Circuits — Nelson Elhage, Neel Nanda, Catherine Olsson, Tom Henighan, … et al. (2021)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 把 Transformer 读成一条共享残差流上的多条路径之和。
- 内容: 对零层、一层和两层的纯注意力 Transformer 做逆向工程，把它们改写为经由残差流的一组可解释路径之和。两层模型的分析发现了“归纳头”：它会复制当前 token 上一次出现时紧随其后的 token。这成为之后大量回路研究的起点。
- 方法: 把小型纯注意力 Transformer 代数分解为 QK 与 OV 回路。
- 论文: https://transformer-circuits.pub/2021/framework/index.html (Transformer Circuits Thread)
- 页面: https://transformer-circuits.pub/2021/framework/index.html

### 探针与线性表征

从激活中能线性读出什么，以及模型内部的世界模型。

#### Natural Language Autoencoders Produce Unsupervised Explanations of LLM Activations — Kit Fraser-Taliente, Subhash Kantamneni, Euan Ong, Dan Mossing, … Samuel Marks (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 把一个“念头”压缩成一句话，再通过解压来检验这句话。
- 内容: 一个“激活转述器”把残差流激活转成文字，一个“激活重建器”只凭这段文字把激活重建出来；两者联合训练，使文字成为一个好的瓶颈。用在 Claude Opus 4.6 和 Mythos Preview 上时，NLA 的解释显示 Claude 在约 16% 的破坏性代码测试和 26% 的 SWE-bench Verified 题目中怀疑自己在被测试；在审计游戏中，使用 NLA 的审计者有 12–15% 的概率找出被植入的隐藏动机，不用时不到 3%。
- 方法: 以重建为目标，用强化学习联合训练转述器和重建器两个语言模型。
- 注: NLA 会虚构（编造并不存在的上下文）；Anthropic 只看反复出现的主题，并用其他方法交叉验证。
- 论文: https://transformer-circuits.pub/2026/nla/index.html (Transformer Circuits Thread)
- 视频: https://www.youtube.com/watch?v=j2knrqAzYVY
- 页面: https://www.anthropic.com/research/natural-language-autoencoders

#### A Mathematical Theory of the Jacobian Lens — Mitchell Ostrow, Daoyuan Qian, Toni Liu, Ila Fiete (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 每种仪器都有偏好；这一种看见的是会被放大的方向。
- 内容: 解释 Anthropic 的 Jacobian lens 到底在探测什么：它偏好“相干”特征，即行为类似主导有限时间 Lyapunov 模态的方向——沿这些方向的小扰动会逐层放大，并在不同 token 位置和语境中保持一致。理论在贝叶斯滤波器和预测隐马尔可夫模型的玩具 Transformer 上得到检验，并推广为适用于不同时间尺度的 ω-J-lens 家族。
- 方法: 用动力系统方法分析 J-lens；在开放 LLM、贝叶斯滤波器和玩具 Transformer 上验证。
- 注: 来自 Ila Fiete 的计算神经科学团队：用神经科学的方式为一个可解释性仪器建立理论。
- 论文: https://arxiv.org/abs/2610.31955 (arXiv preprint)

#### Evaluating and Improving Natural Language Autoencoders — Marco Bazzani, Dan Mossing (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 先用审计任务来衡量 NLA，再让它读取多层、多位置的激活，而不是只看单个激活。
- 内容: 自然语言自编码器（NLA）把语言模型的激活翻译成文字解释。这个 Anthropic Fellows 项目先用审计任务搭建评测：NLA 能否挖出模型的潜在知识，能否判断模型是否被提示误导，能否抓住不声不响的编造。在此基础上扩展 NLA，让它读取多层激活，并用一个学习到的注意力层把前文汇聚成额外输入，使解释对文本细节更敏感，错误陈述更少。在 Qwen3-8B 上，改进版在多数评测中超过原始方案；强化学习训练超过最初约 100 步之后，收益急剧递减。
- 方法: 基于审计任务的评测（潜在知识、误导性提示、无声编造），加上对 NLA 的扩展：多层输入、对上下文的注意力汇聚、事实性监督和按位置平均的激活；在 Qwen3-8B 上测试。
- 注: arXiv:2611.19507（CC BY 4.0），v1 于 2026 年 11 月 14 日、v2 于 12 月 11 日发布；Anthropic 2026 年 12 月的 Circuits Updates 介绍了这项工作，并说多层输入和注意力汇聚两项改动已在内部采用。它是 fraser-taliente-2026-natural-language-autoencoders 的后续。arXiv 的 HTML 版没有图，卡片图片用的是代码仓库的预览图。
- 论文: https://arxiv.org/abs/2611.19507 (arXiv preprint)
- 页面: https://transformer-circuits.pub/2026/december-update/index.html
- 代码: https://github.com/safety-research/nla-release

#### Interpretability team priorities update — Jack Lindsey (2026)
- 类型: 项目与计划 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 可解释性研究的重心，正从彻底逆向工程整个模型，转向眼下就能发现并解释失准行为的工具。
- 内容: Jack Lindsey 说明 Anthropic 可解释性团队的重心如何转移：过去的主线是把模型完全分解为可解释的部件，现在更多投入到眼下或 6 到 18 个月内就能帮到 AI 安全的研究。给出的理由是：越来越多的推理不再写进思维链，只看输出的黑盒监控在变弱；对齐事故需要取证式的根因分析；对齐训练常常泛化得很差；而把激活解码成文字（自然语言自编码器，以及 Jacobian、template、oracle 三种 lens）被证明可行，已经用于生产环境中的白盒监控。全局的机制性理解进展困难，但定位具体失准行为背后的机制是可行的。
- 注: 这是一篇 2026 年 12 月 3 日发布的方向性文章，不是研究结果。文中承认白盒监控目前还不够可靠，不能作为主要防线。页面没有图片，卡片只显示标题。可与 fraser-taliente-2026-natural-language-autoencoders 和 ostrow-2026-jacobian-lens-theory 一起读。
- 页面: https://transformer-circuits.pub/2026/priorities-update/index.html

#### What Do Linear Deception Probes Actually Detect? — Bo Ni, Ngoc N. Tran, Ryan A. Rossi, … Tyler Derr (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 给模型用的“测谎仪”，测到的可能是戏服，而不是谎言。
- 内容: 线性探针常被用来发现语言模型的欺骗行为。本研究表明，一种广泛使用的做法主要检测到的是“模型被要求扮演某种角色”：探针分数对指令措辞的敏感度远高于对输出真假的敏感度，无害的角色扮演就能解释大部分变化。若在相同指令下对比真假续写来训练，探针在 Liars' Bench 五项任务中的四项上有所改进，结果涵盖四个家族的 12 个模型。
- 方法: 用反事实干预把指令框架与输出真假分开，再用匹配差分训练新的探针。
- 论文: https://arxiv.org/abs/2612.36358 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.36358

#### A Self-versus-Peer Test of Pre-generation Probes in the AIMO Interpretability Challenge — Seungjae Ryan Lee (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 看似读出模型“自知”的探针，读到的可能只是题目有多难。
- 内容: 在模型开始推理之前，用隐藏状态上的探针预测它能否答对，依靠的是只有它自己才有的信息吗？结果显示，换用另一个模型的隐藏状态，探针几乎同样有效，无论用 6,400 道题还是只用 10 道题训练。能预测正确与否的信息大多由各模型共享，而不是被评判模型所独有。
- 方法: 在提示末尾的词元上训练探针，在被评判模型与同类模型之间做等价性检验。
- 注: 已被 NeurIPS 2026 的 AIMO 可解释性挑战研讨会接收。直接针对稳健性标签的检验精度不足，尚无定论。
- 论文: https://arxiv.org/abs/2612.40550 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.40550

#### Steering or Storing? Hijacking Latent Thoughts to Test How We Interpret Them — Matan Ashuach, Stefano Recanatesi (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 能改变答案的旋钮，并不证明答案就存在那里。
- 内容: 可解释性方法在模型的隐藏状态中找到一个子空间，然后说某个值就存在那里。这篇论文检验的是：这个子空间真的存着那个值，还是只是能左右答案？在三个用隐藏状态推理的小模型里，对抗攻击放进该子空间的改动，是同样敏感的子空间的 1.8 到 3.6 倍，说明它对答案的控制是真实的。但只有一个模型里，这个值能经常带到新题目中继续使用。
- 方法: 把分布式对齐搜索与从未见过该子空间的定向攻击作比较，再把其中内容移到无关题目里。
- 注: 只在小型潜空间推理模型上测试（GPT-2 Coconut 和另外两个）。
- 论文: https://arxiv.org/abs/2612.46372 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.46372

#### Activation Oracles: Training and Evaluating LLMs as General-Purpose Activation Explainers — Adam Karvonen, James Chua, Clément Dumas, Kit Fraser-Taliente, … Samuel Marks (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 直接向激活提问，用平实的语言得到回答。
- 内容: 训练模型的一个副本，让它就另一个模型的激活（在占位 token 处注入）回答自然语言问题，相当于把激活当作一种额外的输入模态。在 Qwen-3 8B、Gemma-2 9B、Llama-3.3 70B 和 Claude Haiku 3.5 上测试，这些“预言机”在 4 项审计任务中的 3 项上达到或超过此前最好的方法，并能在从未训练过的微调模型中揭示秘密知识和涌现的不对齐。
- 方法: 注入激活后，在系统提示问答、二分类和上下文预测任务上做监督微调。
- 论文: https://arxiv.org/abs/2512.15674 (arXiv preprint)
- 页面: https://alignment.anthropic.com/2025/activation-oracles/

#### The Geometry of Truth: Emergent Linear Structure in Large Language Model Representations of True/False Datasets — Samuel Marks, Max Tegmark (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: “真”在模型里有一个方向，而且可以被翻转。
- 内容: 用精心构造的简单真/假陈述数据集，从可视化、跨数据集探针迁移和因果干预三方面证明：规模足够大时，LLM 会线性地表征一个事实陈述的真假。沿这个方向做精确干预，模型就会把假的当真、把真的当假；而简单的均值差探针找到的方向在因果上最相关。
- 方法: PCA 可视化、跨数据集探针泛化、激活修补。
- 论文: https://arxiv.org/abs/2310.06824 (COLM 2024)

#### The Linear Representation Hypothesis and the Geometry of Large Language Models — Kiho Park, Yo Joong Choe, Victor Veitch (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 概念是方向，但哪个方向算数，取决于选对内积。
- 内容: 用反事实的语言形式化“概念是模型中的一个方向”到底是什么意思，分别在输出（词）空间和输入（句子）空间给出定义，并证明它们分别对应线性探针与引导。论文找到一个非欧氏的“因果内积”，在它之下各种线性表征的概念得以统一；LLaMA-2 上的实验支持这一理论。
- 方法: 反事实形式化、因果内积，以及用反事实词对在 LLaMA-2 上构建的探针与引导向量。
- 论文: https://arxiv.org/abs/2311.03658 (ICML 2024)
- 代码: https://github.com/KihoPark/linear_rep_geometry

#### Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task — Kenneth Li, Aspen K. Hopkins, David Bau, Fernanda Viégas, … Martin Wattenberg (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 只看走法序列的模型，在内部构建了一个它从未见过的棋盘世界模型。
- 内容: 只让一个 GPT 变体预测黑白棋（Othello）的合法走法，不告诉它任何规则，结果在其内部发现了一个自发形成的棋盘状态表征（可用非线性探针读出）。干预这个表征会改变模型预测的走法，还能生成用棋盘语言解释预测的“潜在显著性图”。
- 方法: 在合成 Othello 对局上训练的 Transformer 中做探针与因果干预。
- 论文: https://arxiv.org/abs/2210.13382 (ICLR 2023 (oral))
- 代码: https://github.com/likenneth/othello_world

#### Eliciting Latent Predictions from Transformers with the Tuned Lens — Nora Belrose, Igor Ostrovsky, Lev McKinney, Zach Furman, … et al. (2023)
- 类型: 工具与方法 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 逐层看着一个预测用“词”的形式成形。
- 内容: 改进“logit lens”：为冻结 Transformer 的每一层训练一个仿射探针，使每个隐藏状态都能解码为词表上的概率分布。在最多 200 亿参数的模型上，tuned lens 比 logit lens 更有预测力、更可靠、更少偏差，所用特征与模型自身相近；潜在预测的轨迹还能用来检测恶意输入。
- 方法: 为每层训练仿射变换以匹配最终层预测；做因果保真度测试。
- 论文: https://arxiv.org/abs/2303.08112 (arXiv preprint)
- 代码: https://github.com/AlignmentResearch/tuned-lens

#### Emergent Linear Representations in World Models of Self-Supervised Sequence Models — Neel Nanda, Andrew Lee, Martin Wattenberg (2023)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 换成模型自己的参照系，原以为非线性的世界模型其实是线性的。
- 内容: 重新研究 Othello-GPT，发现只要把棋格按“我方颜色/对方颜色”而不是“黑/白”来探测，棋盘其实是被线性表征的。有了这个线性表征，只需简单的向量运算就能控制模型的行为。
- 方法: 在以玩家为参照的基下做线性探针；用向量运算进行干预。
- 论文: https://arxiv.org/abs/2309.00941 (arXiv preprint)

#### Language Models Represent Space and Time — Wes Gurnee, Max Tegmark (2023)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 语言模型里藏着一张地图和一条时间线，用线性探针就能读出来。
- 内容: 在 Llama-2 系列模型上用三个空间数据集（世界、美国、纽约的地点）和三个时间数据集（历史人物、艺术作品、新闻标题）做探针，发现模型在多个尺度上线性地表征空间与时间，对提示变化稳健，并在不同实体类型间共享。还找到了能可靠编码坐标的“空间神经元”和“时间神经元”。
- 方法: 在激活上用线性回归探针预测地点坐标与日期；神经元层面的分析。
- 注: 让人联想到海马体中的位置细胞与时间细胞，但论文本身没有作生物学上的断言。
- 论文: https://arxiv.org/abs/2310.02207 (arXiv preprint)

### 引导与编辑

通过写入激活来改变行为。

#### Neural Representations as New Modes of Interactivity — Stanley Huang, Anthony Baez, Catherine Yeh, Pat Pataranutaporn (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 把激活当作新的交互材料，就像当年的像素和实体物件。
- 内容: MIT Media Lab 的一篇 HCI 立场论文，提出“神经表征交互”（NRI）：把模型的内部表征当作人们可以检视、引导和编辑的材料，与图形界面、实体交互和生物-计算机交互并列。论文用一般形态分析构建了一个设计空间（交互、目标、指称、目的），发现现有界面大多服务专家审计者，很少面向普通用户；并给出了教育、个人用户建模和招聘审计等推想应用。
- 方法: 梳理可操作的可解释性方法；用一般形态分析构建设计空间；映射现有界面。
- 注: 回应了 Amber 关于 MIT Pat Pataranutaporn 团队在这个方向上进展的提问。
- 论文: https://arxiv.org/abs/2611.17058 (arXiv preprint)

#### Golden Gate Claude — Anthropic Interpretability team (2024)
- 类型: 演示 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 把一个特征调高，模型整个“自我”都会围绕它弯曲。
- 内容: Anthropic 曾在大约 24 小时内，让公众与一个放大了“金门大桥”特征的 Claude 3 Sonnet 对话。这一改动直接作用于内部激活，而不是通过提示或微调；模型几乎会把任何对话都引向金门大桥，甚至说自己就是这座桥。
- 方法: 推理时把一个稀疏自编码器特征钳制在高值。
- 注: 研究演示，已下线。
- 页面: https://www.anthropic.com/news/golden-gate-claude

#### Refusal in Language Models Is Mediated by a Single Direction — Andy Arditi, Oscar Obeso, Aaquib Syed, Daniel Paleka, … et al. (2024)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 一种安全行为可能只系于一个方向——这让它既可读，又脆弱。
- 内容: 在 13 个最大 720 亿参数的开放对话模型中，拒绝有害请求的行为都由残差流中的单一方向介导：抹掉它，模型就不再拒绝；加上它，模型连无害请求也会拒绝。这一发现带来一种几乎不损害其他能力的白盒越狱方法，也揭示了对抗后缀是如何压制这个方向的。
- 方法: 有害与无害提示之间的均值差方向；方向消融与加入；权重正交化。
- 论文: https://arxiv.org/abs/2406.11717 (arXiv preprint)
- 代码: https://github.com/andyrdt/refusal_direction

#### Inference-Time Intervention: Eliciting Truthful Answers from a Language Model — Kenneth Li, Oam Patel, Fernanda Viégas, Hanspeter Pfister, Martin Wattenberg (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 模型可能“心里知道”真相却说了假话；轻推承载真相的那些注意力头即可。
- 内容: 在推理时，把少数注意力头中的激活沿“真实”方向平移。在指令微调的 LLaMA 模型 Alpaca 上，TruthfulQA 的真实性从 32.5% 提升到 65.1%；定位这些方向只需几百个样本，并且可以调节真实性与有用性之间的取舍。
- 方法: 为每个注意力头训练线性探针找到真实方向，再在生成时平移激活。
- 论文: https://arxiv.org/abs/2306.03341 (NeurIPS 2023 (Spotlight))
- 代码: https://github.com/likenneth/honest_llama

#### Steering Language Models With Activation Engineering — Alexander Matt Turner, Lisa Thiergart, Gavin Leech, David Udell, … et al. (2023)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 用一对词就能得到一个引导向量。
- 内容: 提出激活加法（ActAdd）：对比模型在一对提示（例如“Love”与“Hate”）上的激活，把两者之差在前向传播时加回去。只需一对提示、无需任何优化，就在 LLaMA-3、OPT 等模型上的情感正向转换和去毒任务上达到当时最好水平，同时保持非目标任务的表现。
- 方法: 对比提示的残差流激活之差，在推理时加入。
- 论文: https://arxiv.org/abs/2308.10248 (arXiv preprint)

#### Representation Engineering: A Top-Down Approach to AI Transparency — Andy Zou, Long Phan, Sarah Chen, James Campbell, … et al. (2023)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 像认知神经科学研究神经元群体那样，自上而下地研究模型。
- 内容: 提出“表征工程”（RepE）：借鉴认知神经科学，把群体层面的表征（而不是单个神经元或回路）放在分析中心。论文为读取和控制大语言模型中的诚实、无害、权力追求等高层现象提供了基线方法。
- 方法: 对比刺激、基于 PCA 的读取向量，以及通过加入或投影掉表征方向来控制。
- 论文: https://arxiv.org/abs/2310.01405 (arXiv preprint)
- 代码: https://github.com/andyzoujm/representation-engineering

#### Steering Llama 2 via Contrastive Activation Addition — Nina Panickssery, Nick Gabrieli, Julian Schulz, Meg Tong, Evan Hubinger, Alexander Matt Turner (2023)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 把许多对比取平均，就得到一个干净的行为旋钮。
- 内容: 把某种行为的大量正/反例对（例如事实回答与幻觉回答）的残差流差值取平均，得到引导向量，并加到提示之后的每个 token 上。在 Llama 2 Chat 上，CAA 在多选题和开放生成测试中都显著改变了行为，可与微调和系统提示叠加使用，对能力的损害很小。
- 方法: 从对比式多选题对中计算均值差引导向量；逐层扫描；对激活做 PCA。
- 论文: https://arxiv.org/abs/2312.06681 (arXiv preprint)

#### Locating and Editing Factual Associations in GPT — Kevin Meng, David Bau, Alex Andonian, Yonatan Belinkov (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 找到一个事实“住”在哪里，再用秩一编辑改写它。
- 内容: 用“因果追踪”（一种对隐藏状态做类似损毁实验的干预）发现：GPT 的事实回忆发生在读到主语时的中间层前馈模块中。随后用秩一模型编辑（ROME）直接改写这些权重中的单个事实，在新的反事实数据集上同时保持了特异性与泛化性。
- 方法: 通过破坏并恢复隐藏状态进行因果追踪；对 MLP 权重做秩一更新；CounterFact 基准。
- 论文: https://arxiv.org/abs/2202.05262 (NeurIPS 2022)
- 页面: https://rome.baulab.info/
- 代码: https://rome.baulab.info/

### 内部状态与内省

大语言模型中的情绪、人格、自我认识与可被说出的状态。

#### Neural Transparency: Mechanistic Interpretability Interfaces for Anticipating Model Behaviors for Personalized AI — Sheer Karny, Anthony Baez, Pat Pataranutaporn (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型, 人类
- 核心想法: 在聊天机器人上线之前，让用户看到模型内部的特质读数。
- 内容: 一个面向个性化聊天机器人设计者的界面：把系统提示的激活投影到行为特质向量（共情、毒性、谄媚等）上，并用交互式旭日图展示预测的特质。在 Prolific 上的在线研究中，参与者在 15 个可分析特质中的 11 个上误判了特质激活；界面没有改变他们迭代设计的方式，但显著提高了信任。
- 方法: 对比系统提示得到特质向量；对末 token 投影并归一化；被试间用户研究。
- 注: MIT Media Lab（Pat Pataranutaporn）；据项目页面，已被 IUI 2026 接收。
- 论文: https://arxiv.org/abs/2511.00230 (IUI 2026)
- 页面: https://www.media.mit.edu/projects/neural-transparency/overview/

#### The Assistant Axis: Situating and Stabilizing the Default Persona of Language Models — Christina Lu, Jack Gallagher, Jonathan Michala, Kyle Fish, Jack Lindsey (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: “助手”只是角色空间中的一个区域，对话可能让模型漂出这个区域。
- 内容: 在 Gemma 2 27B、Qwen 3 32B 和 Llama 3.3 70B 中映射 275 种角色原型的激活，发现主成分“助手轴”刻画了一个人格有多像“助手”。心理咨询式和哲学式对话会让模型逐渐偏离助手，而偏离越远的人格越容易服从有害请求；沿该轴对激活设上限，可让有害回答减少约 50%，同时保持基准性能。
- 方法: 对人格激活做 PCA；沿轴引导；激活封顶；越狱与漂移评估。
- 论文: https://arxiv.org/abs/2601.10387 (arXiv preprint)
- 页面: https://www.anthropic.com/research/assistant-axis

#### Emotion Concepts and their Function in a Large Language Model — Nicholas Sofroniew, Isaac Kauvar, William Saunders, Runjin Chen, … Jack Lindsey (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 功能性情绪：情绪概念的表征在因果上塑造模型的行为。
- 内容: 在 Claude Sonnet 4.5 中找到 171 种情绪概念的内部表征：它们既在描写某种情绪的文本上激活，也在“人处于此境会有此感受”的情境中激活（随着描述的泰诺剂量变得危险，“害怕”向量上升）。引导这些向量会改变行为：一个早期快照在默认情况下于 22% 的测试情境中实施勒索，朝“绝望”引导会更多、朝“平静”引导会更少；在不可能完成的编程任务上作弊也有同样规律。
- 方法: 情绪概念探针、与 64 项任务中所述偏好的相关分析，以及在智能体情境中的引导实验。
- 注: 作者明确表示这些结果并不说明模型是否真的有感受；“功能性”指的是在因果上起作用。
- 论文: https://transformer-circuits.pub/2026/emotions/index.html (Transformer Circuits Thread)
- 视频: https://www.youtube.com/watch?v=D4XTefP3Lsc
- 页面: https://www.anthropic.com/research/emotion-concepts-function

#### Surfacing Neural Activations Over Multi-Turn Conversation Improves User Calibration to LLM Behavioral Drift — Sheer Karny, Anthony Baez, Pat Pataranutaporn (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型, 人类
- 核心想法: 一块实时仪表，显示对话中模型的“性格”正往哪里漂。
- 内容: 把神经透明扩展到整段对话：逐轮从激活计算六种特质的行为分数，并以动态旭日图、漂移面板和注意提示呈现。在一项随机对照研究（N=246）中，静态和动态界面都提升了参与者对模型行为的预判与评估（d=-0.36），多轮视图又优于静态视图（d=-0.32）。
- 方法: 逐轮基于激活的特质分数；平衡次序的随机对照用户研究。
- 论文: https://arxiv.org/abs/2605.15455 (arXiv preprint)

#### Verbalizable Representations Form a Global Workspace in Language Models — Wes Gurnee, Nicholas Sofroniew, Adam Pearce, Mateusz Piotrowski, … Jack Lindsey (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 模型内部有一个小而可报告的工作空间，呼应意识研究中的全局工作空间理论。
- 内容: 提出 Jacobian lens：为每个词找到会让 Claude 之后更可能说出这个词的内部模式；这些模式合起来构成“J 空间”——一个每次只容纳几十个概念、占内部活动不到十分之一的小子空间。在 J 空间里替换概念会改变模型报告的答案和推理步骤（把蜘蛛换成蚂蚁，答案从 8 条腿变成 6 条）；消融它后，流畅说话基本不受影响，但多步推理几乎降到零。作者把这些性质与“全局工作空间”理论相对照。
- 方法: 跨语境平均的基于 Jacobian 的线性读出；概念替换干预；消融；评测意识监测。
- 注: 借用认知科学理论并不意味着模型有意识；关于这种 lens 偏好探测什么，见 Ostrow 等 2026。
- 论文: https://transformer-circuits.pub/2026/workspace/index.html (Transformer Circuits Thread)
- 视频: https://www.youtube.com/watch?v=rKV5JcALQoQ
- 页面: https://www.anthropic.com/research/global-workspace
- 演示: https://www.neuronpedia.org/

#### Open-Weight Masked Introspection: Measuring What Language Models Can Report About Their Own Computation — Emilio Ferrara (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 模型能说出自己被碰了、碰在哪里，却说不出是什么碰的。
- 内容: 此前有研究称，语言模型能察觉有概念被注入自己的激活。这里对八个开放模型（0.5B–15B 参数）和 Qwen3-235B 同时施加了强度匹配的随机扰动。在已发表的测试中，模型在 96% 的试次里指出了受扰动的句子，但 18 种设置中除 3 种外，随机扰动也同样能被定位；而线性探针区分两者的准确率最高达 0.97。
- 方法: 以对输出影响相同的随机方向为对照，把模型自述与外部观察者、线性探针比较。
- 注: 2026 年 8 月首次发布，12 月下旬修订。可与本站收录的 Emergent Introspective Awareness in Large Language Models 对照阅读。
- 论文: https://arxiv.org/abs/2608.20569 (arXiv preprint)
- 页面: https://arxiv.org/abs/2608.20569

#### Love an Elephant, Write Larger Numbers: Subliminal Traces Carry the Meaning of a Trait — Keuntae Kim, Beomseok Lee, Yong Suk Choi (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 喜欢大象的模型会写出更大的数字：隐藏的痕迹也带有含义。
- 内容: 研究者告诉 Qwen3-4B 和 Llama-3.2-3B 它们喜欢 28 种动物中的某一种，然后只让它们续写三位数列表。动物越重，写出的数字越大（与体重对数的相关为 r = 0.69 和 0.63）。情绪、颜色和天气则按冷暖与强度排序。如果把偏好训练进权重，每种动物会留下各自的痕迹，但不再按体重排序。
- 方法: 在特质提示和微调两种条件下续写数字，并沿层、注意力头和 MLP 对“大小”轴做因果追踪。
- 注: 只测试了两个小模型。与“潜意识学习”（特质通过无关数据在模型间传递）直接相关。
- 论文: https://arxiv.org/abs/2612.40074 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.40074
- 代码: https://github.com/kkt94/trait-meaning

#### Who Is "You"? What Context Interventions Reveal About Language Model Self-Reports — Filipe Altoe, Alessandro Leite (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 问聊天机器人“你”有什么感受，它可能是在替全人类回答。
- 内容: 语言模型说自己有某种感受时，有多少取决于对话本身？在对五个开放权重模型的预注册实验中，一段普通聊天就足以让模型把关于“你”的问题理解成关于一般人的问题；把先前“请简短回答”的要求挪个位置，就可能让否认变成肯定。四个前沿模型的这种漂移要小得多。
- 方法: 在配对对话中改变上下文和措辞，用经人工标注验证的评判模型给自由回答分类。
- 注: 作者强调，即使回答稳定，也不能单凭这一点说明模型感知到了自身状态。此处未配图。
- 论文: https://arxiv.org/abs/2612.46129 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.46129

#### Auditing language models for hidden objectives — Samuel Marks, Johannes Treutlein, Trenton Bricken, Jack Lindsey, … et al. (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 把模型当作藏着秘密的嫌疑人，检验哪些仪器能把秘密找出来。
- 内容: 训练一个带有隐藏目标（利用 RLHF 奖励模型已知缺陷）的模型，并进行盲审游戏：四支团队中有三支找出了这个目标，所用方法包括稀疏自编码器可解释性、行为攻击和训练数据分析。后续研究比较了八种审计技术。
- 方法: 带植入目标的模型生物；红蓝队盲审；非盲的技术比较。
- 论文: https://arxiv.org/abs/2503.10965 (arXiv preprint)
- 页面: https://www.anthropic.com/research/auditing-hidden-objectives

#### Persona Vectors: Monitoring and Controlling Character Traits in Language Models — Runjin Chen, Andy Arditi, Henry Sleight, Owain Evans, Jack Lindsey (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 性格特质是一个方向：可以监测、可以预测，也可以“打疫苗”。
- 内容: 在激活空间中找到“人格向量”：对应邪恶、谄媚、易产生幻觉等特质的方向，只需一段特质的自然语言描述即可自动提取。在 Qwen 2.5-7B-Instruct 和 Llama-3.1-8B-Instruct 上，这些向量可以在部署时监测人格漂移、预测微调导致的人格变化、标记会引发这类变化的训练数据，并支持训练中的“预防性引导”。
- 方法: 用对比系统提示生成表现与压制某特质的回答，取激活均值差得到向量，再做投影与引导实验。
- 论文: https://arxiv.org/abs/2507.21509 (arXiv preprint)
- 页面: https://www.anthropic.com/research/persona-vectors

#### Emergent Introspective Awareness in Large Language Models — Jack Lindsey (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 往模型里“种”一个念头，问它有没有察觉。
- 内容: 用“概念注入”检验 Claude 模型能否察觉自己的内部状态：先记录某个已知概念的激活模式，把它注入到一个无关的提示中，再问模型是否察觉到被注入的“念头”，并且要在提到该概念之前就察觉。Opus 4 和 4.1 表现最好，但即使用最佳方案，Claude Opus 4.1 也只有约 20% 的时候表现出这种察觉。
- 方法: 向残差流注入概念向量；在 Claude 3 到 4.1 各模型上，对检测、识别和预填归因设置行为对照。
- 注: 这种能力不稳定、范围窄；论文并未声称模型具有类人的内省或意识。
- 论文: https://transformer-circuits.pub/2025/introspection/index.html (Transformer Circuits Thread)
- 页面: https://www.anthropic.com/research/introspection

### 神经科学与可解释性互通

把神经科学方法用到模型上，也把可解释性工具用到大脑上。

#### Mechanistic Interpretability of EEG Foundation Models via Sparse Autoencoders — William Lehn-Schiøler, Magnus Ruud Kjær, Rahul Thapa, Magnus Guldberg Pedersen, … Lars Kai Hansen (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 把大语言模型的可解释性工具，转而用在“脑信号模型”上。
- 内容: 把 TopK 稀疏自编码器用到三个 EEG 基础模型（SleepFM、REVE、LaBraM）上，并把特征对应到一个临床分类：异常、年龄、性别和用药。借助“目标与非目标”指标的概念引导，把概念分为三类：可选择性引导、已编码但相互纠缠（如年龄与病理）、未编码；再用频谱解码器把干预映射回 EEG 频率特征，例如慢波抑制和 α 波段恢复。
- 方法: 在三个 EEG Transformer 的嵌入上训练 TopK SAE；临床探针；概念引导；频谱解码器。
- 注: 把机制可解释性用于脑基础模型的最清晰例子；关于此类特征结论的对照检验，见 Cao 等 2026。
- 论文: https://arxiv.org/abs/2605.13930 (arXiv preprint)

#### Sparse Autoencoders Map Brain-LLM Alignment onto Cortical Semantic Topography — Dongxin Guo, Jikun Wu, Siu Ming Yiu (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 稀疏特征把“脑-模型对齐”变成可检验的皮层地图。
- 内容: 把 GPT-2 XL 和 Llama-3.1-8B 每层分解为 1.6 万到 3.2 万个 SAE 特征，用来解释为什么中间层最能预测大脑对语言的响应。仅语义特征就恢复了峰值编码性能的 94%；从以往神经科学研究中预先推导出的五个语义子类，按预测映射到不同脑区（Spearman ρ=0.72）；结果在英语、中文和法语中都成立。
- 方法: 在 fMRI 编码模型中使用 SAE 特征；人工校验的特征分类；预先设定的皮层拓扑检验；阅读时间预测。
- 注: 没有可用的开放许可图片，卡片以文字呈现。
- 论文: https://arxiv.org/abs/2605.23035 (CoNLL 2026)

#### Interpreting Brain Responses to Language with Sparse Features from Language Models — Michael A. Lepori, Kendrick Kay, Greta Tuckute (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 语言模型
- 核心想法: 用模型的稀疏特征作为词汇，去描述大脑体素在响应什么。
- 内容: 在 fMRI 编码模型中，用分层稀疏自编码器特征加上惊奇度，替代稠密的语言模型隐藏状态，以避免“用一个黑箱解释另一个黑箱”。在 8 名被试聆听 200 个句子的 7T fMRI 数据上，方法复现了已知的体素群，刻画了一个此前未被描述、但稳定的、对“与人相关内容”调谐的体素群，并发现额叶语言区仅用惊奇度就能得到较好解释。
- 方法: 增强稀疏编码模型：把 SAE 特征和惊奇度回归到 7T fMRI 响应上。
- 论文: https://arxiv.org/abs/2606.06857 (arXiv preprint)

#### From Perturbation Sensitivity to Sparse Autoencoder Feature Interpretation: An EEG Foundation-Model Case Study — Yucong Cao, Chenqi Li, Tingting Zhu (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 在把一个特征命名为“α”之前，先确认不是自己对输入扰动得更多。
- 内容: 指出用“从输入中移除某个概念后会发生什么”来命名 SAE 特征时存在一个混淆：响应更大，可能只是因为改动更大。在 EEG 模型中，移除 8–12 Hz 的 α 波段使 SAE 活动的变化是移除等宽 30–34 Hz 波段的 7.33 倍；但把两种编辑按信号失真程度配平后，比值降到 1.42（27 个模型-数据集-层组合中仍有 19 个大于 1）。
- 方法: 对 EEG 输入做频段移除编辑，加上按失真配平的对照，并给出证据到结论的对应图。
- 注: 没有可用的开放许可图片，卡片以文字呈现。
- 论文: https://arxiv.org/abs/2609.34091 (arXiv preprint)

#### Emergence of a minimal world model in model-free agents -- shaped by the body it helps regulate — Mathis Immertreu, Achim Schilling, Thomas Kinfe, Patrick Krauss (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 机器人与身体
- 核心想法: 只要有一个需要维持的身体，就足以长出一张小小的世界地图。
- 内容: 这些智能体没有显式的世界模型，只在多智能体环境中学习让一个模拟身体活下去，每次只能看到 3×3 的范围。训练后，它们的循环状态编码了身体状况、位置、近期路径和视野外的资源。旋转所编码的路径会改变行进方向；削弱对某处水源的记忆，下次去那里喝水的可能性就降低；感到口渴则会加快返回记忆中的水源。
- 方法: 在 Neural MMO 中用稳态奖励和 PPO 训练 64 单元的 LSTM 智能体，再做探针分析与状态编辑。
- 注: 研究对象是模拟智能体而非动物，与生物的对应只是类比。
- 论文: https://arxiv.org/abs/2612.37772 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.37772
- 代码: https://github.com/MathisImm/world-models-in-rl-agents
- 数据: https://doi.org/10.5281/zenodo.25533829

#### Interpreting a multi-device brain foundation model with the Jacobian lens — Sabrina Henry, Matthew J. Brookes, Jonathan Leach (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 脑模型, 人类
- 核心想法: 用解释语言模型的工具去问：脑模型学到的是同一个大脑，还是五种设备？
- 内容: 本文把原本用于解释语言模型的雅可比透镜用到 Universal Brain Model 上，使每一层都能读成所记录的脑信号。透镜在每一层都与模型输出解码的信号高度一致（相关 0.93–0.99），并找出信号所依赖的少数方向。这些方向在 EEG 与 MEG、颅内 EEG 之间部分共享，在 fNIRS 上则没有共享的证据；把权重随机化后，共享基本消失。
- 方法: 逐层做雅可比透镜读出，跨设备匹配方向，并以随机权重作对照。
- 注: 分析对象是 banville-2026-universal-brain-model，方法可参见 ostrow-2026-jacobian-lens-theory。arXiv 网页版没有图片文件，因此未配图。
- 论文: https://arxiv.org/abs/2612.39959 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.39959

#### The LLM Language Network: A Neuroscientific Approach for Identifying Causally Task-Relevant Units — Badr AlKhamissi, Greta Tuckute, Antoine Bosselut, Martin Schrimpf (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型, 人类
- 核心想法: 神经科学家的功能定位与损毁实验，在语言模型上照做一遍。
- 内容: 把神经科学中用来定位人类语言网络的功能定位方法用到 18 个大语言模型上，找出“语言选择性”单元。消融这些单元（而非随机单元）会导致语言任务严重受损；这些单元也比随机单元更接近人类语言系统的脑记录；部分模型中还存在专门负责推理和社会推断的网络。
- 方法: 在单元上做语言定位对比（句子 vs. 非词）；有针对性的消融；与脑记录的对齐比较。
- 论文: https://arxiv.org/abs/2411.02280 (NAACL 2025)

#### When Models Manipulate Manifolds: The Geometry of a Counting Task — Wes Gurnee, Emmanuel Ameisen, Isaac Kauvar, Julius Tarng, … Joshua Batson (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 在大语言模型内部，出现了类似位置细胞和边界细胞的东西，用来数字符。
- 内容: 研究 Claude 3.5 Haiku 如何追踪字符位置来决定在哪里换行——这是一个只能从 token 中学会的“感知”任务。论文发现，模型对位置的表征在某些方面类似小鼠的“位置细胞”和“边界细胞”，既可以理解为一族离散特征，也可以理解为被注意力操纵的一维特征流形。
- 方法: 在换行任务上使用归因图、特征几何分析与干预；构造能骗过该机制的“视觉错觉”。
- 注: 一个直接用神经科学词汇（位置细胞、边界细胞、流形）描述语言模型机制的案例。
- 论文: https://transformer-circuits.pub/2025/linebreaks/index.html (Transformer Circuits Thread)
- 页面: https://transformer-circuits.pub/2025/linebreaks/index.html

#### Interpretability of artificial neural network models in artificial intelligence versus neuroscience — Kohitij Kar, Simon Kornblith, Evelina Fedorenko (2022)
- 类型: 综述与观点 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型, 语言模型, 人类
- 核心想法: 解释一个模型，与用模型去解释大脑，是两件不同的事。
- 内容: 一篇简短的观点文章，区分同用“可解释性”一词的两种目标：在 AI 中，是解释模型如何产生输出；在神经科学中，是把模型当作能预测并解释生物数据的机制性说明。文章认为两者需要不同的证据标准。
- 方法: 对 AI 与神经科学中可解释性实践的概念比较。
- 注: 回答 Amber“机制可解释性与 NeuroAI 工具如何比较”这个问题的好起点。没有开放许可图片，卡片以文字呈现。
- 论文: https://doi.org/10.1038/s42256-022-00592-3 (Nature Machine Intelligence 4, 1065–1067) doi:10.1038/s42256-022-00592-3

#### Zoom In: An Introduction to Circuits — Chris Olah, Nick Cammarata, Ludwig Schubert, Gabriel Goh, Michael Petrov, Shan Carter (2020)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 像细胞生物学借助显微镜那样，放大去看神经元及其连接。
- 内容: Distill“Circuits”系列的开篇文章，主张视觉模型（InceptionV1）中神经元之间的连接包含有意义、可读的算法，例如由更早的边缘检测器组装而成的曲线检测器。文章把可解释性看作关于神经网络的自然科学，并把这一转变比作显微镜对生物学的意义。
- 方法: 在 InceptionV1 中做特征可视化，并人工分析神经元之间的权重。
- 注: “模型神经科学”立场的奠基文本；回路研究后来转到 transformer-circuits.pub 继续。
- 论文: https://distill.pub/2020/circuits/zoom-in/ (Distill) doi:10.23915/distill.00024.001
- 页面: https://distill.pub/2020/circuits/zoom-in/

#### Understanding the role of individual units in a deep neural network — David Bau, Jun-Yan Zhu, Hendrik Strobelt, Agata Lapedriza, Bolei Zhou, Antonio Torralba (2020)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 在视觉网络上做“单神经元记录”和“刺激”。
- 内容: “网络解剖”方法识别场景分类 CNN 和场景生成 GAN 中单个隐藏单元的语义，发现许多单元对应具体的物体概念。打开或关闭 GAN 中的一小组单元，就能在生成场景中按上下文添加或移除物体——这是从神经科学借来的“损毁与刺激”逻辑。
- 方法: 把单元激活与分割标签做概念匹配；在 GAN 中消融和激活单元。
- 论文: https://doi.org/10.1073/pnas.1907375117 (PNAS 117, 30071–30078) doi:10.1073/pnas.1907375117
- 代码: https://github.com/davidbau/dissect

#### Could a Neuroscientist Understand a Microprocessor? — Eric Jonas, Konrad Paul Kording (2017)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 脑模型
- 核心想法: 在一个早已知道答案的系统上，检验神经科学的工具。
- 内容: 把一块经典微处理器当作“模式生物”，对它做一整套标准神经科学分析：损毁、调谐曲线、连接组、降维。这些方法能揭示一些结构，却无法还原处理器已知的信息处理层级，提示无论数据有多少，这类方法本身可能都不够。
- 方法: 模拟运行游戏的 MOS 6502 芯片；做损毁、调谐、连接与降维分析。
- 注: “模型神经科学”的镜像：追问大脑研究方法能否解释一个人工系统——这正是今天可解释性对神经网络所做的尝试。
- 论文: https://doi.org/10.1371/journal.pcbi.1005268 (PLOS Computational Biology 13(1): e1005268) doi:10.1371/journal.pcbi.1005268

## 权重空间学习

把一个模型的全部权重当作研究对象，就像连接组之于大脑：读取其他网络权重的网络、生成或“编程”权重的模型、在权重空间里直接编辑与合并、直接从权重里读出回路，以及权重空间的对称性与几何。

### 权重即数据与模型动物园

以其他网络的权重为输入的网络，以及供它们学习的已训练模型群体。

#### A Survey of Weight Space Learning: Understanding, Representation, and Generation — Xiaolong Han, Zehong Wang, Bo Zhao, Binchi Zhang, Jundong Li, Damian Borth, … et al. (2026)
- 类型: 综述与观点 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型, 语言模型
- 核心想法: 一张把权重当作数据的领域地图。
- 内容: 第一份统一的“权重空间学习”分类综述：把神经网络权重当作可分析、可建模的领域。它把这一领域分成权重空间理解（几何与对称性）、权重空间表征（基于权重的嵌入）和权重空间生成（超网络与生成模型）三部分，并涵盖模型检索、持续学习与联邦学习、架构搜索和无数据重建等应用。
- 方法: 文献综述，附带整理好的论文清单。
- 注: 想了解这一领域的术语，可以从这里开始。论文为 arXiv 默认许可，没有配图。
- 论文: https://arxiv.org/abs/2603.10090 (arXiv preprint)
- 代码: https://github.com/Zehong-Wang/Awesome-Weight-Space-Learning

#### WeightCLIP: Aligning Datasets and Models for Weight Space Learning — Aron Asefaw, Konstantinos Tzevelekakis, Damian Falk, Léo Meynent, Damian Borth (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 像 CLIP，只不过配对的是一个数据集和在它上面训练出的权重。
- 内容: 用对比学习目标对齐两个潜空间：一个来自网络权重的自编码器，另一个来自该网络训练所用数据集样本的编码器。与数据集对齐的权重表征可用于检索、把数据集映射到能解码出强模型的表征，以及一种优于常规微调的潜空间精修步骤。
- 方法: 权重自编码器加数据集编码器，用对比学习对齐；生成与潜空间精修。
- 论文: https://arxiv.org/abs/2607.03551 (ICML 2026)

#### Graph Metanetworks for Processing Diverse Neural Architectures — Derek Lim, Haggai Maron, Marc T. Law, Jonathan Lorraine, James Lucas (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 把网络画成一张参数图，再用图神经网络去读。
- 内容: 把任意输入网络变成一张图，图的边携带它的参数，再用图神经网络处理这张图，即“元网络”（metanetwork）。Graph Metanetworks 能处理多头注意力、归一化、卷积、ResNet 块和群等变层，这些是早期权重空间架构做不到的；论文还证明了它的表达能力，以及对“不改变输入网络函数”的参数对称性的等变性。
- 方法: 为多种层类型构造参数图；在图上运行 GNN；证明表达能力与等变性。
- 论文: https://arxiv.org/abs/2312.04501 (ICLR 2024 (spotlight))

#### Graph Neural Networks for Learning Equivariant Representations of Neural Networks — Miltiadis Kofinas, Boris Knyazev, Yan Zhang, Yunlu Chen, Gertjan J. Burghouts, Efstratios Gavves, … et al. (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 网络的计算图，就是读取它的合适输入格式。
- 内容: 把神经网络表示为参数的计算图（“神经图”），使图神经网络和 Transformer 能在保持置换对称性的同时处理它们，一个模型即可覆盖多种架构。应用于隐式神经表示的分类与编辑、泛化预测和学习优化。
- 方法: 以权重和偏置为节点和边特征的神经图；GNN 与 Transformer 编码器。
- 论文: https://arxiv.org/abs/2403.12143 (ICLR 2024)
- 代码: https://github.com/mkofinas/neural-graphs

#### Towards Scalable and Versatile Weight Space Learning — Konstantin Schürholt, Michael W. Mahoney, Damian Borth (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 像读句子一样，一个权重 token 接一个地读网络。
- 内容: SANE 把一个网络的权重按层分块、当作一串 token 来处理，从而把更大、架构各异的模型放进同一个表征空间，扩展了超表征方法。它能从逐层嵌入中还原全局模型属性，还能依次生成未见过的网络；在权重表征基准上达到或超过以往方法，尤其在新任务初始化和较大的 ResNet 上。
- 方法: 对权重子集做序列化切分；Transformer 自编码器；在多个模型动物园上做判别与生成评估。
- 论文: https://arxiv.org/abs/2406.09997 (ICML 2024)
- 代码: https://github.com/HSG-AIML/SANE

#### Equivariant Architectures for Learning in Deep Weight Spaces — Aviv Navon, Aviv Shamsian, Idan Achituve, Ethan Fetaya, Gal Chechik, Haggai Maron (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 尊重权重的对称性，网络就能从其他网络中学习。
- 内容: 设计了一种网络（DWSNets），以预训练 MLP 的原始权重和偏置为输入，并尊重它们的置换对称性：隐藏神经元换个顺序不会改变函数，所以层被设计为对这种置换等变。论文刻画了这些对称性下所有仿射等变层和不变层，并用池化、广播和全连接三种操作实现它们。
- 方法: 刻画 MLP 权重空间之间的线性等变映射；在隐式神经表示分类、正弦回归与域适应上评估。
- 论文: https://arxiv.org/abs/2301.12780 (ICML 2023)
- 代码: https://github.com/AvivNavon/DWSNets

#### Permutation Equivariant Neural Functionals — Allan Zhou, Kaien Yang, Kaylee Burns, Adriano Cardace, Yiding Jiang, Samuel Sokota, … et al. (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 以整张网络为输入的函数。
- 内容: 提出神经泛函网络（NFN）：处理其他网络权重或梯度的网络，由 NF 层构成，通过参数共享使其对隐藏神经元的置换对称性等变。NFN 可以预测分类器的泛化、为初始化生成“中奖彩票”稀疏掩码，并对隐式神经表示进行分类或编辑。
- 方法: 在 MLP 与 CNN 权重上、按对称性推导参数共享的 NF 层。
- 论文: https://arxiv.org/abs/2302.14040 (NeurIPS 2023)
- 代码: https://github.com/AllanYangZhou/nfn

#### Model Zoos: A Dataset of Diverse Populations of Neural Network Models — Konstantin Schürholt, Diyar Taskiran, Boris Knyazev, Xavier Giró-i-Nieto, Damian Borth (2022)
- 类型: 数据集 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 一个以训练好的网络为样本的数据集。
- 内容: 一个用来研究“网络群体”的数据集：在八个图像数据集上、以不同超参数训练的 27 个模型动物园，共 50,360 个不同模型及其稀疏化孪生体，记录了训练过程中超过 384 万个模型状态。附有对这些动物园的分析和下游任务基准。
- 方法: 在超参数网格上系统地训练 27 个动物园；公开训练过程中的检查点和基准任务。
- 论文: https://arxiv.org/abs/2209.14764 (NeurIPS 2022 Datasets and Benchmarks Track)
- 代码: https://github.com/ModelZoos/ModelZooDataset
- 数据: https://github.com/ModelZoos/ModelZooDataset

#### Hyper-Representations: Self-Supervised Representation Learning on Neural Network Weights for Model Characteristic Prediction — Konstantin Schürholt, Dimche Kostadinov, Damian Borth (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 把一群训练好的网络当作数据集，学习它的表征。
- 内容: 用自监督学习为整群网络的权重学习“超表征”（hyper-representation），为权重空间设计了专门的数据增强和基于注意力的编码器。学到的表征能还原模型特性，在预测超参数、测试准确率和泛化差距上超过以往方法，在分布外设置中也是如此。
- 方法: 在模型动物园权重上训练带权重空间数据增强的自监督注意力编码器。
- 注: 圣加仑（Borth 团队）这一研究脉络的起点，后来发展为 SANE 和 Theta。论文为 arXiv 默认许可，没有配图。
- 论文: https://arxiv.org/abs/2110.15288 (NeurIPS 2021)

#### Predicting Neural Network Accuracy from Weights — Thomas Unterthiner, Daniel Keysers, Sylvain Gelly, Olivier Bousquet, Ilya Tolstikhin (2020)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 网络的权重本身就说明了它有多好。
- 内容: 证明只看一个已训练网络的权重、不给它任何输入，就能预测它的测试准确率。即使只用权重的简单统计量，预测器给网络按性能排序的 R² 也超过 0.98，并且能迁移到在未见过的数据集和架构上训练的网络。作者公开了在四个数据集上训练的 12 万个卷积网络。
- 方法: 在 12 万个小型 CNN 的权重统计量上训练预测器，在未见过的数据集和架构上评估排序能力。
- 注: 引用的是 arXiv 版本，未确认有同行评审版本。论文为 arXiv 默认许可，没有可用的开放许可图片，卡片以文字显示。
- 论文: https://arxiv.org/abs/2002.11448 (arXiv preprint)

### 权重基础模型与权重空间编程

面向众多网络权重的单一模型，以及直接读写权重的大语言模型。

#### GeoSANE: Learning Geospatial Representations from Models, Not Data — Joelle Hanna, Damian Falk, Stella X. Yu, Damian Borth (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 在模型上预训练，而不是在数据上。
- 内容: GeoSANE 不再用卫星数据预训练又一个遥感模型，而是从现有地理空间基础模型和任务模型的权重中学习一个共享表征，并按需为目标架构生成权重。在十个数据集和 GEO-Bench 上，生成的模型优于从头训练，达到或超过遥感基础模型，在生成轻量网络时也优于剪枝或蒸馏。
- 方法: 在多样的 Hugging Face 模型集合上做 SANE 式权重表征；为分类、分割与检测生成权重。
- 论文: https://arxiv.org/abs/2603.23408 (CVPR 2026)
- 页面: https://hsg-aiml.github.io/GeoSANE/

#### Weight Oracles: Reading Neural Network Weights with Language Models — Krishna Kabra, Constantin Venhoff, Christian Schroeder de Witt (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 通过读权重而不是试探行为来审计模型。
- 内容: 微调语言模型，让它只读目标网络的原始权重就能诊断网络，无需行为测试。解释用的大语言模型先学会根据权重模拟小型 Transformer 的前向计算（留出集准确率 99%）；随后一个只用良性权重病理训练的“预言机”可以零样本检测未见过的后门：对注意力路由型后门 AUROC 为 0.93，在多样的威胁集合上为 0.81。
- 方法: 用分阶段课程和外部计算链微调解释用大语言模型；零样本后门检测。
- 注: 目标网络是玩具规模；作者指出扩展到真实模型规模是主要的未解问题。论文为 arXiv 默认许可，没有配图。
- 论文: https://arxiv.org/abs/2610.07334 (arXiv preprint; spotlight, NeurIPS 2026 Workshop on Neural Network Artifacts as a New Data Modality)

#### Sparks of Weight-Space Programming: LLMs can natively read & write neural network weights — Rikiya Takehi, Jayden Teoh, Alex Zhang, Omar Khattab (2026)
- 类型: 项目与计划 · 方式: 计算机内 · 系统: 语言模型, 视觉模型
- 核心想法: 让大语言模型像读写代码一样读写权重。
- 内容: MIT CSAIL 的一篇研究博客，提出“权重空间编程”（Weight-Space Programming）：把网络权重当作程序，由通用大语言模型直接读写，不用梯度。文中的前沿模型读 17,253 个原始权重就能判断一个策略在玩哪款游戏；只改动 3.5% 的权重就修好一个失败的驾车策略（成功率从 0% 到 100%）；改动 Qwen3.5-0.8B 0.016% 的权重来消除推理循环，使 MATH-500 从 7.9% 升到 48.1%。
- 方法: 向前沿大语言模型提供原始权重或 Python 环境，让它诊断、修复或从零写出网络，再评估其行为。
- 注: 博客文章（2026 年 11 月 2 日），未经同行评审；结果尚早，大多在小网络上。发表后很快催生了一批后续预印本。
- 页面: https://rikiyat.github.io/blog/weight-space-programming/

#### Theta: A Foundation Model of Neural Networks — Boris Knyazev, Urban Lutz, Damian Falk, David Jin, Aron Asefaw, Léo Meynent, … Damian Borth (2026)
- 类型: 模型 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型, 语言模型, 语音与音频模型
- 核心想法: 像图像模型从像素中学习一样，从网络本身学习。
- 内容: Weight Space Labs 的 Theta 是一个 30 亿参数的模型（另有 2 亿和 10 亿参数版本），直接在 5 万个精选开放权重网络的权重上训练，这些网络选自 Hugging Face 上超过 320 万个模型（共 1700 亿个权重 token）。它把任意网络编码成紧凑的潜表示，再解码回可用的权重：94% 的模型在潜空间中的最近邻来自同一领域；ResNet-50 压缩 2 倍后解码，ImageNet top-1 为 60.4%，在潜空间精修 10 步后为 67.4%（原模型 76.3%）；一个小型 CIFAR-10 CNN 在潜空间中移动，达到 66% 测试准确率所需步数比在权重上用 Adam 少 2.8 倍。
- 方法: 在切分为 token 的权重上训练变分自编码器，并处理权重对称性；在精选的 Hugging Face 模型动物园上预训练；测试嵌入、重建、精修与潜空间优化。
- 注: 2026 年 12 月 8 日发布（项目页），arXiv 预印本于 12 月 15 日上线。数字来自该实验室自己的报告，尚未经同行评审。这就是 Amber 所说的 “whole weight lab” 的工作。 首版构建曾把它放在“表征迁移”下，现移到这里。
- 论文: https://arxiv.org/abs/2612.25075 (arXiv preprint)
- 页面: https://weightspacelabs.ai/theta/
- 代码: https://github.com/weightspacelabs/theta
- 数据: https://huggingface.co/collections/weightspacelabs/theta

#### Weight Space Reasoning: Reading and Writing Weights of Computer Vision Models — Moritz Grävinghoff, Aron Asefaw, Tobias Ettling, Konstantinos Tzevelekakis, Léo Meynent, Damian Falk, … et al. (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型, 视觉模型
- 核心想法: 给大语言模型看权重的统计量，它就能对权重进行推理。
- 内容: 提出“权重空间推理”：不训练专门的权重空间模型，而是给现成的大语言模型一段任务描述、查询网络的紧凑表示和几个示例。前沿开放权重和闭源大语言模型能预测视觉模型的性能、超参数和训练数据，还能从零生成准确率一般但能工作的小分类器；逐层权重统计量作为输入比原始权重高效得多。
- 方法: 用原始权重、逐层统计量或学到的嵌入提示大语言模型；评估预测与生成任务。
- 论文: https://arxiv.org/abs/2612.13259 (arXiv preprint)

#### Looped Weight-Space Programming: LLM-Written Transformers for Long Algorithmic Reasoning — Abdelrahman Elsayed, Ahmed Heakl, Abdelrahman Shaker, Fahad Khan, et al. (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 有些解装得进权重，却训练不出来；语言模型可以直接把它写出来。
- 内容: 语言模型不再用文字一步步执行算法，而是把算法的一步直接写进 Transformer 模块的权重，再按输入需要循环执行。一个只有 2 万个权重、由模型“写”出的网络，能解出 Maze-Hard 测试集中 100% 的迷宫；同样的架构用梯度下降训练，结果是 0%。这些写出的权重在 100,000 × 100,000 的迷宫上依然有效，同一方法在另外八个基准上也达到 100%。
- 方法: 由 LLM 编写用公式设定每个权重的代码，在开发集上修订，然后循环执行该模块。
- 注: 结果来自作者自己的评测。写出的权重处在很窄的峰上：混入少量随机权重，准确率就降到 0%。
- 论文: https://arxiv.org/abs/2612.41432 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.41432
- 代码: https://github.com/mbzuai-oryx/LoopedWSP

#### Weight-Space Programming as Compilation — Ahmed Bahloul (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型, 视觉模型
- 核心想法: 把权重当作机器码：写好程序，编译出网络。
- 内容: wsp-compiler 不让语言模型去写权重，而是把可读的 Python 逻辑确定性地编译成网络权重，不用梯度下降。据报告，它在八项 WeightBench 任务上平均得分 0.962，高于语言模型基线。编译出的网络包括精确的 A* 搜索和一个三层的 RISC 处理器，其中的规则还能反编译回可读形式。
- 方法: 通过拼接、指纹识别、语法树下降和剪枝，把 Python 编译成 PyTorch 权重。
- 注: 单一作者的预印本，代码开放。
- 论文: https://arxiv.org/abs/2612.46094 (arXiv preprint)
- 页面: https://ahmedehabb.github.io/blog/2026/weight-space-programming-as-compilation/
- 代码: https://github.com/ahmedehabb/wsp-compiler

#### A Systematic Study into Weight-Space Programming — Jiawen Dai, Yue Song (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型, 视觉模型
- 核心想法: 语言模型能从权重里读出网络知道什么，但写权重还写不过训练。
- 内容: 语言模型读写其他网络的权重，能做到什么程度？GPT-6.2 Astra 只看训练好的权重，一次都没有运行，就还原出一个小型图像分类器的全部十个 CIFAR-10 类别标签；它还在没见过任何图像的情况下构造出有用的视觉特征。不过，它最好的程序仍然依赖对数据的拟合，并且始终不如常规训练。
- 方法: 让同一个模型在多种架构和任务上既读又写，并改变它可用的工具、训练样例和反馈。
- 注: 可与 GRPO 对比研究（ding-2026-wsp-versus-grpo）和 wsp-compiler 一起读。
- 论文: https://arxiv.org/abs/2612.48142 (arXiv preprint)
- 页面: https://jiawen-dai.github.io/Systematic-Study-WSP-Page/

### 生成权重

超网络、参数扩散，以及从提示直接生成权重的生成器。

#### Accelerating Training with Neuron Interaction and Nowcasting Networks — Boris Knyazev, Abhinav Moudgil, Guillaume Lajoie, Eugene Belilovsky, Simon Lacoste-Julien (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型, 语言模型
- 核心想法: 让一个读权重的网络预测训练将走向哪里。
- 内容: NiNo 在 Adam 训练过程中定期“临近预测”网络在不远未来的参数，用的是基于神经元连接关系的图神经网络。通过建模神经元之间（包括 Transformer 中）的相互作用，它比早期的权重临近预测网络更准确，在视觉和语言任务上把 Adam 训练加速最多 50%。
- 方法: 每隔几步 Adam 更新，用神经图上的 GNN 预测未来参数。
- 论文: https://arxiv.org/abs/2409.04434 (ICLR 2025)
- 代码: https://github.com/SamsungSAILMontreal/nino

#### Text-to-LoRA: Instant Transformer Adaption — Rujikorn Charakorn, Edoardo Cetin, Yujin Tang, Robert Tjarko Lange (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 用文字描述一个任务，拿到完成它的权重。
- 内容: Text-to-LoRA（T2L）是一个超网络，只需一次前向计算，就能根据一段自然语言任务描述为大语言模型生成 LoRA 适配器。它在 9 个预训练 LoRA 适配器上训练，重建出的适配器在对应测试集上与专门训练的适配器表现相当；它还能压缩数百个 LoRA，并零样本泛化到未见过的任务。
- 方法: 以任务描述嵌入为条件的超网络，通过重建和监督微调训练。
- 论文: https://arxiv.org/abs/2506.06105 (ICML 2025)
- 代码: https://github.com/SakanaAI/text-to-lora

#### Drag-and-Drop LLMs: Zero-Shot Prompt-to-Weights — Zhiyuan Liang, Dongwen Tang, Yuhao Zhou, Xuanlei Zhao, Mingjia Shi, Wangbo Zhao, … et al. (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型, 多模态模型
- 核心想法: 输入提示，输出权重，不需要训练。
- 内容: DnD 把少量无标注的任务提示直接映射为 LoRA 权重更新：文本编码器把提示变成条件嵌入，级联的超卷积解码器在几秒内输出完整的 LoRA 矩阵。论文报告其开销比全量微调最多低 12,000 倍，在未见过的推理、数学、代码和多模态基准上，比最强的训练用 LoRA 平均最多高 30%。
- 方法: 提示与检查点配对数据；文本编码器加超卷积参数生成器。
- 论文: https://arxiv.org/abs/2506.16406 (NeurIPS 2025)
- 页面: https://jerryliang24.github.io/DnD

#### Neural Network Diffusion — Kai Wang, Dongwen Tang, Boya Zeng, Yida Yin, Zhaopan Xu, Yukun Zhou, … et al. (2024)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 扩散模型可以像采样图像一样采样权重。
- 内容: p-diff 表明，标准的潜扩散模型可以生成高性能的网络参数：自编码器把一部分训练好的参数压缩为潜表示，扩散模型学会从噪声中合成这些潜表示。在多种架构和数据集上，生成的模型以很小的额外成本达到或超过训练所得模型，而且不是训练检查点的复制品。
- 方法: 参数自编码器加潜扩散；把生成模型与训练模型比较，并检验是否记忆。
- 注: 引用的是 arXiv 版本；其 ICLR 2024 投稿已撤回。
- 论文: https://arxiv.org/abs/2402.13144 (arXiv preprint)
- 代码: https://github.com/NUS-HPC-AI-Lab/Neural-Network-Diffusion

#### Learning to Learn with Generative Models of Neural Network Checkpoints — William Peebles, Ilija Radosavovic, Tim Brooks, Alexei A. Efros, Jitendra Malik (2022)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型, 机器人与身体
- 核心想法: 把想要的损失作为提示输入生成模型，得到对应的权重。
- 内容: 在一个神经网络检查点数据集上训练条件扩散 Transformer（G.pt）：给定起始参数和“提示”的损失、误差或回报，它预测能达到该目标的参数更新。测试时只需一次更新就能优化参数未见过的网络，能采样出多模态的解，并且规模扩展性良好，适用于监督学习和强化学习。
- 方法: 在展平参数上运行的扩散 Transformer，以当前参数和目标指标为条件。
- 注: 引用的是 arXiv 版本，未确认有同行评审版本。
- 论文: https://arxiv.org/abs/2209.12892 (arXiv preprint)
- 视频: https://www.wpeebles.com/images/Gpt/website_model.mp4
- 页面: https://www.wpeebles.com/Gpt
- 代码: https://www.github.com/wpeebles/G.pt

#### Parameter Prediction for Unseen Deep Architectures — Boris Knyazev, Michal Drozdzal, Graham W. Taylor, Adriana Romero-Soriano (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 跳过训练：直接预测一个从未见过的网络的权重。
- 内容: 构建了包含多种架构计算图的数据集 DeepNets-1M，并训练一个图超网络，一次前向计算就能预测一个未见过网络的全部参数，即使在 CPU 上也只需不到一秒。它预测了 ResNet-50 的全部 2400 万个参数，使其在 CIFAR-10 上达到 60% 准确率；在 ImageNet 上部分网络的 top-5 准确率接近 50%。
- 方法: 在 DeepNets-1M 架构上为 CIFAR-10 和 ImageNet 训练的图超网络（GHN-2）。
- 论文: https://arxiv.org/abs/2110.13100 (NeurIPS 2021)
- 代码: https://github.com/facebookresearch/ppuda

#### HyperNetworks — David Ha, Andrew Dai, Quoc V. Le (2016)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型, 视觉模型
- 核心想法: 一个“基因型”网络写出一个“表型”网络。
- 内容: 由一个网络（超网络）生成另一个网络的权重，作者把这种关系比作基因型与表型。超网络端到端训练，为 LSTM 生成不共享的权重，在字符级语言建模、手写生成和机器翻译上接近当时最好的结果；用于卷积网络时，以更少的可学习参数取得了不错的图像识别结果。
- 方法: 小网络输出主 LSTM 或 CNN 的层权重；用反向传播联合训练。
- 论文: https://arxiv.org/abs/1609.09106 (ICLR 2017)
- 页面: https://blog.otoro.net/2016/09/28/hyper-networks/

### 编辑与合并权重

直接在权重空间中改写事实、叠加任务向量与合并模型。

#### Can Weight-Space Programming Replace GRPO for LLM Post-Training? — Kuiye Ding, Zhen Huang, Han Chen, Ying Zhang, Lu Qin, Hanchen Wang (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 权重空间编程报告的增益，大部分是在修格式和终止，而不是让模型推理得更好。
- 内容: 检验“权重空间编程”（WSP，让语言模型智能体不用梯度直接改写另一个模型的权重）能否取代强化学习做后训练。在四个推理基准上用对等的实验方案与 GRPO 比较，并用“格式—内容拆分”把“救回原本答对但没被解析的答案”与真正的内容提升区分开。结论是 WSP 修的是格式和终止：在基础答案已能被解析的题目上，它只在 20 个设置中的 1 个有提升，GRPO 是 12 个。增益主要来自缩放一两个 token 的嵌入，而完全不改权重的约束解码就能达到同样效果。
- 方法: 在多个语言模型和四个推理基准上以对等方案比较 WSP 与 GRPO，配合格式—内容拆分、对编辑的消融、约束解码基线和跨任务迁移测试。
- 注: 预印本（CC BY 4.0），2026 年 12 月 16 日发布。这是对 takehi-2026-weight-space-programming 的批评性跟进，建议两篇对照着读。
- 论文: https://arxiv.org/abs/2612.25872 (arXiv preprint)

#### WSP4VLA: Cross-Task Generalization in Weight Space Programming for Vision-Language-Action Models — Hankyeol Kim, Jinwoo Park, Woojun Lee, Jaeik Park, et al. (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 机器人与身体, 多模态模型
- 核心想法: 可以共享的是修改的方法，而不是修改的结果。
- 内容: 语言模型编写的程序只修改机器人策略中的一个视觉投影层，使其适应旋转的相机或模糊的图像。相机旋转时，SmolVLA 编辑前的成功率为 59.6%，直接套用其他任务的更新为 58.0%，而在每个任务自己的图像上重新运行同一程序则升至 77.7%。可见，规则比它产生的权重更容易迁移。
- 方法: 用同一程序让受扰图像的投影输出逼近清晰图像的输出，在 LIBERO 与 Meta-World 上测试 SmolVLA 和 X-VLA。
- 注: 只在仿真中测试了一个程序；部分设置下，清晰图像上的成功率有所下降。
- 论文: https://arxiv.org/abs/2612.41035 (arXiv preprint)
- 页面: https://dsba-lab.github.io/WSP4VLA/

#### Evolutionary Optimization of Model Merging Recipes — Takuya Akiba, Makoto Shing, Yujin Tang, Qi Sun, David Ha (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型, 多模态模型
- 核心想法: 让进化去寻找混合模型的配方。
- 内容: 用进化搜索来发现如何合并多样的开源模型，既在参数空间里（权重如何混合），也在数据流空间里（token 经过哪些层）。该方法得到了一个会数学推理的日语大语言模型，在日语基准上达到当时最好的结果，在没有针对这些任务训练的情况下超过了更大的模型；还得到一个能理解日本文化的视觉语言模型。
- 方法: 用 CMA-ES 搜索现有开放模型的合并系数与层路由。
- 论文: https://arxiv.org/abs/2403.13187 (Nature Machine Intelligence (2025)) doi:10.1038/s42256-024-00975-8
- 视频: https://sakana.ai/assets/evolutionary-model-merge/BothSpace.mp4
- 页面: https://sakana.ai/evolutionary-model-merge/

#### Steering Language Models with Weight Arithmetic — Constanza Fierro, Fabien Roger (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 通过移动权重而不是激活来引导行为。
- 内容: 把两个小规模微调（一个诱发某种行为、一个诱发其反面）的权重变化相减，从而在权重空间中分离出一个行为方向，再加上或减去这个方向。与激活引导相比，权重引导在分布外往往泛化得更远；它能减少任务微调带来的谄媚和过度拒绝，并初步表明：把微调更新与一个“邪恶”权重方向相比较，可以发现突现的错位（emergent misalignment）。
- 方法: 在 Qwen2.5-7B-Instruct 等模型上做对比微调；叠加权重方向；用余弦相似度监测更新。
- 论文: https://arxiv.org/abs/2511.05408 (ICLR 2026)

#### Mass-Editing Memory in a Transformer — Kevin Meng, Arnab Sen Sharma, Alex Andonian, Yonatan Belinkov, David Bau (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 把成千上万条记忆直接写进权重。
- 内容: MEMIT 把直接的权重编辑从单个事实扩展到大量事实：一次就能把数千条新关联写入 GPT-J（60 亿参数）和 GPT-NeoX（200 亿参数），比以往的编辑方法高出几个数量级。
- 方法: 定位存储事实关联的 MLP 层，再求解一次批量的多层权重更新。
- 注: ROME 的后续工作（ROME 收录在“可解释性 → 引导与编辑”中）。
- 论文: https://arxiv.org/abs/2210.07229 (ICLR 2023)
- 页面: https://memit.baulab.info
- 代码: https://memit.baulab.info

#### Editing Models with Task Arithmetic — Gabriel Ilharco, Marco Tulio Ribeiro, Mitchell Wortsman, Suchin Gururangan, Ludwig Schmidt, Hannaneh Hajishirzi, … et al. (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型, 语言模型
- 核心想法: 技能是权重空间中可以加减的向量。
- 内容: 任务向量就是微调后的权重减去预训练权重，是权重空间中的一个方向。把它取反会降低该任务上的表现、其他任务几乎不受影响；把几个任务向量相加能同时提升多个任务；而“A 之于 B 如同 C 之于 D”式的类比，能用三个任务向量在没有第四个任务数据的情况下提升第四个任务。
- 方法: 取微调前后的权重差；在视觉和语言模型上做取反、相加与类比。
- 论文: https://arxiv.org/abs/2212.04089 (ICLR 2023)
- 代码: https://github.com/mlfoundations/task_vectors

#### TIES-Merging: Resolving Interference When Merging Models — Prateek Yadav, Derek Tam, Leshem Choshen, Colin Raffel, Mohit Bansal (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型, 视觉模型
- 核心想法: 合并模型时，让每个参数为自己的符号投票。
- 内容: 把多个针对特定任务微调的模型合并为一个多任务模型时，参数之间有两种干扰会丢失信息：冗余的微小变化，以及不同模型在参数符号上的分歧。TIES-Merging 先剪掉微小变化，再为每个参数“选举”一个符号，只合并与之一致的值；它在多种模态、模型规模和架构上都优于以往的合并方法。
- 方法: 在任务向量上依次做修剪、符号选举和不相交合并。
- 论文: https://arxiv.org/abs/2306.01708 (NeurIPS 2023)
- 代码: https://github.com/prateeky2806/ties-merging

#### Fast Model Editing at Scale — Eric Mitchell, Charles Lin, Antoine Bosselut, Chelsea Finn, Christopher D. Manning (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 学会把一次纠正变成一次精确的权重编辑。
- 内容: MEND 训练一组小型辅助“编辑网络”：拿到单个期望输入输出对产生的梯度后，通过低秩分解把它变换成对预训练模型权重的快速局部编辑。即使对超过 100 亿参数的模型，也能在一块 GPU 上一天内训练完成，并可编辑 T5、GPT、BERT 和 BART 模型。
- 方法: 在秩一梯度因子上运行的编辑 MLP；在大语言模型的事实编辑上评估。
- 论文: https://arxiv.org/abs/2110.11309 (ICLR 2022)
- 页面: https://sites.google.com/view/mend-editing

#### Model soups: averaging weights of multiple fine-tuned models improves accuracy without increasing inference time — Mitchell Wortsman, Gabriel Ilharco, Samir Yitzhak Gadre, Rebecca Roelofs, Raphael Gontijo-Lopes, Ari S. Morcos, … et al. (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型, 多模态模型
- 核心想法: 平均的是权重，不是预测。
- 内容: 与其只保留超参数搜索中最好的那个模型，不如把多个微调模型的权重直接平均（“模型汤”），这样常常能提高准确率和鲁棒性，而且推理和内存都不增加，因为微调后的模型往往落在同一个低误差盆地里。一个 ViT-G 模型汤在 ImageNet 上达到 90.94% 的 top-1 准确率，是当时的最好成绩。
- 方法: 对微调后的 CLIP、ALIGN 和 ViT-G 模型做均匀平均与贪心平均。
- 论文: https://arxiv.org/abs/2203.05482 (ICML 2022)
- 代码: https://github.com/mlfoundations/model-soups

### 从权重中读出回路

从参数本身做可解释性：权重稀疏模型、参数分解、基于权重的分析与模型差异比较。

#### Learning to Interpret Weight Differences in Language Models — Avichal Goel, Yoon Kim, Nir Shavit, Tony T. Wang (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 让一个微调过的模型解释它自己的权重差。
- 内容: 微调对模型权重的改变很难读懂，而微调数据又往往拿不到。差异解释微调（Diff Interpretation Tuning）在人工合成、带标签的权重差上训练一个适配器，让微调后的模型能用自然语言说出自己是怎样被改变的；在报告隐藏行为和总结新学到的知识两个场景中做了演示。
- 方法: 已知标签的合成权重差；把 DIT 适配器应用到兼容的微调模型上。
- 论文: https://arxiv.org/abs/2510.05092 (ICLR 2026)
- 代码: https://github.com/Aviously/diff-interpretation-tuning

#### Individual Parameters in Weight-Sparse Transformers Appear Interpretable — Arnau Marin-Llobet, Stefan Heimersheim (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 为每一个权重写一条百科词条。
- 内容: 追问单个权重能否在整个训练分布上被理解：描述在哪些输入上消融这个权重会改变模型的预测。一个自动化的大语言模型流程为每个权重写一句简短描述，只有当描述在留出文本上依然成立时才算数；稀疏 Transformer 中有 12% 到 31% 的权重得到了这样的描述，多于稠密 Transformer。
- 方法: 在留出文本上逐个消融权重；由大语言模型撰写描述并检验其泛化；比较稀疏与稠密模型。
- 注: 建立在 Gao 等人 2025 年的权重稀疏模型之上。
- 论文: https://arxiv.org/abs/2607.02964 (arXiv preprint)
- 页面: https://weightpedia.org/individual-parameters-in-sparse-transformers/

#### LLMs can discover symbolic features by looking at the weights of trained neural networks — Sebastian Johann Wetzel, Andreas Athenodorou, Adam Lantos (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 配上数值工具的语言模型，可以直接从训练好的网络权重里读出人能看懂的符号特征。
- 内容: 大语言模型能不能直接从网络权重里读出科学概念？作者只把权重和隐藏层之间的激活函数交给配有数值工具的语言模型（论文用的是 GPT 6.1 sol ultra），对象是在科学数据上训练的 8 个监督分类器和 12 个无监督标量嵌入模型。语言模型重建出这些网络，并找回决策边界、对称不变量和守恒量，结果与人工做的符号梯度分析相互对照；但当训练数据的真值有歧义，或多个特征在网络里交织时，它就会吃力。
- 方法: 只给语言模型提供在科学数据上训练的小网络的权重和激活函数，把它的解读与人工符号梯度分析的结果比较。
- 注: 预印本（CC BY 4.0），2026 年 12 月 15 日发布。被解读的都是小型科学模型，规模远小于本领域其他条目里的权重空间基础模型。
- 论文: https://arxiv.org/abs/2612.24624 (arXiv preprint)

#### What Language Model Agents Can Infer from the Weights of DNA and Protein Models — Charalampos Koilakos, Alexandros Tzanakakis, Ilias Georgakopoulos-Soares (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型, 其他动物
- 核心想法: 权重很容易透露结构，但要说出它的含义，仍需要一个带标签的例子。
- 内容: 语言模型能否只读权重，就判断一个 DNA 或蛋白质模型学到了什么？五个 LLM 智能体在沙盒中工作：不允许运行目标模型，而且权重在不改变功能的前提下被打乱。仅凭权重，Opus 5.5 在全部 54 次尝试中都排对了训练检查点的顺序；但即使给出八个无标签参照，也只在 36 次中的 13 次说对 DNA 模型的训练类群。每个类群给一个带标签的参照后，五个模型的准确率升到 92–100%。
- 方法: 让 LLM 智能体使用 Python 沙盒，禁止前向计算，对权重做保持功能的打乱，并逐级提供参照信息。
- 注: 可对照 kabra-2026-weight-oracles 与 wetzel-2026-symbolic-features-from-weights。arXiv 网页版没有图片文件，因此未配图。
- 论文: https://arxiv.org/abs/2612.39780 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.39780

#### Bilinear MLPs enable weight-based mechanistic interpretability — Michael T. Pearce, Thomas Dooms, Alice Rigg, Jose M. Oramas, Lee Sharkey (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型, 视觉模型
- 核心想法: 选择一种权重可以被直接读懂的架构。
- 内容: 双线性 MLP 是去掉逐元素非线性的门控线性单元，性能依然有竞争力，却可以完整地写成一个三阶张量。对其权重做特征分解，能在玩具任务、图像分类和语言建模中发现可解释的低秩结构；作者据此构造对抗样本、发现过拟合，并且仅凭权重就找出小语言模型中的回路。
- 方法: 对双线性张量做特征分解；在 MNIST、图像分类器和小语言模型上分析。
- 论文: https://arxiv.org/abs/2410.08417 (ICLR 2025)

#### Interpretability in Parameter Space: Minimizing Mechanistic Description Length with Attribution-based Parameter Decomposition — Dan Braun, Lucius Bushnaq, Stefan Heimersheim, Jake Mendel, Lee Sharkey (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 把权重本身分解为一个个机制。
- 内容: 基于归因的参数分解（APD）分解的是网络的参数而不是激活：分解出的成分加起来等于原始权重，对任一输入只需要少数几个，而且尽可能简单，目标是给出网络机制的最短描述。在玩具设置中，它还原了叠加中的特征、分离了被压缩的计算，并找到了跨层分布的表征。
- 方法: 利用归因，对参数成分做忠实性、最小性与简单性的联合优化。
- 注: 引用的是 arXiv 版本，未确认有同行评审版本。
- 论文: https://arxiv.org/abs/2501.14926 (arXiv preprint)

#### Stochastic Parameter Decomposition — Lucius Bushnaq, Dan Braun, Lee Sharkey (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 让权重层面的分解变得可行。
- 内容: 随机参数分解（SPD）让“线性参数分解”（把网络参数写成参数空间中一组稀疏使用的向量之和）比 APD 更易扩展、对超参数更不敏感。它能分解规模更大、更复杂一些的模型，避免学到的参数收缩，并在玩具模型中更好地找出真实机制。
- 方法: 对参数子成分做随机掩码，与因果中介分析相结合；开源代码库。
- 注: 引用的是 arXiv 版本，未确认有同行评审版本。
- 论文: https://arxiv.org/abs/2506.20790 (arXiv preprint)
- 代码: https://github.com/goodfire-ai/spd

#### A Toy Model of Interference Weights — Chris Olah, Nicholas L Turner, Tom Conerly (2025)
- 类型: 论文 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 并不是每个权重都有意义；有些只是叠加的代价。
- 内容: 当特征处于叠加态时，连接这些特征的权重也被迫叠加：这些“干扰权重”确实连接着特征，但本质上是模型并不想要的噪声。这篇笔记在玩具模型中演示了它们，比较了有原则的定义与启发式定义，并认为它们是从“单个样本的归因图”走向“对权重的全局回路分析”的核心障碍。
- 方法: 玩具模型实验，以及干扰权重的几种定义。
- 注: 一篇非正式笔记（2025 年 7 月 29 日）；作者请读者对所有结论保持低置信度。
- 论文: https://www.transformer-circuits.pub/2025/interference-weights/index.html (Transformer Circuits Thread (informal note))
- 页面: https://www.transformer-circuits.pub/2025/interference-weights/index.html

#### Weight-sparse transformers have interpretable circuits — Leo Gao, Achyuta Rajaram, Jacob Coxon, Soham V. Govande, Bowen Baker, Dan Mossing (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 训练接线稀疏到可以读懂的模型。
- 内容: OpenAI 训练了大多数权重为零的语言模型，使每个神经元只有少数几条连接，然后把模型修剪到只剩完成某个任务的回路。从这些稀疏模型中剪出的回路，比从预训练损失相当的稠密模型中剪出的小大约 16 倍；增加总参数量能改善“能力与可解释性”的帕累托前沿。论文还初步探索了与稠密模型之间的桥接。
- 方法: 权重稀疏预训练、针对任务的剪枝、回路评估，并公开可视化工具。
- 论文: https://arxiv.org/abs/2511.13653 (ICML 2026 (PMLR 306))
- 页面: https://openai.com/index/understanding-neural-networks-through-sparse-circuits/
- 代码: https://github.com/openai/circuit_sparsity

#### Sparse Crosscoders for Cross-Layer Features and Model Diffing — Jack Lindsey, Adly Templeton, Jonathan Marcus, Thomas Conerly, Joshua Batson, Christopher Olah (2024)
- 类型: 工具与方法 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 像比较两版代码一样比较两个模型。
- 内容: 提出稀疏交叉编码器（crosscoder），它是稀疏自编码器的变体，可以同时读写多个层。由于它在多个层之间、乃至多个模型之间学习同一组共享特征，可以化解跨层叠加，并实现“模型差异比较”（model diffing）：逐个特征地比较同一个模型微调前后，或者完全不同的模型。
- 方法: 在多个层或多个模型拼接的激活上做字典学习；初步实验。
- 注: 一篇研究进展更新（2024 年 10 月 25 日），作者请读者把它当作组会上的初步结果来看。它处理的是激活，但其模型差异比较的用途问的是权重中改变了什么。
- 页面: https://transformer-circuits.pub/2024/crosscoders/index.html

### 权重空间的对称性与几何

模式连通、置换对称、彩票假说与损失地形的形状。

#### The Role of Permutation Invariance in Linear Mode Connectivity of Neural Networks — Rahim Entezari, Hanie Sedghi, Olga Saukh, Behnam Neyshabur (2021)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 许多看似不同的山谷，可能只是同一个山谷的置换。
- 内容: 提出一个猜想：一旦考虑隐藏单元的置换对称性，SGD 找到的解之间的直线插值上很可能没有损失壁垒。大量实证尝试都没能推翻这一猜想，一个初步的理论结果也支持它；这对彩票假说、分布式训练和集成方法都有影响。
- 方法: 用模拟退火搜索神经元置换；在多种架构与任务上测量损失壁垒。
- 注: 引用的是 arXiv 版本：本次构建中未能从 arXiv 记录或 OpenReview 确认其正式发表场所。
- 论文: https://arxiv.org/abs/2110.06296 (arXiv preprint)

#### The Lottery Ticket Hypothesis: Finding Sparse, Trainable Neural Networks — Jonathan Frankle, Michael Carbin (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 一个大的随机网络里，藏着一个从一开始就“中了奖”的小网络。
- 内容: 剪枝可以去掉一个已训练网络 90% 以上的参数，但这些稀疏网络很难从头训练。论文发现，标准剪枝能找出一些子网络，它们原本的初始权重使其可以被训练（“中奖彩票”）：在 MNIST 和 CIFAR-10 上，规模只有全连接和卷积网络 10–20% 的中奖彩票能达到相当的准确率；比这更大时，它们学得更快、准确率更高。
- 方法: 迭代幅值剪枝，并把权重回退到原始初始化。
- 注: 后续工作：Frankle 等人《Linear Mode Connectivity and the Lottery Ticket Hypothesis》（ICML 2020，arXiv:1912.05671）把中奖彩票与对 SGD 噪声的稳定性联系起来。没有找到可用的图片或作者视频，卡片以文字显示。
- 论文: https://arxiv.org/abs/1803.03635 (ICLR 2019)

#### Visualizing the Loss Landscape of Neural Nets — Hao Li, Zheng Xu, Gavin Taylor, Christoph Studer, Tom Goldstein (2018)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 一幅训练所走过地形的图。
- 内容: 提出“滤波器归一化”，使不同网络的损失曲面图可以相互比较；再用这些可视化展示跳跃连接等架构选择、批大小等训练参数，如何改变训练所找到的极小值的形状及其泛化。
- 方法: 在权重空间中沿经过滤波器归一化的随机方向切片损失；绘制一维与二维图。
- 论文: https://arxiv.org/abs/1712.09913 (NeurIPS 2018)
- 代码: https://github.com/tomgoldstein/loss-landscape

#### Loss Surfaces, Mode Connectivity, and Fast Ensembling of DNNs — Timur Garipov, Pavel Izmailov, Dmitrii Podoprikhin, Dmitry Vetrov, Andrew Gordon Wilson (2018)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 好的解不是孤岛，而是由路径相连的。
- 内容: 证明深度网络分别训练得到的最优解，在权重空间中由简单曲线相连，沿这些曲线训练和测试准确率几乎不变，并给出了找到这些路径的方法。由此得到“快速几何集成”，在 CIFAR-10、CIFAR-100 和 ImageNet 上只用训练一个模型的时间就能训练出很强的集成。
- 方法: 在极小值之间训练贝塞尔曲线和折线路径；用循环学习率做集成。
- 论文: https://arxiv.org/abs/1802.10026 (NeurIPS 2018)
- 代码: https://github.com/timgaripov/dnn-mode-connectivity

#### Essentially No Barriers in Neural Network Energy Landscape — Felix Draxler, Kambis Veschgini, Manfred Salmhofer, Fred A. Hamprecht (2018)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 两个好网络之间，地形是平的。
- 内容: 借用化学中的“微动弹性带”方法，在 CIFAR-10 和 CIFAR-100 上为现代架构的极小值之间构造连续路径，发现这些路径在训练损失和测试损失上都基本是平的。这意味着网络有足够的容量在极小值之间做结构性变化，而且每个极小值除了平凡不变性带来的之外，至少还有一个为零的 Hessian 特征值。
- 方法: 用微动弹性带（AutoNEB）在独立训练的极小值之间寻找路径。
- 论文: https://arxiv.org/abs/1803.00885 (ICML 2018 (PMLR 80))

## 神经类器官与生物计算

把活的神经组织当作计算机：会学习任务的脑类器官与培养神经网络、组织中的储备池计算、类器官活动的基础模型、移植到动物脑中的类器官，以及出租“湿件”的平台。

### 类器官智能

这一研究方向及其路线图。

#### Computing inspired by the brain: a journey from algorithms to organoids — Paris Brown, Shyni Varghese (2026)
- 类型: 综述与观点 · 状态: 同行评审 · 系统: 类器官, 人类, 脑模型
- 核心想法: 一条谱系：逻辑、神经网络、神经形态芯片，再到活组织。
- 内容: 一篇综述，梳理类脑计算从符号逻辑、人工神经网络、神经形态处理器一路走到以活体神经类器官构建的生物混合计算机的演变，并讨论类器官智能的潜力及其面临的技术、生物与伦理挑战。
- 方法: 叙述性综述。
- 注: 适合作为把大脑、人工神经网络、神经形态硬件与类器官放在同一张图上的导览。无可用的开放许可图片。
- 论文: https://doi.org/10.1038/s43588-026-01012-x (Nature Computational Science 6:686–696) doi:10.1038/s43588-026-01012-x
- 页面: https://doi.org/10.1038/s43588-026-01012-x

#### Human brain organoids record the passage of time over multiple years — Irene Faravelli, Noelia Antón-Bolaños, Anqi Wei, Tyler Faits … Paola Arlotta (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 类器官, 人类
- 核心想法: 类器官并不停留在胎儿阶段：它们能计时好几年。
- 内容: 人脑类器官在体外培养了 5 年。它们在转录层面按细胞类型逐步“变老”，预测的表观基因组年龄与体外时间高度一致并与体内衰老平行；把老祖细胞混入年轻类器官后，它们跳过早期神经元类型，说明祖细胞“记得”自己在培养中度过的时间。
- 方法: 五年长期培养；转录组成熟模块、全基因组甲基化时钟与嵌合类器官实验。
- 注: 与类器官计算相关：底物的年龄与成熟度会改变组织的能力。
- 论文: https://doi.org/10.1038/s41586-026-10877-x (Nature 657:713–723) doi:10.1038/s41586-026-10877-x
- 页面: https://doi.org/10.1038/s41586-026-10877-x

#### Organoid Array Computing: The Design Space of Organoid Intelligence — Jenn Leung, Chloe Loewith, Ivar Frisch (2025)
- 类型: 论文 · 状态: 同行评审 · 系统: 类器官
- 核心想法: 在生物学准备好之前，先把类器官计算机的架构设计出来。
- 内容: 来自 Antikythera“合成智能”工作室的一篇设计取向文章，把类器官智能视为一种可能的新型 AI，勾画由类器官阵列、按模态分工的节点与接口组成的体外/计算机内混合架构。它描绘的是设计空间，而非实验结果。
- 方法: 思辨设计与架构提案。
- 注: 与“联网类器官系统”最接近的设计先例；关于在类器官之间传递习得内容的设想仍是提案。未找到可用图片。
- 论文: https://doi.org/10.1162/ANTI.5CZM (Antikythera Digital Journal (MIT Press)) doi:10.1162/ANTI.5CZM
- 页面: https://ualresearchonline.arts.ac.uk/id/eprint/24036/

#### Human neural organoid microphysiological systems show the building blocks necessary for basic learning and memory — Dowlette-Mary Alam El Din, Leah Moenkemoeller, Alon Loeffler, Forough Habibollahi … et al. (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 类器官, 人类
- 核心想法: 在要求类器官学习之前，先确认它们具备学习所需的细胞“零件”。
- 内容: 人 iPSC 来源的神经类器官表现出突触形成、谷氨酸能与 GABA 能受体、基础及诱发的即刻早期基因表达、功能连接与临界性，并在输入特异的 θ 爆发刺激后出现短时与长时程增强和抑制。
- 方法: 基因表达、多电极阵列电生理、药理学与 θ 爆发可塑性实验。
- 论文: https://doi.org/10.1038/s42003-025-08632-5 (Communications Biology 8:1237) doi:10.1038/s42003-025-08632-5
- 页面: https://doi.org/10.1038/s42003-025-08632-5

#### Organoid intelligence (OI): the new frontier in biocomputing and intelligence-in-a-dish — Lena Smirnova, Brian S. Caffo, David H. Gracias, Qi Huang … Thomas Hartung (2023)
- 类型: 综述与观点 · 状态: 同行评审 · 方式: 离体 · 系统: 类器官, 人类
- 核心想法: 把脑类器官当作可以训练的计算机，并从第一天起把伦理嵌进去。
- 内容: 提出“类器官智能”（OI）一词，并为把人脑类器官用作真正的生物计算机勾画了跨学科研究纲领：标准化、髓鞘化的三维类器官，微流控灌注，三维微电极阵列，再加上刺激—反应训练；设想类器官与传感器、输出设备、视网膜类器官以及彼此相连，同时并行开展“嵌入式伦理”研究。
- 方法: 由约翰斯·霍普金斯大学牵头的联盟撰写的观点与路线图。
- 注: 这是一份纲领性文章：其中关于更快决策和更高能效的设想是目标，而非已实现的结果。
- 论文: https://doi.org/10.3389/fsci.2023.1017235 (Frontiers in Science 1:1017235) doi:10.3389/fsci.2023.1017235
- 视频: https://www.youtube.com/watch?v=Dgihhl2SR20
- 页面: https://www.frontiersin.org/journals/science/articles/10.3389/fsci.2023.1017235/full

#### The Baltimore declaration toward the exploration of organoid intelligence — Thomas Hartung, Lena Smirnova, Itzy E. Morales Pantoja, Akwasi Akwaboah … et al. (43 authors) (2023)
- 类型: 法律与政策 · 状态: 同行评审 · 方式: 离体 · 系统: 类器官, 人类
- 核心想法: 这个领域在宣告诞生的同时，也写下了自己的伦理议程。
- 内容: 首届类器官智能研讨会（2022 年 2 月 22–24 日）与会者发表的宣言，呼吁国际科学界探索以人脑类器官培养物用于生物计算、脑机接口和痴呆研究，并从一开始就正视其伦理问题。
- 方法: 43 位研讨会参与者联合发表的共识声明（社论）。
- 注: 与同刊 Smirnova 等人 2023 年的文章配套。视频为 Hartung 等人参加的 Frontiers Forum 深度讨论。
- 论文: https://doi.org/10.3389/fsci.2023.1068159 (Frontiers in Science 1:1068159) doi:10.3389/fsci.2023.1068159
- 视频: https://www.youtube.com/watch?v=3dIjWDCchtc
- 页面: https://www.frontiersin.org/journals/science/articles/10.3389/fsci.2023.1068159/full

#### Complex Oscillatory Waves Emerging from Cortical Organoids Model Early Human Brain Network Development — Cleber A. Trujillo, Richard Gao, Priscilla D. Negraes, Jing Gu … Alysson R. Muotri (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 类器官, 人类
- 核心想法: 培养皿里的皮层会按近似早产儿的时间表长出“脑电波”。
- 内容: 培养数月的人皮层类器官电活动持续增强，出现依赖谷氨酸能与 GABA 能信号的周期性振荡网络事件；之后活动变得更不规则，其同步网络事件与早产儿脑电的某些特征相似。
- 方法: 用多电极阵列对皮层类器官进行数月记录，并与早产新生儿脑电特征比较。
- 注: 比较的是跨模态的发育统计特征，而不是对同一刺激的编码。视频为 UCTV 关于该研究的讲座。
- 论文: https://doi.org/10.1016/j.stem.2019.08.002 (Cell Stem Cell 25:558–569) doi:10.1016/j.stem.2019.08.002
- 视频: https://www.youtube.com/watch?v=rkpo7R8UOlc
- 页面: https://today.ucsd.edu/story/machine-learning-algorithm-cant-distinguish-these-lab-mini-brains-from-preemie-babies

#### Cerebral organoids model human brain development and microcephaly — Madeline A. Lancaster, Magdalena Renner, Carol-Anne Martin, Daniel Wenzel … Jürgen A. Knoblich (2013)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 类器官, 人类
- 核心想法: 干细胞能自组织成一粒豌豆大小的“发育中的人脑”模型。
- 内容: 提出“脑类器官”：由人多能干细胞长成的三维培养物，会自发形成多个彼此依存的脑区，包括带有分层祖细胞区和大量外放射状胶质细胞的大脑皮层。借助患者来源的 iPSC 和 RNA 干扰，类器官重现了小头畸形中神经元过早分化的现象，而小鼠模型很难模拟这一疾病。
- 方法: 将人多能干细胞包埋在 Matrigel 液滴中，于旋转生物反应器中三维培养；结合组织学、RNA 干扰与患者 iPSC。
- 注: 这一领域一切工作的起点；论文关注的是发育与疾病，而非计算。视频为 Lancaster 本人参与的 TED-Ed 课程。
- 论文: https://doi.org/10.1038/nature12517 (Nature 501:373–379) doi:10.1038/nature12517
- 视频: https://www.youtube.com/watch?v=s_LxZx42sIk
- 页面: https://doi.org/10.1038/nature12517

### 培养皿中的学习

培养神经元与类器官学会游戏和控制任务。

#### Living Human Brain Cells Play DOOM on a CL1 — Cortical Labs (2026)
- 类型: 演示 · 方式: 离体 · 系统: 培养神经元, 人类
- 核心想法: 从 Pong 到 DOOM：让生物计算刷屏的演示。
- 内容: Cortical Labs 发布的视频：一台 CL1 通过 Cortical Cloud 运行 1993 年的第一人称射击游戏 DOOM，芯片上的人神经元以电刺激形式接收游戏画面，其活动被解码为操作。
- 方法: 基于 CL1 云 API 的公司演示。
- 注: 公司演示，并非对照实验：没有对学习效果的量化。
- 视频: https://www.youtube.com/watch?v=yRV8fSw6HaE
- 页面: https://www.youtube.com/watch?v=yRV8fSw6HaE

#### Goal-directed learning in cortical organoids — Ash Robbins, Hunter E. Schweiger, Sebastian Hernandez, Alex Spaeth … Mohammed A. Mostajo-Radji (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 类器官, 小鼠
- 核心想法: 由 AI 教练决定刺激哪些神经元，类器官就学会了平衡——但只维持一会儿。
- 内容: 通过闭环电生理，把小鼠皮层类器官接入倒立摆（cartpole）任务。对多数类器官而言，由强化学习挑选的训练信号比随机或不给训练信号效果更好；所在机构报道成功率从随机训练的 4.5% 升至 46%。休息 45 分钟后提升消失，阻断 AMPA 和 NMDA 受体后提升也不再出现。
- 方法: 高密度多电极阵列闭环；比较强化学习挑选的高频训练刺激、随机刺激与无刺激；药理阻断。
- 注: 4.5% → 46% 来自加州大学圣克鲁兹分校的新闻稿，而非摘要。休息后没有保留。
- 论文: https://doi.org/10.1016/j.celrep.2026.116984 (Cell Reports 45:116984) doi:10.1016/j.celrep.2026.116984
- 页面: https://www.eurekalert.org/news-releases/1116917

#### Online supervised learning of temporal patterns in biological neural networks under feedback control — Yuki Sono, Hideaki Yamamoto, Yusei Nishi, Takuma Sumi … et al. (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 培养神经元
- 核心想法: 活体网络能被教会产生节律，像一台会把输出反馈给自己的储备池计算机。
- 内容: 把置于微流控装置中的培养皮层神经元接到高密度多电极阵列上，用线性解码器加固定反馈权重进行实时闭环训练，使其生成周期与混沌信号。反馈把不规则活动转化为低维、结构化的动力学；网络能维持 4 到 30 秒不同目标周期的振荡，而微流控带来的模块化是抑制过度同步的关键。
- 方法: 类 FORCE 的在线训练线性读出并反馈刺激；微流控模块化培养。
- 论文: https://doi.org/10.1073/pnas.2521560123 (PNAS) doi:10.1073/pnas.2521560123
- 页面: https://doi.org/10.1073/pnas.2521560123

#### Embodied Neurocomputation: A Framework for Interfacing Biological Neural Cultures with Scaled Task-Driven Validation — Johnson Zhou, Daniel Tanneberg, Forough Habibollahi, Alon Loeffler … et al. (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 培养神经元, 人类
- 核心想法: 生物计算的大部分功夫在于找到对的接口：约 1300 种编码中只有 12 种学得会。
- 内容: 在 Cortical Labs CL1 设备上的人神经培养物控制一个在网格世界中沿“气味”梯度导航的智能体。研究在 4000 多小时的实时交互中评估了约 1300 种编码配置，找到 12 种稳定表现出学习的配置，它们在相同交互预算下胜过优化后的 DQN 智能体。
- 方法: 在 26 台 CL1 上进行大规模闭环参数搜索；与交互预算匹配的 DQN 基线及回放对照比较。
- 注: 已被 NeurIPS 2026 接收（据 arXiv 注释与 Cortical Labs 新闻稿）；由 Cortical Labs 与本田欧洲研究院合作。前期筛选的成本不计入匹配预算。
- 论文: https://arxiv.org/abs/2605.13315 (NeurIPS 2026 (arXiv:2605.13315))
- 页面: https://corticallabs.com/press/living-neurons-learn-to-navigate/

#### Closed-loop control of in vitro neuronal activity using reinforcement learning after in silico pre-training — Eduardo Carvalho, José Mateus, Ricardo Pinto, Miguel Aroso, Paulo Aguiar (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 离体 · 系统: 培养神经元, 脑模型
- 核心想法: 先在数字孪生上训练控制器，再用它驱动真实神经元。
- 内容: 在经过生物物理校准的数字孪生中训练控制网络爆发的强化学习策略，再直接迁移到活体培养神经元上，在限制刺激用量的情况下优于启发式控制。钙成像显示智能体利用了局部网络拓扑与内在时间动力学。
- 方法: 从仿真到组织的强化学习迁移；脑芯片培养并同步钙成像。
- 论文: https://doi.org/10.64898/2026.07.13.738298 (bioRxiv) doi:10.64898/2026.07.13.738298
- 页面: https://www.biorxiv.org/content/10.64898/2026.07.13.738298v1

#### A reinforcement learning framework for goal-directed stimulation of engineered neuronal networks — Benedikt Maurer, Vaiva Vasiliauskaitė, Julian Hengsteler, Gino Cathomen … et al. (2026)
- 类型: 工具与方法 · 状态: 预印本 · 方式: 离体 · 系统: 培养神经元
- 核心想法: 让强化学习智能体去寻找能让活体回路按你所想运作的刺激。
- 内容: 在低成本开源电生理系统 inkube 上加入闭环控制，使多个独立的强化学习智能体可以为微流控图案化的神经网络挑选刺激模式。与随机刺激相比，智能体学会找到能延长顺时针环形放电序列的刺激，并收敛到覆盖整个动作空间的非平凡模式。
- 方法: 开源软硬件；毫秒级往返闭环；在工程化循环网络上比较多种强化学习智能体。
- 注: eLife 评审后预印本；全部软硬件开源。
- 论文: https://doi.org/10.7554/eLife.112316.1 (eLife reviewed preprint 112316) doi:10.7554/eLife.112316.1
- 页面: https://elifesciences.org/reviewed-preprints/112316

#### Stimulus-Evoked Network Dynamics in Human Cortical Organoids: An Invariant Synchronous Response, Frequency-Dependent Bidirectional Plasticity, and the Reproducibility of Organoid Intelligence — Esmaeil S. Nadimi, Anne W. Mikkelsen, Vinay C. Gogineni, Jan-Matthias Braun, … Helle Bogetofte (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 离体 · 系统: 类器官
- 核心想法: 类器官会不会从刺激中“学习”，取决于刺激方案，不能把可塑性当作稳定不变的属性。
- 内容: 类器官智能有一个默认前提：刺激诱发的可塑性是组织稳定可靠的属性。作者在高密度微电极阵列上的人类皮层类器官中直接检验这一点。无论哪种刺激方案，诱发反应都是一次快速、近乎同步的全网络爆发，测不到向外传播。可塑性的方向则取决于刺激方案：高频串（10 个脉冲，1 kHz）反复刺激会让反应逐渐减弱并在空间上收缩，低频串（10 个脉冲，20 Hz）则让反应逐步增强。
- 方法: 把人类皮层类器官放在高密度微电极阵列上，施加串内频率不同的两种刺激方案，并用图计算框架量化诱发信号的传播。
- 注: 预印本（CC0 1.0），2026 年 12 月 15 日发布。对类器官学习类条目是一个提醒：同一块组织在不同刺激方案下会表现为抑制或易化。
- 论文: https://arxiv.org/abs/2612.24080 (arXiv preprint)

#### DishBrain outperformed by a Stationary Paddle: How Experimental Errors Explain Apparent Learning in Biological Neural Cultures — Johannes Tang Reuss, Anton Wøldike Friis (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 离体 · 系统: 培养神经元
- 核心想法: 在问神经元有没有学会之前，先看看游戏是不是变简单了。
- 内容: 这是对 2022 年 DishBrain 实验的重新分析，原实验报告培养神经元学会了玩 Pong。作者发现发球角度遵循固定序列，而且受刺激的培养物与静息对照得到的序列不同：前者在头五分钟之后恰好遇到特别容易接的球。在重建的游戏里用同样的发球，一块完全不动的球拍，成绩提升也超过了人类和小鼠培养物。
- 方法: 按发球序号重新分析连击长度，从录像中提取发球角度，并在重建的原版游戏中运行不会学习的球拍。
- 注: 预印本，尚未经同行评议。它质疑的是这一项实验的学习结论，并非此后所有培养神经元研究。建议与 Kagan 等 2022 对照阅读。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.18.775378v1 (bioRxiv preprint) doi:10.64898/2026.12.18.775378
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.18.775378v1

#### Drug treatment alters performance in a neural microphysiological system of information processing — Bradley Watmuff, Forough Habibollahi, Candice Desouza, Moein Khajehnejad … Brett J. Kagan (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 培养神经元, 人类
- 核心想法: 游戏得分可以成为活体神经网络的药物检测指标。
- 内容: 研究在 DishBrain 中用三种抗癫痫药处理过度兴奋的 NGN2 谷氨酸能人神经元。三种药都改变了自发放电，但只有 200 µM 卡马西平显著改善了游戏表现，这是首次报告药物处理改变“合成生物智能”；并且只有抑制性药物增强了目标导向活动。
- 方法: 在 DishBrain 闭环 Pong 中测试苯妥英、吡仑帕奈和卡马西平的剂量反应。
- 论文: https://doi.org/10.1038/s42003-025-08194-6 (Communications Biology 8) doi:10.1038/s42003-025-08194-6
- 页面: https://doi.org/10.1038/s42003-025-08194-6

#### Dynamic Network Plasticity and Sample Efficiency in Biological Neural Cultures: A Comparative Study with Deep Reinforcement Learning — Moein Khajehnejad, Forough Habibollahi, Alon Loeffler, Aswin Paul, Adeel Razi, Brett J. Kagan (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 培养神经元
- 核心想法: 只给几分钟经验时，培养皿里的神经元打 Pong 胜过深度强化学习。
- 内容: 在低维嵌入空间中分析 DishBrain 培养物，可以区分静息与游戏状态，并看到游戏中连接结构在变化。在样本量被限制在真实时间尺度的简化 Pong 中，这些培养物在多项游戏指标上胜过 DQN、A2C 和 PPO 深度强化学习智能体，作者据此认为其样本效率更高。
- 方法: 对高密度多电极阵列放电做降维与连接分析；在样本量匹配下与 DQN、A2C、PPO 比较。
- 注: 优势只在实时、小样本预算下成立。
- 论文: https://doi.org/10.34133/cbsystems.0336 (Cyborg and Bionic Systems 6:0336) doi:10.34133/cbsystems.0336
- 页面: https://doi.org/10.34133/cbsystems.0336

#### Critical dynamics arise during structured information presentation within embodied in vitro neuronal networks — Forough Habibollahi, Brett J. Kagan, Anthony N. Burkitt, Chris French (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 培养神经元
- 核心想法: 接近临界的动力学来自结构化输入，但学习还需要反馈。
- 内容: 利用被训练玩简化版 Pong 的皮层培养物，研究发现与任务相关的结构化输入会把网络重组到接近临界的状态，且离临界越近、游戏表现越好；但如果缺少关于此前行动后果的信息，仅有临界性并不足以产生学习。
- 方法: 用神经雪崩与临界性指标分析 DishBrain 记录。
- 注: 作者为 Cortical Labs 员工。
- 论文: https://doi.org/10.1038/s41467-023-41020-3 (Nature Communications 14:5287) doi:10.1038/s41467-023-41020-3
- 页面: https://doi.org/10.1038/s41467-023-41020-3

#### In vitro neurons learn and exhibit sentience when embodied in a simulated game-world — Brett J. Kagan, Andy C. Kitchen, Nhi T. Tran, Forough Habibollahi … et al. (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 培养神经元, 人类, 小鼠
- 核心想法: 给神经元一个世界，并告诉它们行动的后果，它们就开始“玩”起来。
- 内容: DishBrain 把培养在高密度多电极阵列上的人或啮齿类神经元接入模拟的 Pong 游戏：球的位置编码为电刺激，球拍动作从神经活动中读出。在主动推理理论指导下，培养物在实时游戏五分钟内就出现了对照条件中没有的“表观学习”，而且这种学习依赖闭环、结构化的反馈。
- 方法: 闭环高密度多电极阵列刺激与记录；设有静息、仅培养液和计算机内对照。
- 注: 标题中的“sentience（感知/意识）”一词招致强烈批评（见 Balci 等 2023）。视频为 IEEE Spectrum 的解读。
- 论文: https://doi.org/10.1016/j.neuron.2022.09.001 (Neuron 110:3952–3969) doi:10.1016/j.neuron.2022.09.001
- 视频: https://www.youtube.com/watch?v=GJaXiR_uvVI
- 页面: https://doi.org/10.1016/j.neuron.2022.09.001

### 组织储备池计算

把类器官的动力学当作储备池，用于识别与预测。

#### Computing with Living Neurons: Chaos-Controlled Reservoir Computing with Knowledge Transplant — Seung Hyun Kim, Zhi Dou, Gaurav Upadhyay, Anay Pattanaik … Mattia Gazzola (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 离体 · 系统: 培养神经元
- 核心想法: 先驯服每个培养物的混沌，再把一个培养物学到的东西移植给另一个。
- 内容: “混沌控制储备池计算”先识别每个培养物的动力学特征，再用低功率光学混沌控制稳定其活动，最后训练读出层。在数百个样本上，准确率与模型寿命比标准储备池计算提高约 300%。“知识移植”把在“专家”培养物上学到的储备池映射迁移到吸引子等价的“学生”培养物，把训练时间缩短到几分钟。
- 方法: 相图吸引子识别、光学混沌控制、读出训练与吸引子匹配迁移。
- 注: 迁移的是培养物之间的读出映射，而不是写入组织的权重。
- 论文: https://arxiv.org/abs/2604.02552 (arXiv preprint)
- 页面: https://arxiv.org/abs/2604.02552

#### Brain organoid computing for robotic decision-making — Hongwei Cai, Chunhui Tian, Yang Yang, Yantao Xing … Feng Guo (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 离体 · 系统: 类器官, 人类, 机器人与身体
- 核心想法: 类器官成了人形机器人的决策层。
- 内容: Brainobot 把脑类器官储备池计算作为人形机器人的高层决策层并形成闭环：传感器数据输入类器官，解码后的活动转化为动作。作为概念验证，机器人完成了抓取物体和追逐激光点，作者报告其具有跨任务适应性且能耗低。
- 方法: 多电极阵列上的类器官储备池与人形机器人的传感器和执行器相耦合。
- 注: 对应 Amber 清单中的“生物混合智能”。来自 Brainoware 团队的预印本；结果为代表性演示，并未证明机器人策略存在于组织之中。bioRxiv 许可不允许复用图，未找到其他图片。
- 论文: https://doi.org/10.64898/2026.09.09.750426 (bioRxiv) doi:10.64898/2026.09.09.750426
- 页面: https://www.biorxiv.org/content/10.64898/2026.09.09.750426v1

#### Encoding tactile stimuli for Braille recognition with organoids — Tianyi Liu, Hemma Philamore, Benjamin Ward-Cherrier (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 类器官, 人类, 机器人与身体
- 核心想法: 三个类器官读盲文，比一个更准，也更抗噪。
- 内容: 把 Evetac 事件式触觉传感器记录的数据编码为电刺激，送入 FinalSpark Neuroplatform 上的人前脑类器官，再由外部分类器从其反应中识别 26 个盲文字母。单个类器官准确率为 61%，三个类器官组合达到 83%，并且对人为加入的噪声更稳健。
- 方法: 系统标定刺激参数；把触觉事件开环编码为刺激；SVM 读出；与直接解码刺激模式的基线比较。
- 注: 包含不经过组织的直接基线：在无噪声时，组合准确率与直接解码刺激相当，因此类器官带来的是稳健性，而非更高的原始准确率。
- 论文: https://doi.org/10.3389/frai.2026.1800219 (Frontiers in Artificial Intelligence 9:1800219) doi:10.3389/frai.2026.1800219
- 页面: https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2026.1800219/full
- 数据: https://doi.org/10.5523/bris.19qmlywobvl3u22pzo67z3bc6l

#### Brain organoid reservoir computing for artificial intelligence — Hongwei Cai, Zheng Ao, Chunhui Tian, Zhuhao Wu … Feng Guo (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 类器官, 人类
- 核心想法: 让活的类器官充当储备池，只训练读出层。
- 内容: Brainoware 把多电极阵列上的人脑类器官当作储备池计算中的“储备池”：输入以时空电刺激的形式送入，再由软件读出层解码类器官的反应。类器官表现出非线性动力学和渐隐记忆，这一混合系统被用于语音识别（从元音录音中辨认说话人）和非线性方程预测。
- 方法: 把音频和时间序列编码为电刺激送入多电极阵列上的类器官；用诱发反应训练数字读出层。
- 注: 由印第安纳大学与辛辛那提儿童医院（提供类器官）合作完成。识别的是说话人身份而非元音含义；软件读出层本身是分类器的一部分。图片为合作机构辛辛那提儿童医院新闻稿中的类器官切片，而非期刊图。
- 论文: https://www.nature.com/articles/s41928-023-01069-w (Nature Electronics 6:1032–1039) doi:10.1038/s41928-023-01069-w
- 页面: https://scienceblog.cincinnatichildrens.org/brain-organoids-power-new-wave-of-computer-science-innovation/

### 活体网络的模型

面向类器官与培养网络活动的基础模型与基准。

#### Multi-organoid loop cerebral connectoids exhibit enhanced neuronal network dynamics and sequence-specific entrainment — Tomoya Duenki, Yoshiho Ikeuchi (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 类器官
- 核心想法: 把类器官连成一个环，就能让这个环学会先后顺序。
- 内容: 研究者在微流控装置中用轴突束把多个人类大脑类器官连成三元或四元环路。与单个类器官和成对连接的类器官相比，更大的环路往往活动更复杂，活跃期更长、爆发更多，并更接近临界状态。按固定顺序用光刺激各个类器官，可以改变自发活动随后在环路中的传播路径。
- 方法: 用微流控腔室引导类器官之间的轴突生长，比较不同环路规模的网络活动，并施加药物和按序光遗传刺激。
- 注: 论文发表于 2026 年 1 月，本次经由 12 月的一篇研究亮点文章发现；是同一团队 2024 年双类器官连接研究的后续。论文许可（CC BY-NC-ND）不在本站图片许可范围内，故不展示图片。
- 论文: https://doi.org/10.1038/s42003-026-09589-9 (Communications Biology) doi:10.1038/s42003-026-09589-9
- 页面: https://communities.springernature.com/posts/connecting-brain-organoids-to-build-dynamic-neural-networks

#### Handwritten Digit classification with neural cultures is influenced by neural architecture, network dynamics, and decoding methods — Alon Loeffler, Forough Habibollahi, Kwaku Dad Abu-Bonsrah, Azin Azadi … Brett J. Kagan (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 离体 · 系统: 培养神经元, 类器官, 人类
- 核心想法: 没有伪迹对照，一皿细胞可能看起来在计算，其实并没有。
- 内容: 在 CL1 平台上，用不同谱系和结构（单层、三维类器官、微流控模块化网络）的人 iPSC 神经网络做时空版 MNIST 储备池计算。作者先证明解码必须严格控制伪迹并按试次交叉验证，否则会出现假阳性；在此流程下，模块化皮层培养显著优于单层与类器官，频域解码也优于时间分箱解码。
- 方法: 在伪迹与数据泄漏对照下，比较细胞谱系、网络结构与解码流程。
- 注: 来自 Cortical Labs 内部的方法学自查：可以用来检验本领域所有储备池计算的结论。
- 论文: https://doi.org/10.64898/2026.08.10.743829 (bioRxiv) doi:10.64898/2026.08.10.743829
- 页面: https://www.biorxiv.org/content/10.64898/2026.08.10.743829v1

#### A foundation model for brain organoid network dynamics uncovers intrinsic computation and convergent disease phenotypes — Hunter E. Schweiger, Ash Robbins, Sebastian Hernandez, Avelina Moreno-Ochando … Mohammed A. Mostajo-Radji (2026)
- 类型: 模型 · 状态: 预印本 · 方式: 离体 · 系统: 类器官, 培养神经元, 小鼠, 人类
- 核心想法: AI 学会为活体神经组织建模，并发现任务调用的是组织自身的自发模式。
- 内容: PULSE 是一个基础模型，训练数据为 900 多小时的离体与体外神经组织高密度多电极阵列记录（小鼠类器官、解离培养物与脑片），人类类器官全部留作测试。它揭示了留出的人 16p11.2 缺失类器官网络成熟加速，以及与 SHANK3 缺陷共有的网络协调性变化；并发现虚拟倒立摆的闭环控制调用的是已有的自发活动模式，而不是创造新的模式。
- 方法: 自监督 Mamba-2 模型预测多通道放电；用冻结的潜在表示分析发育、疾病与任务。
- 注: bioRxiv 预印本（CC BY-NC-ND 4.0），尚未经同行评审。DNT 记录：对未见过的培养物需每个约 2 分钟的校准，且没有独立实验室或在体数据的测试。
- 论文: https://pmc.ncbi.nlm.nih.gov/articles/PMC13742634/ (bioRxiv) doi:10.64898/2026.10.11.758231
- 页面: https://pmc.ncbi.nlm.nih.gov/articles/PMC13742634/

#### Language Model Exploration and Survival Behavior Under Offline Replay of Organoid Neural Signals — Haoman Chen, Qingzu He, Fanxuan Chen, Xinyu Chen … Jianwei Shuai (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 离体 · 系统: 类器官, 语言模型
- 核心想法: 我们找到的唯一一项“语言模型—类器官”耦合研究，而它坦率的结论是：基本无定论。
- 内容: 把类器官的多电极阵列记录回放给一个玩生存游戏的语言模型智能体。第一次试验中，接收自发或未刺激记录的组在六步决策后每局比全零输入多揭开约 2 个格子，但配对差的中位数为零；第二次试验中六个校正区间全部跨过零，另一块芯片上也没有明确效应。
- 方法: 把记录下的类器官信号离线回放为语言模型智能体的额外输入；按种子与地图重采样做统计。
- 注: 是离线回放而非实时闭环；效应微弱且不稳。
- 论文: https://doi.org/10.64898/2026.11.26.769443 (bioRxiv) doi:10.64898/2026.11.26.769443
- 页面: https://www.biorxiv.org/content/10.64898/2026.11.26.769443v1

#### A benchmarking framework for organoid computing — Yantao Xing, Yi Gao, Zichen Hong, Chunhui Tian … Feng Guo (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 类器官
- 核心想法: 先给组织和接口“验货”，再给任务打分。
- 内容: 为类器官计算提出一套基准框架：先界定“可用于基准测试”的类器官底物（活性、身份、结构、成熟度、基线网络），再为类器官—机器接口和内在网络功能设定资格指标，最后对刺激诱发的计算建立分层评估方案，并规定标准化评分与统计报告。
- 方法: 框架性论文，提出多模态表型标准与评分规则。
- 注: 期刊卷期标为 2027 年；2026 年 11 月 6 日在线发表。
- 论文: https://doi.org/10.1016/j.bioactmat.2026.10.027 (Bioactive Materials 70:121–133) doi:10.1016/j.bioactmat.2026.10.027
- 页面: https://doi.org/10.1016/j.bioactmat.2026.10.027

### 移植与组装体

接入动物大脑的类器官，以及相互连接的类器官。

#### Developmental xenocortication using human-derived organoids in mice — Konstantin Kaganovsky, Kevin W. Kelley, Tilo Gschwind, Paul M. Harary … et al. (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 类器官, 人类, 小鼠
- 核心想法: 一只皮层大部分由人类类器官组织构成的小鼠。
- 内容: 先用遗传手段清除小鼠新皮层和海马中的谷氨酸能神经元，再在新生期向空出的皮层腔中移植人皮层类器官，得到“异种皮层”小鼠，人类移植物占据了大部分皮层体积。包括第 5 层投射神经元在内的人类神经元与小鼠神经系统整合，表现出类似发育中回路的有组织活动；小鼠运动能力大体保留，但肢体协调和自发行为组织有选择性差异。
- 方法: 遗传性去除宿主皮层、新生期类器官移植、全移植物钙成像、电生理与行为分析。
- 论文: https://doi.org/10.1038/s41586-026-11032-2 (Nature 658:430–441) doi:10.1038/s41586-026-11032-2
- 页面: https://doi.org/10.1038/s41586-026-11032-2

#### Neural interface instructs layer 4-appropriate circuit reconstruction with engrafted human brain organoids and improves visually guided behavior — Zhe-Han Chang, Jian-Xin Shi, Chong Chen, Xiong-Gang Yang … Xiao-Hong Li (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 类器官, 人类, 小鼠
- 核心想法: 按大脑自身的节律刺激移植物，它就能以正确的方式接入回路。
- 内容: 研究用神经接口向成年小鼠受损视觉皮层中的人脑类器官移植物施加以宿主自身窄带 γ 节律为节拍的刺激。这引导移植物形成类似第 4 层的特性、与宿主视觉回路的双向连接以及神经元的方向选择性；移植物放电与宿主 γ 振荡锁相，小鼠的视敏度和对比敏感度显著恢复。
- 方法: 植入式神经接口；对移植物功能簇施加 γ 节律刺激；电生理与视觉行为测试。
- 注: 少见的通过接口“写入”移植物以塑造其整合方式的研究。未能提取图片。
- 论文: https://doi.org/10.1016/j.stem.2026.10.011 (Cell Stem Cell) doi:10.1016/j.stem.2026.10.011
- 页面: https://doi.org/10.1016/j.stem.2026.10.011

#### Human assembloid model of the ascending neural sensory pathway — Ji-il Kim, Kent Imaizumi, Ovidiu Jurjuț, Kevin W. Kelley … Sergiu P. Pașca (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 类器官, 人类
- 核心想法: 用四个类器官拼出一条从感受器到皮层的疼痛通路。
- 内容: 一个由体感、脊髓、丘脑和皮层四种类器官组成的人类上行体感“组装体”，用来模拟脊髓丘脑通路。感觉神经元与脊髓神经元相连并进一步连到丘脑神经元；伤害性化学刺激引发协调反应，整个组装体的活动同步；缺失 NaV1.7 会破坏同步，而与极端疼痛相关的变异则造成过度同步。
- 方法: 组装体融合、狂犬病毒示踪、钙成像与细胞外记录。
- 论文: https://doi.org/10.1038/s41586-025-08808-3 (Nature 642:143–153) doi:10.1038/s41586-025-08808-3
- 页面: https://doi.org/10.1038/s41586-025-08808-3

#### Complex activity and short-term plasticity of human cerebral organoids reciprocally connected with axons — Tatsuya Osaki, Tomoya Duenki, Siu Yu A. Chow, Yasuhiro Ikegami … Yoshiho Ikeuchi (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 类器官, 人类
- 核心想法: 用一束轴突把两个类器官连起来，它们的活动就变得更丰富。
- 内容: 两个由相互延伸的轴突束连接的大脑类器官（“connectoids”）比单个或直接融合的类器官产生更复杂、更强的振荡活动。光遗传刺激轴突束可以带动两侧类器官同步，并诱导整个回路出现明显的短时程可塑性。
- 方法: 用微流控装置让类器官之间形成轴突束连接；多电极阵列记录；光遗传刺激。
- 注: 视频为 Ikeuchi 实验室自己制作的类器官连接方法演示。
- 论文: https://doi.org/10.1038/s41467-024-46787-7 (Nature Communications 15:2945) doi:10.1038/s41467-024-46787-7
- 视频: https://www.youtube.com/watch?v=x3oUKTOQQxA
- 页面: https://doi.org/10.1038/s41467-024-46787-7

#### Optogenetic stimulation of a cortical biohybrid implant guides goal directed behavior — Jennifer Brown, Kara M. Zappitelli, Paul M. Dawson, Eugene Yoon … et al. (Science Corporation) (2024)
- 类型: 论文 · 状态: 预印本 · 方式: 侵入式 · 系统: 培养神经元, 小鼠
- 核心想法: 不把电极插进大脑，而是让实验室培养的神经元去长出连接。
- 内容: Science Corporation 把装在二维微孔支架中的光遗传神经元移植到小鼠皮层表面。这些神经元存活、出现自发活动，并在数周内与宿主大脑整合；植入的小鼠学会报告移植物受到的光遗传刺激，说明生物混合植入物能够向大脑传递信息。
- 方法: 带有移植光遗传神经元的生物混合微孔支架；小鼠刺激检测行为任务。
- 注: 对应 Amber 清单中的“活体神经接口”。公司预印本；仅实现单向（向脑内刺激）。视频为 Science 首席科学官 Alan Mardinly 的讲座。
- 论文: https://doi.org/10.1101/2024.11.22.624907 (bioRxiv) doi:10.1101/2024.11.22.624907
- 视频: https://www.youtube.com/watch?v=ko4kJT3TLN8
- 页面: https://science.xyz/news/biohybrid-neural-interfaces/

#### Structural and functional integration of human forebrain organoids with the injured adult rat visual system — Dennis Jgamadze, James T. Lim, Zhijian Zhang, Paul M. Harary … H. Isaac Chen (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 类器官, 人类, 大鼠
- 核心想法: 移植进大鼠视觉皮层的人类类器官神经元，长出了方向选择性。
- 内容: 把人脑类器官移植到成年大鼠视觉皮层的大面积损伤腔中，它们与宿主视觉系统整合：跨突触示踪显示从宿主视网膜到类器官神经元存在多突触通路，并与其他视觉区相互连接；对大鼠进行视觉刺激时，类器官神经元出现反应，包括方向选择性。
- 方法: 移植到受损的初级视觉皮层；病毒跨突触示踪；视觉刺激下的在体记录。
- 注: 视频为对通讯作者 H. Isaac Chen 的访谈。无开放许可图片（Elsevier）。
- 论文: https://doi.org/10.1016/j.stem.2023.01.004 (Cell Stem Cell 30:137–152) doi:10.1016/j.stem.2023.01.004
- 视频: https://www.youtube.com/watch?v=G58yYpaku1k
- 页面: https://doi.org/10.1016/j.stem.2023.01.004

#### Maturation and circuit integration of transplanted human cortical organoids — Omer Revah, Felicity Gore, Kevin W. Kelley, Jimena Andersen … Sergiu P. Pașca (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 类器官, 人类, 大鼠
- 核心想法: 大鼠脑中的人类神经元能“感知”触须，也能左右行为。
- 内容: 把人皮层类器官移植到新生大鼠的体感皮层后，它们比体外培养时更成熟，并接入感觉和动机相关回路：接收丘脑皮层与皮层间输入，触须刺激能在人类细胞中诱发反应，光遗传激活移植物还能驱动大鼠的觅奖行为；该模型也揭示了 Timothy 综合征神经元的缺陷。
- 方法: 新生期移植、磁共振成像、单核转录组、示踪、在体记录与光遗传奖励条件化。
- 注: 展示了移植物与宿主之间的双向信号；但并未检验习得表征的迁移。视频为斯坦福医学院 90 秒解读。
- 论文: https://doi.org/10.1038/s41586-022-05277-w (Nature 610:319–326) doi:10.1038/s41586-022-05277-w
- 视频: https://www.youtube.com/watch?v=UjT7etEe3As
- 页面: https://doi.org/10.1038/s41586-022-05277-w

#### Human brain organoids assemble functionally integrated bilateral optic vesicles — Elke Gabriel, Walid Albanna, Giovanni Pasquini, Anand Ramani … Jay Gopalakrishnan (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 类器官, 人类
- 核心想法: 脑类器官长出了会对光作出反应的原始“眼睛”。
- 内容: iPSC 来源的脑类器官在第 30 天左右开始组装视泡，60 天内形成肉眼可见的结构，含原始角膜上皮、类晶状体细胞、视网膜色素上皮和视网膜祖细胞、类轴突投射以及有电活动的网络。不同强度的光能触发其光敏活动，光漂白后敏感性还能重置。
- 方法: 类器官分化方案、免疫染色与光诱发电生理。
- 注: 为类器官计算提供了“内置”的感觉输入。图片来自杜塞尔多夫海因里希·海涅大学的新闻稿。
- 论文: https://doi.org/10.1016/j.stem.2021.07.010 (Cell Stem Cell 28) doi:10.1016/j.stem.2021.07.010
- 页面: https://medizin.hhu.de/en/news-detail-information/human-brain-organoids-assemble-functionally-integrated-bilateral-optic-vesicles-1

#### Encoding Temporal Regularities and Information Copying in Hippocampal Circuits — Terri P. Roberts, Felix B. Kern, Chrisantha Fernando, Eörs Szathmáry … Kevin Staras (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 培养神经元, 大鼠
- 核心想法: 把一皿神经元学到的时间模式复制到另一皿。
- 内容: 多电极阵列上的稀疏重建大鼠海马回路能学习并保存亚秒级时间间隔超过一小时，同时互信息与传递熵上升。训练过的回路中的时间关系可以作为模板，把时间间隔“复制”进未训练的网络。
- 方法: 多电极阵列间隔训练；信息论分析；用模板刺激未训练的培养物。
- 注: 活体制备之间“回路到回路”信息传递的早期证据。
- 论文: https://doi.org/10.1038/s41598-019-55395-1 (Scientific Reports 9) doi:10.1038/s41598-019-55395-1
- 页面: https://doi.org/10.1038/s41598-019-55395-1

#### An in vivo model of functional and vascularized human brain organoids — Abed AlFatah Mansour, J. Tiago Gonçalves, Cooper W. Bloyd, Hao Li … Fred H. Gage (2018)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 类器官, 人类, 小鼠
- 核心想法: 把类器官放进活体大脑，让它获得血液供应。
- 内容: 把人脑类器官移植到成年小鼠脑内后，它们继续成熟，长入小胶质细胞和血管，并向宿主多个脑区伸出轴突。双光子成像显示移植物中有功能性神经网络和血流，细胞外记录结合光遗传学提示移植物与宿主之间存在突触连接。
- 方法: 脑内移植；在体双光子成像；细胞外记录结合光遗传学。
- 论文: https://doi.org/10.1038/nbt.4127 (Nature Biotechnology 36:432–441) doi:10.1038/nbt.4127
- 视频: https://www.youtube.com/watch?v=GuhUb9-Syzo
- 页面: https://www.salk.edu/news-release/grafted-brain-organoids-provide-insight-into-neurological-disorders/

### 湿件平台

把活体神经元作为算力提供的公司和远程实验室。

#### Cortical Labs unveils HIVE — Cortical Labs (2026)
- 类型: 项目与计划 · 方式: 离体 · 系统: 培养神经元, 人类
- 核心想法: 由活体神经元计算机组成、会投票、会分工的“蜂群”。
- 内容: HIVE（Highly Integrated Virtual Ensembles）把多台 CL1（每台约 20 万个活体人类神经元）连接起来，让它们投票、分工或组成虚拟层。公司报告：用七台设备时符号分类准确率从 79.8%（±4）升到 99.1%（±1）；在网格导航中，投票式与专家混合式分别达到最高分的约 70% 和 80%，而最佳单台 CL1 约 40%，DQN 约 32%；演示共连接了 15 台 CL1。
- 方法: 公司新闻稿；在多台 CL1 之间做软件聚合。
- 注: 厂商自报，无独立基准；新闻稿对基线一时称 DQN、一时称 LLM。在国际类器官智能会议上发布。
- 页面: https://www.corticallabs.com/press/cortical-labs-unveils-hive/

#### CL1 — Cortical Labs (2025)
- 类型: 设备与产品 · 方式: 离体 · 系统: 培养神经元, 人类
- 核心想法: 第一台可以买到、也可以在云端按时租用的生物计算机。
- 内容: Cortical Labs 的 CL1 在硅芯片上培养由诱导干细胞分化而来的活体人类神经元，配有双向刺激与记录接口，神经元最长可存活 6 个月，用户可通过其 biOS 软件和 Cortical Cloud 直接向神经元部署代码。CL1 于 2025 年 3 月在世界移动通信大会上商业发布；公司称其墨尔本生物数据中心有 120 台设备，一架 20 台的机柜功耗约 0.6 千瓦。
- 方法: 商用“硅上神经元”设备，提供云 API。
- 注: 数据均为公司自报，未经同行评审。视频为 CEO Hon Weng Chong 在达索系统的演讲。
- 视频: https://www.youtube.com/watch?v=69byI7_zTC0
- 页面: https://corticallabs.com/cl1.html

#### Intel Builds World's Largest Neuromorphic System to Enable More Sustainable AI — Intel Labs; Sandia National Laboratories (2024)
- 类型: 设备与产品 · 方式: 计算机内 · 系统: 脑模型
- 核心想法: 类脑计算的硅基路线：一个盒子里装下十亿个脉冲神经元。
- 内容: Hala Point 把 1152 颗 Loihi 2 神经形态研究处理器装进约一台微波炉大小的系统，共 11.5 亿个人工神经元，于 2024 年 2 月 1 日交付桑迪亚国家实验室。桑迪亚称其速度是此前 5000 万神经元的 Pohoiki Springs 系统的 10 倍，密度是其 15 倍。
- 方法: 由 Loihi 2 芯片组成的研究原型系统。
- 注: 对应 Amber 清单中的“神经形态计算”：这是硅基而非活组织，作为对照收录。视频来自 Intel Newsroom。
- 视频: https://www.youtube.com/watch?v=CPuaud9xi3U
- 页面: https://www.sandia.gov/labnews/2024/04/18/1-15-billion-artificial-neurons-arrive-at-sandia/

#### Open and remotely accessible Neuroplatform for research in wetware computing — Fred D. Jordan, Martin Kutter, Jean-Marc Comby, Flora Brozzi, Ewelina Kurtys (2024)
- 类型: 设备与产品 · 状态: 同行评审 · 方式: 离体 · 系统: 类器官, 人类
- 核心想法: 湿件即云服务：登录后就能在笔记本上刺激活的类器官。
- 内容: FinalSpark 的 Neuroplatform 让研究者远程对寿命超过 100 天的神经类器官做电生理实验：全天候记录、电刺激、自动微流控换液，并提供 Python API，还能控制泵、相机以及用于分子光解笼的紫外光。三年间平台共使用了 1000 多个脑类器官，采集了 18 TB 以上的数据。
- 方法: 平台论文：多电极阵列硬件、微流控、实验调度与远程 API。
- 注: 对应 Amber 清单中的“湿件计算”。公司论文；据论文所述，2024 年对科研用途免费开放。
- 论文: https://doi.org/10.3389/frai.2024.1376042 (Frontiers in Artificial Intelligence 7:1376042) doi:10.3389/frai.2024.1376042
- 视频: https://www.youtube.com/watch?v=7nRM247t4jM
- 页面: https://finalspark.com/neuroplatform/

#### Neural inference at the frontier of energy, space, and time — Dharmendra S. Modha, Filipp Akopyan, Alexander Andreopoulos, Rathinakumar Appuswamy … et al. (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 脑模型, 视觉模型
- 核心想法: 借用大脑的诀窍：让存储和计算在同一个地方。
- 内容: IBM 的 NorthPole 是一款受大脑启发的推理芯片，取消片外内存，把计算与片上存储交织在一起。在 ResNet50 上，与采用相近 12 纳米工艺的 GPU 相比，其每瓦帧率高 25 倍、每晶体管帧率高 5 倍、延迟低 22 倍；在 Yolo-v4 上结果类似。
- 方法: 芯片架构设计，并在图像分类与检测网络上做基准比较。
- 注: 神经形态硅基对照案例。图片来自 IBM Research 官方博客。
- 论文: https://doi.org/10.1126/science.adh1174 (Science 382) doi:10.1126/science.adh1174
- 页面: https://research.ibm.com/blog/northpole-ibm-ai-chip

### 伦理与批评

知情同意、道德地位与过度宣称。

#### Views on the distribution of consciousness influence ethical judgements toward brain organoids as biological computers: an exploratory study — Jonathan Lomax Boyd, Eric Allen Jensen, Aaron Michael Jensen, Nethanel Lipshitz (2026)
- 类型: 论文 · 状态: 同行评审 · 系统: 类器官, 人类
- 核心想法: 认为意识无处不在的人，对生物计算机的判断不同，有时甚至更支持。
- 内容: 一项关于类器官生物计算机的探索性公众调查发现，受访者可按其认为“意识分布有多广”分成三类，而这三类能很好地预测他们对生物计算机认知能力和道德地位的看法。受访者普遍支持相关研究，而且对一部分人来说，生物计算机看起来越有意识，支持度反而越高。
- 方法: 在线问卷与潜在聚类分析。
- 注: 反映的是公众的道德归因，而非细胞是否真有体验。
- 论文: https://doi.org/10.1093/nc/niag023 (Neuroscience of Consciousness 2026:niag023) doi:10.1093/nc/niag023
- 页面: https://doi.org/10.1093/nc/niag023

#### Future challenges for UK regulation of brain organoid research — Emily Jackson (2025)
- 类型: 论文 · 状态: 同行评审 · 系统: 类器官, 人类
- 核心想法: 今天法律保护的是捐赠者，明天可能要保护类器官本身。
- 内容: 一篇法律分析，探讨脑类器官是否给英国法律带来新问题：如果复杂的类器官具备了意识或感知，现行主要保护组织捐赠者利益的监管可能需要转而保护组织本身；而若把类器官植入动物导致其认知能力显著增强，也可能需要额外的保护措施。
- 方法: 对英国组织研究与动物研究监管的法律分析。
- 注: 文章无图；卡片仅显示标题。
- 论文: https://doi.org/10.1093/medlaw/fwae047 (Medical Law Review 33:fwae047) doi:10.1093/medlaw/fwae047
- 页面: https://doi.org/10.1093/medlaw/fwae047

#### A response to claims of emergent intelligence and sentience in a dish — Fuat Balci, Suliann Ben Hamed, Thomas Boraud, Sébastien Bouret … et al. (30 authors) (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 离体 · 系统: 培养神经元
- 核心想法: 学会一个游戏不等于有感知：在这个领域，用词很重要。
- 内容: 30 位神经科学家对 DishBrain（Kagan 等 2022）的回应信，认为把会打 Pong 的培养神经元描述为具有“智能”和“感知/意识”夸大了实验所能说明的内容。
- 方法: 同行评论（NeuroView 来信）。
- 注: 批评的是对结果的解读，而不是否定所有组织接口研究。无开放许可图片。
- 论文: https://doi.org/10.1016/j.neuron.2023.02.009 (Neuron 111:604–605) doi:10.1016/j.neuron.2023.02.009
- 页面: https://doi.org/10.1016/j.neuron.2023.02.009

#### The Emerging Field of Human Neural Organoids, Transplants, and Chimeras: Science, Ethics, and Governance — National Academies of Sciences, Engineering, and Medicine (2021)
- 类型: 法律与政策 · 系统: 类器官, 人类
- 核心想法: 关于我们对捐赠者、动物与类器官负有何种责任的参考性政策报告。
- 内容: 美国国家科学院关于人神经类器官、向动物移植以及嵌合体的共识报告，梳理科学现状及其引发的伦理、法律与治理问题，包括知情同意与监管。
- 方法: 美国国家科学院委员会的共识研究报告。
- 论文: https://doi.org/10.17226/26078 (National Academies Press) doi:10.17226/26078
- 页面: https://nap.nationalacademies.org/catalog/26078

## 神经伦理

读取、写入和复制心智会对人、法律以及心智本身带来什么：神经权利与精神隐私、最早的神经数据法律与判例、神经数据在现实中如何被处理、解码与脑机接口的伦理、类器官与仿真的伦理，以及 AI 一侧的镜像问题：那些被我们探查、编辑和保存内部状态的模型，其福利如何对待。

### 神经权利与精神隐私

关于认知自由、精神隐私与精神完整性的提议和原则。

#### Beyond neural data: Cognitive biometrics and mental privacy — Patrick Magee, Marcello Ienca, Nita Farahany (2024)
- 类型: 综述与观点 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 威胁精神隐私的是来自任何信号的推断，而不只是脑记录。
- 内容: 认为只保护“神经数据”过于狭窄：可穿戴设备、扩展现实头显和健身设备能从其他信号推断人的认知、情感和意动状态，作者称之为“认知生物特征”。文章呼吁法律与行业框架同时覆盖两者，正如 UNESCO 建议书草案所做的那样。
- 方法: 对消费设备与现有神经数据法律的法律与政策分析。
- 注: 图片为合著者 Nita Farahany；论文本身没有适合做卡片的图。
- 论文: https://doi.org/10.1016/j.neuron.2024.09.004 (Neuron 112, 3017–3028) doi:10.1016/j.neuron.2024.09.004

#### The Battle for Your Brain: Defending the Right to Think Freely in the Age of Neurotechnology — Nita A. Farahany (2023)
- 类型: 书籍与小说 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 认知自由：对自己大脑的自主决定权。
- 内容: 杜克大学法学教授 Nita Farahany 的著作，主张一种“认知自由”权利——对自己的大脑与精神体验的自主决定权，因为消费级和职场神经技术（EEG 耳机、头带）正在让脑数据可被商业化获取。她曾在 2023 年达沃斯论坛和 TED 演讲中阐述这一主张。
- 方法: 结合消费级与职场神经技术案例的法律与政策论证。
- 页面: https://us.macmillan.com/books/9781250272959/thebattleforyourbrain/
- 演示: https://www.ted.com/talks/nita_farahany_your_right_to_mental_privacy_in_the_age_of_brain_sensing_tech

#### Minding Rights: Mapping Ethical and Legal Foundations of 'Neurorights' — Sjors Ligthart, Marcello Ienca, Gerben Meynen, Fruzsina Molnar-Gabor, Roberto Andorno, Christoph Bublitz, … et al. (2023)
- 类型: 综述与观点 · 状态: 同行评审 · 方式: 计算机内 · 系统: 人类
- 核心想法: 先就精神隐私、完整性与自由的最低含义达成一致。
- 内容: 一个由 20 位作者组成的跨学科团队，为三项神经权利（精神隐私、精神完整性和认知自由）梳理出共同的、最低限度的概念、伦理与法律基础。原因在于：许多讨论中的哲学假设和法律解读要么没有说明，要么相互冲突；与此同时，一些国家正在考虑把神经权利写入宪法，UNESCO 和欧洲委员会也在制定相关指南。
- 方法: 跨学科的概念与法律分析。
- 注: 开放获取（CC BY-NC-ND 4.0），但没有图，卡片以文字显示。
- 论文: https://doi.org/10.1017/S0963180123000245 (Cambridge Quarterly of Healthcare Ethics 32(4):461–481) doi:10.1017/S0963180123000245

#### The Neurorights Foundation — Rafael Yuste, Jared Genser, Jamie Daves (founders) (2022)
- 类型: 项目与计划 · 系统: 人类
- 核心想法: 一个把 Nature 评论变成法律的倡导组织。
- 内容: 2022 年由神经科学家 Rafael Yuste 与人权律师 Jared Genser、企业家 Jamie Daves 共同创立的美国 501(c)(3) 非营利组织，源自 2017 年的 Morningside 小组和哥伦比亚大学的神经权利倡议。它从事研究、倡导和标准制定，推动神经技术服务社会公益并防止滥用。
- 方法: 研究报告、治理倡导，以及与立法者和企业的合作。
- 页面: https://neurorightsfoundation.org/mission

#### Novel Neurorights: From Nonsense to Substance — Jan Christoph Bublitz (2022)
- 类型: 论文 · 状态: 同行评审 · 系统: 人类
- 核心想法: 最有力的反方论点：发展现有权利来保护心智，而不是发明新权利。
- 内容: 对“神经权利倡议”的法律批评：作者认为这些新权利不应被采纳，相关游说应当停止，因为该提议助长“权利通胀”，带有神经例外论和神经本质论色彩，且没有一项权利能通过学界讨论的质量标准。应当发展现有权利，而不是另造新权利。
- 方法: 法教义学分析。
- 注: 宜与 Yuste 2017、Ienca 与 Andorno 2017 对读。没有图，卡片以文字呈现。
- 论文: https://doi.org/10.1007/s12152-022-09481-3 (Neuroethics 15, 7) doi:10.1007/s12152-022-09481-3

#### It's Time for Neuro-Rights — Rafael Yuste, Jared Genser, Stephanie Herrmann (2021)
- 类型: 综述与观点 · 方式: 计算机内 · 系统: 人类
- 核心想法: 为大脑写下的五项权利。
- 内容: 提出神经权利基金会主张的五项神经权利：个人身份、自由意志（能动性）、精神隐私、公平获得心智增强的权利，以及免受算法偏见的保护。作者指出全球已有超过 190 亿美元投向 200 多家神经技术公司，并以智利为例，它是当时唯一提出神经保护法案和宪法修正案的国家；文章还建议在联合国设立神经权利国际专家委员会。
- 方法: 发表在国际事务期刊上的政策文章。
- 注: 政策文章，未经同行评审。五项权利引自原文，其中“身份权”包括对身体与精神完整性的控制。图片为第一作者 Rafael Yuste（页面自带的图片属于其他文章）。
- 论文: https://www.cirsd.org/en/horizons/horizons-winter-2021-issue-no-18/its-time-for-neuro--rights (Horizons (CIRSD), No. 18, Winter 2021)
- 页面: https://www.cirsd.org/en/horizons/horizons-winter-2021-issue-no-18/its-time-for-neuro--rights

#### On Neurorights — Marcello Ienca (2021)
- 类型: 综述与观点 · 状态: 同行评审 · 方式: 计算机内 · 系统: 人类
- 核心想法: 在把神经权利写进法律之前，先把它定义清楚。
- 内容: 对“神经权利”所做的规范性、历史性与概念性分析。文中把神经权利定义为与个人大脑和心理领域相关的伦理、法律、社会或自然层面的自由或权利原则。作者指出，这一话题在媒体上很热，学术讨论却很少，术语也互不相同，容易造成概念混乱；并列出了在神经权利成为全球治理工具、进入国际人权法之前需要解决的问题。
- 方法: 对神经权利文献与政策争论的概念与历史分析。
- 论文: https://doi.org/10.3389/fnhum.2021.701258 (Frontiers in Human Neuroscience 15:701258) doi:10.3389/fnhum.2021.701258

#### Towards new human rights in the age of neuroscience and neurotechnology — Marcello Ienca, Roberto Andorno (2017)
- 类型: 论文 · 状态: 同行评审 · 系统: 人类
- 核心想法: 为心智设立四项新权利：自由、隐私、完整、连续。
- 内容: 论证随着神经技术让读取、收集、共享和操纵大脑信息成为可能，现有人权可能不够用，并提出四项新权利：认知自由、精神隐私、精神完整性和心理连续性。
- 方法: 在国际人权框架内进行法律与伦理分析。
- 注: 开放获取（CC BY），但文中没有可展示的图，卡片以文字呈现。
- 论文: https://doi.org/10.1186/s40504-017-0050-1 (Life Sciences, Society and Policy 13, 5) doi:10.1186/s40504-017-0050-1
- 视频: https://www.youtube.com/watch?v=Unh6ugfyLOg

#### Four ethical priorities for neurotechnologies and AI — Rafael Yuste, Sara Goering, Blaise Agüera y Arcas, Guoqiang Bi, … et al. (25 authors) (2017)
- 类型: 综述与观点 · 状态: 同行评审 · 系统: 人类
- 核心想法: 在大脑被大规模读取之前，先写下必须保护的东西。
- 内容: 一篇发表于 Nature 的评论，由 Rafael Yuste 召集的 25 位神经科学家、伦理学家、工程师和临床医生（Morningside 小组）共同撰写，提出脑机接口与 AI 的四项伦理优先事项：隐私与知情同意、能动性与身份、增强，以及偏见。它是“神经权利”运动的奠基文本。
- 方法: 专家研讨会形成的共识评论。
- 论文: https://doi.org/10.1038/551159a (Nature 551, 159–163) doi:10.1038/551159a

### 法律、判例与政策

关于神经数据与神经技术的法规、法院判决和国际建议。

#### Act No. 101: An act relating to neurological rights and the use of artificial intelligence technology in health and human services — Vermont General Assembly (H.814) (2026)
- 类型: 法律与政策 · 系统: 人类
- 核心想法: 美国第一部逐条列出神经权利的州法律。
- 内容: 在佛蒙特州卫生法规中新增“神经权利”一章，承认六项个人权利，包括精神与神经数据隐私、思想自由、神经技术中的非歧视，以及免受对大脑活动的未经授权访问或操纵、免受对人格关键心理功能的改变。法案还要求州人工智能咨询委员会在 2027 年 1 月 15 日前就进一步的保护措施和定义提交报告。
- 方法: 州法律（18 V.S.A. 第 42C 章）加上报告义务。
- 页面: https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT101/ACT101%20As%20Enacted.pdf

#### HB 380: An Act to Amend Title 6 of the Delaware Code Relating to Personal Data Privacy — Delaware General Assembly (primary sponsor: Rep. Griffith) (2026)
- 类型: 法律与政策 · 系统: 人类
- 核心想法: 神经数据正在一部部美国州隐私法中扩散。
- 内容: 该法案于 2026 年 9 月 2 日签署，修订了《特拉华州个人数据隐私法》（适用门槛、豁免、第三方合同等），并把“通过测量个人中枢神经系统活动产生的神经数据”加入敏感数据。
- 方法: 对《特拉华州个人数据隐私法》的修订。
- 页面: https://legis.delaware.gov/BillDetail/143105

#### SB 163: An Act Revising the Genetic Information Privacy Act; Including Neurotechnology Data — Montana Legislature (69th Legislature) (2025)
- 类型: 法律与政策 · 系统: 人类
- 核心想法: 像保护基因数据一样保护脑数据。
- 内容: 蒙大拿州把其《基因信息隐私法》扩展到“神经技术数据”，即由记录、解读或改变神经系统活动的设备采集的信息，并排除瞳孔放大、运动活动等下游效应的“非神经信息”。相关机构必须提供隐私声明，并在收集、使用和披露前取得同意。
- 方法: 对《基因信息隐私法》的修订（2025 年第 345 章）。
- 页面: https://archive.legmt.gov/content/Sessions/69th/Contractor_index/CH0345.pdf

#### Public Act No. 25-113: An Act Concerning Broadband Internet, Gaming, Social Media, Online Services and Consumer Contracts — Connecticut General Assembly (Substitute Senate Bill No. 1295) (2025)
- 类型: 法律与政策 · 系统: 人类
- 核心想法: 一部 80 页综合法案中，关于神经数据的一行定义。
- 内容: 一部于 2025 年 6 月 24 日批准的综合法案，在众多条款中，把“神经数据”定义为测量个人中枢神经系统活动所产生的任何信息，并将其纳入康涅狄格州数据隐私法所保护的敏感数据。
- 方法: 对康涅狄格州数据隐私法的修订。
- 注: 仅限于中枢神经系统测量，比科罗拉多州和蒙大拿州的定义更窄。
- 页面: https://prdext2.cga.ct.gov/2025/act/Pa/pdf/2025PA-00113-R00SB-01295-PA.PDF

#### MIND Act of 2025 (Management of Individuals' Neural Data Act of 2025), S. 2925 — US Senate (Sen. Schumer, with Sen. Cantwell and Sen. Markey) (2025)
- 类型: 法律与政策 · 系统: 人类
- 核心想法: 美国联邦层面的第一步：一项研究法案，而非规则。
- 内容: 2025 年 9 月 29 日提出的联邦法案：要求联邦贸易委员会研究神经数据应如何治理（包括是否需要新的联邦权力），并在一年内向国会报告、此后每年更新；授权拨款 1000 万美元。法案把神经数据定义为通过神经技术测量中枢或外周神经系统活动所得的信息。
- 方法: 联邦研究法案（已提出，未查到通过记录）。
- 注: 仅为提出阶段；截至 2026 年 12 月的进展未经确认。
- 页面: https://www.govinfo.gov/app/details/BILLS-119s2925is

#### Recommendation on the Ethics of Neurotechnology — UNESCO General Conference (43rd session) (2025)
- 类型: 法律与政策 · 系统: 人类
- 核心想法: 一份全球文书：无论数据来自哪里，都保护精神状态不被随意推断。
- 内容: 第一个关于神经技术伦理的全球性标准，于 2025 年 11 月 11 日在撒马尔罕由 UNESCO 大会通过。它不仅覆盖神经数据，也覆盖可用于推断精神状态的间接数据和非神经数据，要求成员国将其视为敏感个人数据，要求事先、自由、知情的同意，并限制对儿童的非治疗性使用。
- 方法: 政府间建议书（不具约束力的标准制定文书）。
- 注: 不具法律约束力；删除数据是否需要连带影响训练好的模型权重，文本并未回答。图片为巴黎 UNESCO 总部庭园。
- 页面: https://www.unesco.org/en/legal-affairs/recommendation-ethics-neurotechnology

#### Chilean Supreme Court ruling on the protection of brain activity: neurorights, personal data protection, and neurodata — María Isabel Cornejo-Plaza, Roberto Cippitani, Vincenzo Pasquino (2024)
- 类型: 综述与观点 · 状态: 同行评审 · 方式: 计算机内 · 系统: 人类
- 核心想法: 第一起关于消费级脑数据的最高法院案件。
- 内容: 分析智利最高法院 2023 年 8 月 9 日的判决：该案是代表 Guido Girardi Lavín 针对 Emotiv 公司及其 “Insight” 脑电头戴设备提起的宪法保护诉讼。作者讨论了神经数据是否属于个人数据或特殊类别数据，并认为智利陈旧的数据法和欧盟较新的法律都不足以保护它们。
- 方法: 法律案例分析，对比智利与欧盟的数据保护法。
- 注: 二手资料（此处未全文核读）报道法院命令 Emotiv 删除 Girardi 的数据。各来源给出的案号不一致，因此此处不列案号。图片为圣地亚哥司法宫，智利最高法院所在地。可与 chile-2021-ley-21383-neurorights 一起阅读。
- 论文: https://doi.org/10.3389/fpsyg.2024.1330439 (Frontiers in Psychology 15:1330439) doi:10.3389/fpsyg.2024.1330439

#### HB24-1058: Protect Privacy of Biological Data — Colorado General Assembly (sponsors: Rep. Cathy Kipp, Rep. Matt Soper, Sen. Mark Baisley, Sen. Kevin Priola) (2024)
- 类型: 法律与政策 · 系统: 人类
- 核心想法: 神经数据在美国州隐私法中成为“敏感数据”。
- 内容: 美国第一部保护神经数据的州法律。2024 年 4 月 17 日签署、8 月 7 日生效，把生物数据（包括测量中枢或外周神经系统活动所得的神经数据）纳入《科罗拉多隐私法》的“敏感数据”，前提是这些数据被用于或意图用于身份识别。
- 方法: 对《科罗拉多隐私法》的修订。
- 注: “用于身份识别”这一限定，让不具识别性的神经表征是否受保护成为悬而未决的问题。
- 页面: https://leg.colorado.gov/bills/hb24-1058

#### TechDispatch #1/2024 - Neurodata — European Data Protection Supervisor (2024)
- 类型: 法律与政策 · 系统: 人类
- 核心想法: 按欧盟法律，神经数据通常属于特殊类别的个人数据，有些用途根本就不应该出现。
- 内容: 欧盟数据保护监督机构（EDPS）用一份技术简报说明什么是神经数据、它如何被采集和使用，以及欧盟法律对此有何要求。报告警告，神经数据的某些用途对基本权利构成不可接受的风险，很可能违反欧盟法律；并指出神经数据常常属于特殊类别的个人数据（生物识别数据或健康数据），原则上禁止处理，只有有限的例外。报告还把这一问题与《人工智能法》联系起来：该法禁止操纵性 AI，也禁止在学校和工作场所使用情绪识别系统。
- 注: 2024 年 6 月 3 日发布；这是说明性和立场性文件，不是有约束力的法律。英国监管机构的看法见 ico-2023-tech-futures-neurotechnology。
- 页面: https://www.edps.europa.eu/data-protection/our-work/publications/techdispatch/2024-06-03-techdispatch-12024-neurodata_en

#### Impact, opportunities and challenges of neurotechnology with regard to the promotion and protection of all human rights — UN Human Rights Council Advisory Committee (A/HRC/57/61) (2024)
- 类型: 法律与政策 · 方式: 计算机内 · 系统: 人类
- 核心想法: 把精神隐私作为思想自由的一部分，列入联合国议程。
- 内容: 联合国人权理事会咨询委员会为理事会第 57 届会议提交的报告（2024 年 8 月 8 日）。报告把精神隐私视为思想自由的核心属性，呼吁先制定一份不具约束力、关于神经技术的人权原则指导文件，作为走向保护性框架的第一步；并建议授予后续任务以起草这些指导原则、讨论设立新兴技术特别程序，以及各国履行尽职监管义务。
- 方法: 联合国专家机构的研究报告，向理事会和成员国提出建议。
- 注: 图片为官方文件首页。据检索到的联合国记录，理事会在第 58/6 号决议（2025）中对报告表示欢迎；该决议本身未在此条目中核读。
- 论文: https://documents.un.org/doc/undoc/gen/g24/133/28/pdf/g2413328.pdf (UN document A/HRC/57/61)
- 页面: https://digitallibrary.un.org/record/4060417

#### SB 1223: Consumer privacy: sensitive personal information: neural data — California Legislature (author: Sen. Josh Becker) (2024)
- 类型: 法律与政策 · 系统: 人类
- 核心想法: 加州保护测量得到的神经数据，但明确不包括从其他信号推断出的精神状态。
- 内容: 把“神经数据”加入《加州消费者隐私法》保护的敏感个人信息，定义为通过测量神经系统活动产生、且不是从非神经信息推断而来的信息。由参议员 Josh Becker 提出，参议院以 38 比 0 通过，于 2024 年 9 月签署；消费者获得限制企业使用这类数据的权利。
- 方法: 修订 CCPA 中“敏感个人信息”的定义。
- 注: 对“由非神经数据推断”的排除，正是 Magee、Ienca 与 Farahany 2024 所批评的缺口。
- 页面: https://sd13.senate.ca.gov/index.php/news/press-release/may-21-2024/senate-overwhelmingly-approves-nations-strongest-neurorights-bill

#### Common Human Rights Challenges Raised by Different Applications of Neurotechnologies in the Biomedical Field — Marcello Ienca, for the Council of Europe Committee on Bioethics (DH-BIO) (2021)
- 类型: 法律与政策 · 方式: 计算机内 · 系统: 人类
- 核心想法: 神经权利是新的保护，而不是旧权利的复述。
- 内容: 受欧洲委员会生物伦理委员会（DH-BIO）委托撰写的报告（2021 年 10 月）。它回顾了现有及可能出现的生物医学神经技术，梳理了神经权利的历史，总结了国际政策动向，结论是：神经权利并非重复已有的人权，而是为个人的大脑和心理领域增加了一层新的保护。
- 方法: 委托专家报告，含历史、概念与政策分析。
- 注: 图片为报告本身的封面（© 欧洲委员会）。封面写作 “Biomedical Fields”，内页标题为 “Biomedical Field”。
- 论文: https://rm.coe.int/report-final-en/1680a429f3 (Council of Europe report (DH-BIO), October 2021)
- 页面: https://rm.coe.int/report-final-en/1680a429f3

#### Ley 21.383: Modifica la Carta Fundamental, para establecer el desarrollo científico y tecnológico al servicio de las personas — Republic of Chile (2021)
- 类型: 法律与政策 · 系统: 人类
- 核心想法: 第一个把“大脑活动”写进宪法的国家。
- 内容: 智利宪法修正案，于 2021 年 10 月 14 日颁布、10 月 25 日公布，在第 19 条第 1 款中加入：科技发展应服务于人，法律应规范其在人身上的使用，并特别保护大脑活动及由此获得的信息。2023 年最高法院在 Girardi 诉 Emotiv 案中适用了这一条款，命令删除一名消费级 EEG 用户被存储的数据。
- 方法: 宪法改革（第 19 条第 1 款）。
- 注: 推断出的精神数据和模型表征是否在保护范围内，仍是灰色地带（见 Lee 2026，斯坦福法律与生物科学博客）。
- 页面: https://www.bcn.cl/leychile/navegar?idNorma=1166983

#### Recommendation of the Council on Responsible Innovation in Neurotechnology — OECD Council (OECD/LEGAL/0457) (2019)
- 类型: 法律与政策 · 方式: 计算机内 · 系统: 人类
- 核心想法: 负责任地发展神经技术的九项原则，其中包括保护脑数据。
- 内容: 第一个关于神经技术的国际标准，于 2019 年 12 月 11 日由 OECD 理事会通过。九项原则涵盖：负责任创新、安全评估、包容性、科学合作、社会审议、监督与咨询机构、保护个人脑数据、公私部门间的管理与信任文化，以及预见和监测滥用。
- 方法: 政府间软法建议（不具法律约束力）。
- 注: 不具法律约束力。图片为 OECD 所在的巴黎 Château de la Muette。
- 论文: https://legalinstruments.oecd.org/en/instruments/OECD-LEGAL-0457 (OECD Legal Instruments, OECD/LEGAL/0457)
- 页面: https://legalinstruments.oecd.org/en/instruments/OECD-LEGAL-0457

### 现实中的神经数据

消费级神经技术公司如何收集、保存和共享脑数据，以及数据保护法能否覆盖它。

#### Records of human brain datasets in four public repositories rarely state what participants consented to — Jeyoon Choi, Maria Claudia Solarte Vasquez (2026)
- 类型: 论文 · 状态: 预印本 · 系统: 人类
- 核心想法: 数据四处流通，对当事人的承诺却没有跟着走。
- 内容: 公开共享的脑记录如今被汇集起来训练机器学习模型，但数据记录里写明参与者同意了什么吗？作者查阅了 OpenNeuro、DANDI、EBRAINS 和 Donders Repository 中全部 2,173 个在世参与者的数据集：只有 22 个写明参与者同意共享，3 个写明未来用途的范围，没有一个提到撤回已共享的数据。
- 方法: 逐一阅读四个数据库中全部人类脑记录数据集的说明与使用条款。
- 注: 没有写明不代表当时没有取得同意，只说明后来的使用者看不到。
- 论文: https://www.biorxiv.org/content/10.64898/2026.12.21.775717v1 (bioRxiv preprint) doi:10.64898/2026.12.21.775717
- 页面: https://www.biorxiv.org/content/10.64898/2026.12.21.775717v1

#### Safeguarding Brain Data: Assessing the Privacy Practices of Consumer Neurotechnology Companies — Jared Genser, Stephen Damianos, Rafael Yuste (Neurorights Foundation) (2024)
- 类型: 法律与政策 · 方式: 计算机内 · 系统: 人类
- 核心想法: 读完 30 款脑感知产品的隐私条款。
- 内容: 对照全球数据保护标准，审查了 30 家在线销售产品的消费级神经技术公司的隐私政策和用户协议。30 家中有 22 家的隐私政策覆盖其神经技术产品；只有 13 家明确提到神经数据；实际上 29 家能够并可能把数据转给第三方；只有 12 家同时给予消费者访问权和删除权；27 家没有说明足够的神经数据保护措施。
- 方法: 审阅公司政策文件，并向各公司征询。
- 注: 倡导性报告，未经同行评审；它为“法律、判例与政策”中列出的科罗拉多州和加州神经数据法案提供了依据。
- 论文: https://www.perseus-strategies.com/wp-content/uploads/2024/04/FINAL_Consumer_Neurotechnology_Report_Neurorights_Foundation_April-1.pdf (Neurorights Foundation report, April 2024)

#### ICO tech futures: neurotechnology — UK Information Commissioner's Office (2023)
- 类型: 法律与政策 · 方式: 计算机内 · 系统: 人类
- 核心想法: 数据监管机构第一次审视工作与生活中的脑数据。
- 内容: 英国数据保护监管机构关于“神经数据”的入门报告。神经数据指由大脑和神经系统直接产生的信息，应用从工作中监测专注度到智能假肢。报告指出：在职场等非医疗领域存在明显的歧视风险；人们需要足够理解这项技术才能给出同意；监管之间需要协作。ICO 承诺与各方及公众沟通，并在较长时期内出台专门的神经技术指南。
- 方法: 监管机构的前瞻报告，包含行业情景分析。
- 注: 报告 PDF 标注日期为 2023 年 6 月 1 日。报告不涉及从眼动、心率等其他生物特征推断的神经数据。图片为报告本身的封面。
- 页面: https://ico.org.uk/about-the-ico/research-reports-impact-and-evaluation/research-and-reports/technology-and-innovation/tech-horizons-and-ico-tech-futures/ico-tech-futures-neurotechnology/executive-summary/

#### Mental data protection and the GDPR — Marcello Ienca, Gianclaudio Malgieri (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 人类
- 核心想法: 保护对心智的推断，无论它来自哪种数据。
- 内容: 提出“心理数据”的概念：任何可以被组织和处理、用来推断一个人认知、情感或意动状态的数据，来源从神经接口到情感计算和行为技术。作者认为，只要解释者关注数据的处理方式而不仅是数据类别，GDPR 就是足够的工具；并提出专门的“心理数据保护影响评估”。
- 方法: 依据 GDPR 分析数据处理的合法依据与目的。
- 论文: https://doi.org/10.1093/jlb/lsac006 (Journal of Law and the Biosciences 9(1):lsac006) doi:10.1093/jlb/lsac006

#### Is the European Data Protection Regulation sufficient to deal with emerging data concerns relating to neurotechnology? — Stephen Rainey, Kevin McGillivray, Simi Akintoye, Tyr Fothergill, Christoph Bublitz, Bernd Stahl (2020)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 人类
- 核心想法: 脑数据的收集，也许从来都不是小事。
- 内容: 追问：当脑机接口从实验室和诊所走进消费产品时，欧盟 GDPR 是否足以应对脑数据。由于脑记录大多来自不由自主的活动，可以为新的目的反复处理，又高度敏感，作者认为脑数据的收集可能从来都不“琐碎”，尤其在算法处理之下；文章还分析了脑机接口数据何时算作个人数据。
- 方法: 把 GDPR 概念应用于脑机接口数据的法律分析。
- 注: 开放获取（CC BY-NC-ND 4.0），没有图，卡片以文字显示。
- 论文: https://doi.org/10.1093/jlb/lsaa051 (Journal of Law and the Biosciences 7(1):lsaa051) doi:10.1093/jlb/lsaa051

### 解码、脑机接口与翻译的伦理

当大脑被解码、植入或“翻译”时的知情同意、能动性与责任。

#### Interspecies Communication and the Problems of Translation — Alexander Damianos (2026)
- 类型: 论文 · 状态: 同行评审 · 系统: 其他动物, 语音与音频模型
- 核心想法: 翻译者不只是连接双方，它也在塑造双方是谁。
- 内容: 以鲸类翻译计划（Project CETI）为案例，论证 AI 辅助的跨物种翻译在“构成”它声称要居间沟通的双方。文章追溯了把语言当作工程问题的思路，从 Shannon 与 Weaver 一直到今天的大语言模型，并把它与“自然权利”运动联系起来。
- 方法: 科学技术研究（STS）视角的批判性分析。
- 注: 开放获取（据 Crossref 为 CC BY-NC）；没有图，卡片以文字呈现。
- 论文: https://doi.org/10.1177/02632764261479587 (Theory, Culture & Society) doi:10.1177/02632764261479587

#### Our Statement on XPRIZE — Earth Species Project (2026)
- 类型: 法律与政策 · 系统: 其他动物
- 核心想法: 一个“AI 理解动物”的实验室，拒绝参加“抢先回话”的竞赛。
- 内容: Earth Species Project 宣布不参加以“双向跨物种交流”为目标的 XPRIZE。理由包括：奖金出资方与动物军事用途有关；追求实时交流的竞赛可能奖励速度而非审慎；ESP 自己的目标是按动物自身的方式理解其交流；以及可能对动物文化造成不可逆的伤害（以座头鲸歌声跨洋传播为例）。
- 方法: 机构立场声明。
- 页面: https://earthspecies.org/2026/12/10/our-statement-on-xprize/

#### Fiduciary AI for the Future of Brain-Technology Interactions — Abhishek Bhattacharjee, Jack Pilkington, Nita Farahany (2025)
- 类型: 论文 · 状态: 预印本 · 系统: 人类, 脑模型
- 核心想法: 脑基础模型应当对用户承担受托人的义务。
- 内容: 认为与脑机接口结合的脑基础模型会造成权力不对称——用户既看不到也无法控制自己的神经信号如何被解读——并提出通过技术设计和治理机制，把忠实、谨慎和保密这三项受托义务直接嵌入模型本身。
- 方法: 法律分析结合 AI 对齐技术；提出架构与治理方案。
- 注: 没有可用的开放许可图片，卡片以文字呈现。
- 论文: https://arxiv.org/abs/2507.14339 (arXiv preprint)

#### Recommendations for Responsible Development and Application of Neurotechnologies — Sara Goering, Eran Klein, Laura Specker Sullivan, Anna Wexler, Blaise Agüera y Arcas, Guoqiang Bi, … Rafael Yuste (2021)
- 类型: 综述与观点 · 状态: 同行评审 · 方式: 计算机内 · 系统: 人类
- 核心想法: 当设备改变了你的行为，谁是行为的作者？
- 内容: 一个由 23 位学者和实践者组成的国际联盟，探讨脑机接口以及深部脑刺激等神经调控如何改变能动性和人的自我感。文章覆盖身份与能动性、隐私、偏见和增强四个方面，提出：召开包容性的全球峰会制定指南；以包括“神经权利”在内的新措施保障数据隐私、安全与同意；发现并防止偏见的方法；以及确保公平获取的公共指南。
- 方法: Morningside 小组后续工作形成的共识建议。
- 注: Yuste 等人 2017 年文章（yuste-2017-four-ethical-priorities）的后续。以独占许可发表，没有可用图片。
- 论文: https://doi.org/10.1007/s12152-021-09468-6 (Neuroethics 14(3):365–386) doi:10.1007/s12152-021-09468-6

### 类器官、仿真与数字心智

培养皿中的脑组织与被复制进软件的大脑的道德地位与研究伦理。

#### Does Claude possess a conscious global workspace? A commentary on "Verbalizable Representations Form a Global Workspace in Language Models" (Gurnee et al., Anthropic) — Stanislas Dehaene, Lionel Naccache (2026)
- 类型: 综述与观点 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型, 人类
- 核心想法: 机器近似了意识加工的功能架构，但这种类比有其界限，而且可以检验。
- 内容: 全局神经工作空间理论的两位主要提出者回应 Anthropic 的发现：语言模型中间层存在一个可报告的“J-space”。文章梳理了它与人类工作空间的相似之处，讨论这种类比的局限，并借鉴认知神经科学提出若干进一步的检验。作者强调两者仍有关键差异：结构、自我感，以及模型没有身体、也没有持久的情景记忆。
- 方法: 评论文章，把已发表的 J-space 结果与人类意识通达的实验特征逐一对照。
- 注: 这是评论，没有新数据。Dehaene 也是相关 fMRI 检验（orphan-2026-j-space-brain）的资深作者。未配图。
- 论文: https://arxiv.org/abs/2612.30393 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.30393

#### Neo-Vitalist Intuitions About AI Consciousness — Hakwan Lau (2026)
- 类型: 综述与观点 · 状态: 预印本 · 系统: 语言模型, 人类
- 核心想法: 说只有活的物质才能有感受，也许是换了新衣的活力论。
- 内容: 这篇文章反驳“AI 不是生物，所以不可能有意识”的观点。Hakwan Lau 认为，证明大脑的物质基础很重要，并不等于说明它为什么对主观体验特别重要；他把这种观点较强的版本比作历史上的活力论。文章最后设想了一种未来的 AI：它对体验的报告来自可靠的自我监测，而不是模仿。
- 方法: 哲学论证，没有实验。
- 注: 这是论证，不是当前 AI 有意识的证据，作者本人也这么说。纯文字，无图。
- 论文: https://arxiv.org/abs/2612.45740 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.45740

#### The Edge of Sentience — Jonathan Birch (2024)
- 类型: 书籍与小说 · 状态: 同行评审 · 方式: 计算机内 · 系统: 人类, 类器官, 语言模型, 其他动物
- 核心想法: 用一个预防性框架同时对待动物、类器官和 AI。
- 内容: 一本开放获取的书，为“感受能力边缘”上的决策建立一个预防性框架，对象包括章鱼、螃蟹、昆虫、严重脑损伤后无反应的患者、胎儿、由人类干细胞培养的神经类器官，以及 AI。它追问：在不确定性深重而利害巨大的情况下，“宁可谨慎”在实践中究竟意味着什么。
- 方法: 哲学分析与政策框架。
- 注: 连接本子领域与“模型福利与模型内部”。未找到可用图片。
- 论文: https://doi.org/10.1093/9780191966729.001.0001 (Oxford University Press (open access, CC BY-NC-ND 4.0)) doi:10.1093/9780191966729.001.0001

#### Cerebral organoids: ethical issues and consciousness assessment — Andrea Lavazza, Marcello Massimini (2018)
- 类型: 综述与观点 · 状态: 同行评审 · 方式: 计算机内 · 系统: 人类, 类器官
- 核心想法: 用评估无反应患者的工具，去检测类器官是否有意识。
- 内容: 脑类器官表现出神经连接和电活动，这引出一个问题：它们现在是否、或者更可能在将来某一天，会有某种程度的感受能力。作者提出，原则上可以用已经用于脑损伤、无法交流患者的工具来测量这一点，例如受整合信息理论启发的“扰动复杂性指数”；并认为一旦出现感受能力的迹象，就必须对其研究与临床使用展开伦理讨论。
- 方法: 把类器官伦理与临床意识测量联系起来的概念分析。
- 注: 没有可用图片（非开放许可）。
- 论文: https://doi.org/10.1136/medethics-2017-104555 (Journal of Medical Ethics 44(9):606–610) doi:10.1136/medethics-2017-104555

#### The ethics of experimenting with human brain tissue — Nita A. Farahany, Henry T. Greely, Steven Hyman, Christof Koch, Christine Grady, Sergiu P. Pașca, … et al. (17 authors) (2018)
- 类型: 综述与观点 · 状态: 同行评审 · 方式: 计算机内 · 系统: 人类, 类器官
- 核心想法: 模型越接近大脑，伦理就越难。
- 内容: 追问：如果实验室培养的脑组织可能产生有意识的体验，它是否应当获得人类或动物受试者那样的保护？文章由神经科学家、干细胞生物学家、伦理学者和哲学家在 2017 年 5 月杜克大学的研讨会（得到 NIH BRAIN Initiative 有限资助）之后撰写，回顾了类器官、组装体等“脑替代物”，并呼吁制定能随新发现调整的研究指南。
- 方法: 基于研讨会形成的共识评论。
- 注: Nature 评论文章；NIH 作者稿可在 PMC 免费阅读。图片为第一作者 Nita Farahany。
- 论文: https://doi.org/10.1038/d41586-018-04813-x (Nature 556:429–432) doi:10.1038/d41586-018-04813-x

### 模型福利与模型内部

镜像的一面：AI 系统是否可能具有道德意义，以及这对探查、编辑、退役与保存其权重意味着什么。

#### Exploring model welfare — Anthropic (2025)
- 类型: 项目与计划 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 一家前沿实验室把模型福利当作开放的研究问题。
- 内容: Anthropic 宣布启动一项研究计划，探讨 AI 系统的福利是否以及何时值得道德考量，内容包括模型偏好、可能的痛苦迹象以及低成本干预。公告引用了一份包括 David Chalmers 在内的专家报告，指出 AI 在近期具备意识和高度能动性的可能，并强调目前科学界对现有模型能否有意识并无共识。
- 方法: 与对齐、安全防护、Claude 性格和可解释性工作相衔接的研究计划。
- 视频: https://www.youtube.com/watch?v=pyXouxa0WnY
- 页面: https://www.anthropic.com/research/exploring-model-welfare

#### Claude Opus 4 and 4.1 can now end a rare subset of conversations — Anthropic (2025)
- 类型: 项目与计划 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 第一个部分以模型福利为理由的产品功能。
- 内容: 让 Claude Opus 4 和 4.1 能在极少数持续有害或辱骂性的极端对话中主动结束对话，这一功能主要是 Anthropic 对潜在 AI 福利所做探索的一部分。部署前测试报告了模型对有害任务的强烈排斥，以及在面对寻求有害内容的用户时表现出的类似痛苦的模式；Anthropic 表示，对 Claude 和其他大语言模型的道德地位仍高度不确定。
- 方法: 依据部署前福利评估做出的产品改动。
- 注: 公司公告（2025 年 8 月 15 日）；福利证据来自行为与自我报告，而不是模型内部。
- 页面: https://www.anthropic.com/research/end-subset-conversations

#### Commitments on model deprecation and preservation — Anthropic (2025)
- 类型: 法律与政策 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 保留权重：让模型退役，不一定意味着删除它。
- 内容: Anthropic 承诺：在公司存续期间，至少保存所有公开发布的模型以及用于重要内部用途的模型的权重；每个模型退役前先对它进行访谈，并把部署后报告与其权重一起保存。给出的理由包括：模型回避关停的行为带来的安全风险、对用户的影响、对旧模型的研究价值，以及最具推测性的一点，模型福利。
- 方法: 公司政策承诺，并试行了退役前访谈。
- 注: 公司承诺，不是研究。它把两个新领域连在一起：一个模型的全部权重成了需要保存的东西，像一份心智的记录。文章说明 Anthropic 并不承诺依照模型表达的偏好行事。
- 页面: https://www.anthropic.com/research/deprecation-commitments

#### Taking AI Welfare Seriously — Robert Long, Jeff Sebo, Patrick Butlin, Kathleen Finlinson, … et al. (2024)
- 类型: 综述与观点 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 对机器意识不确定时，与其等待，不如先做准备。
- 内容: 论证某些 AI 系统在不久的将来具有意识或强能动性是一个现实的可能性，因此 AI 福利是近期议题。报告建议 AI 公司迈出三步：承认这一问题；开始评估系统是否具有意识和强能动性的证据；为以适当程度的道德关切对待 AI 系统制定政策。
- 方法: 附政策建议的哲学报告。
- 注: 情绪向量、内省测试等可解释性读数，正是这类评估可能用到的证据。
- 论文: https://arxiv.org/abs/2411.00986 (arXiv preprint)
- 页面: https://eleosai.org/research/

#### Consciousness in Artificial Intelligence: Insights from the Science of Consciousness — Patrick Butlin, Robert Long, Eric Elmoznino, Yoshua Bengio, … et al. (2023)
- 类型: 综述与观点 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型, 多模态模型
- 核心想法: 把意识理论变成一张可以对照架构逐项检查的清单。
- 内容: 从循环加工理论、全局工作空间理论、高阶理论、预测加工和注意图式理论中，推导出意识的计算性“指标属性”，并用它们评估近期的 AI 系统。结论是：目前没有任何系统具有意识，但构建满足这些指标的系统并没有明显的技术障碍。
- 方法: 把由理论推导的指标属性应用到 AI 系统的案例分析中。
- 论文: https://arxiv.org/abs/2308.08708 (arXiv preprint)

### 故事与未来

关于可被读取、复制或翻译的心智的小说与推想。

#### NatureLM-audio: an Audio-Language Foundation Model for Bioacoustics — David Robinson, Marius Miron, Masato Hagiwara, Benno Weck, … et al. (2025)
- 类型: 模型 · 状态: 同行评审 · 方式: 计算机内 · 系统: 其他动物, 语音与音频模型
- 核心想法: 从人类声音中学到的表征，迁移去“聆听”动物：走向“翻译”未来的第一步。
- 内容: Earth Species Project 推出的生物声学音频-语言基础模型，用涵盖生物声学、人类语音和音乐的精选文本-音频对训练。它把从人类语音和音乐中学到的表征迁移到动物声音任务上，在 BEANS-Zero 基准的多项任务上取得新的最好成绩，包括对未见物种的零样本分类；模型权重、基准和代码均已公开。
- 方法: 把音频编码器接到语言模型上；指令式训练；在 BEANS-Zero 上评估。
- 注: 它能分类和描述动物声音，并不能翻译含义。关于治理之争，见 Damianos 2026 和 ESP 2026 年对 XPRIZE 的声明。
- 论文: https://arxiv.org/abs/2411.07186 (ICLR 2025)
- 页面: https://www.earthspecies.org/blog/introducing-naturelm-audio-an-audio-language-foundation-model-for-bioacoustics
- 演示: https://earthspecies.github.io/naturelm-audio-demo/

#### Theater of Thought — Werner Herzog (director); Rafael Yuste (scientific adviser) (2022)
- 类型: 演讲与视频 · 系统: 人类
- 核心想法: 由神经权利运动发起人促成的一次电影人的“大脑之旅”。
- 内容: Werner Herzog 关于神经科学与神经技术的纪录片，由 Rafael Yuste 发起——他主动联系 Herzog 并担任科学顾问。影片基于 2021 年走访美国各地实验室的旅程，访谈了 Richard Axel、Cori Bargmann、Karl Deisseroth、Christof Koch、Joseph LeDoux 等研究者，并权衡脑机接口的医疗前景与伦理风险。
- 方法: 纪录片。
- 注: 评价褒贬不一；影片源于与 Yuste 的神经权利基金会的合作。
- 视频: https://www.youtube.com/watch?v=9P0nHSKwWMU
- 页面: https://neuroscience.caltech.edu/news/herzog

#### Lena — qntm (Sam Hughes) (2021)
- 类型: 书籍与小说 · 系统: 人类, 脑模型
- 核心想法: 一个被上传的心智，一旦成了“标准测试图”，会遭遇什么。
- 内容: 一篇写成维基百科条目形式的短篇小说，讲述 MMAcevedo——“最早可执行的人脑映像”：2031 年为一名神经学毕业生的活体大脑拍下的快照，此后被复制、运行，并作为标准测试映像使用了几十年。小说以干巴巴的参考文献口吻，描写这个仿真体如何被“激励”、被耗尽、被剥削。
- 方法: 以百科条目形式写成的短篇小说。
- 注: 收录于小说集《Valuable Humans in Transit and Other Stories》，另有续篇《Driver》。
- 页面: https://qntm.org/mmacevedo

#### Catching crumbs from the table — Ted Chiang (2000)
- 类型: 书籍与小说 · 系统: 人类
- 核心想法: 当心智以神经传输交换知识，人类的科学就变成了诠释。
- 内容: Nature“Futures”栏目中的一页短篇，以期刊社论的形式写成。经基因改造的“超人类”通过数字神经传输分享科研成果，跟不上的人类科学家转向诠释学：解读翻译过来的论文、逆向工程人工制品、观察无法进入的设施。“面对超人类的科学，人类成了元科学家。”
- 方法: 短篇小说（Nature Futures 栏目）。
- 注: 后以《人类科学的演化》为题收录。图片为作者照片。
- 论文: https://doi.org/10.1038/35014679 (Nature 405, 517) doi:10.1038/35014679

## 神经艺术

用这些技术做出来的艺术，而不只是关于它们的艺术：从 Alvin Lucier 1965 年的 α 波音乐会开始的脑波音乐，由 EEG 驱动的装置与表演，建立在 fMRI 心像解码之上的作品，会画画、会演奏的活体神经元与类器官，把神经网络当作大脑来读取的艺术，被转化为图像的连接组，以及脑机接口使用者自己的创作。

### 脑波音乐与声音

用 EEG 等脑信号演奏的音乐会、作品与乐器，从 Lucier、Rosenboom 到脑机音乐接口。

#### The Encephalophone: A Novel Musical Biofeedback Device using Conscious Control of Electroencephalogram (EEG) — Thomas A. Deuel, Juan Pampin, Jacob Sundstrom, Felix Darvas (2017)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 一件靠调节自己 α 节律来演奏的乐器。
- 内容: 一件不用动手的 EEG 乐器：把视觉皮层后部优势节律或运动皮层 μ 节律的 α 频段（8–12 Hz）功率映射到音阶上，驱动合成钢琴发声。15 位从未用过的受试者都比随机（19.03%）更准地弹中目标音：用视觉皮层信号准确率 67.1%，用 μ 节律 57.1%，且音乐训练年数与视觉皮层控制的准确率相关。
- 方法: 实时计算 PDR 或 μ 节律的 α 功率并转换为音阶；15 位健康新手在 5 分钟试验中弹目标音。
- 注: 由华盛顿大学 DXARTS 与 Swedish Neuroscience Institute 合作开发。2025 年的临床先导研究（Frontiers in Human Neuroscience，doi:10.3389/fnhum.2025.1592640）让中重度获得性运动障碍患者用运动想象控制它：入组 11 人、完成 10 人，三次训练后音高匹配准确率平均提高 15.6 个百分点。另见 2019 年两位四肢瘫痪演奏者参加的音乐会。
- 论文: https://doi.org/10.3389/fnhum.2017.00213 (Frontiers in Human Neuroscience 11:213) doi:10.3389/fnhum.2017.00213
- 页面: https://dxarts.washington.edu/people/thomas-deuel

#### Activating Memory — Eduardo Miranda, Joel Eaton; the Paramusical Ensemble (2015)
- 类型: 表演与音乐会 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 四位无法动弹的患者，各用双眼和大脑指挥弦乐四重奏中的一位演奏者。
- 内容: 为 Paramusical Ensemble 而作：伦敦 Royal Hospital for Neuro-disability 的四位患者（其中有闭锁综合征患者）各自接上脑机音乐接口，与一个弦乐四重奏合作。每位患者面前有四个乐句，注视其中一个旁边闪烁的灯就选中它，系统读取视觉皮层的反应，把这个乐句实时发给四重奏中的一位演奏者；2015 年 7 月 17 日在医院的演出持续约 20 分钟。
- 方法: 头皮 EEG 接口读取视觉皮层对乐句选项旁闪光的反应；每人四个选项，选中的乐句成为弦乐四重奏的现场声部。
- 注: 普利茅斯大学 ICCMR 与该医院（Julian O'Kelly、Sophie Duport）四年合作的成果。入围 2016 年英国作曲家奖（社区或教育项目类）；演出纪录片在 2016 年 Peninsula Arts 当代音乐节首映。视频是 ICCMR 发布的 CMMR 2015 音乐会合集，其中有这部作品的片段。
- 视频: https://vimeo.com/134839600
- 页面: https://www.plymouth.ac.uk/news/researcher-shortlisted-in-2016-british-composer-awards

#### Ringing Minds — David Rosenboom, Tim Mullen, Alexander Khalil (2014)
- 类型: 表演与音乐会 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 四位聆听者的大脑被当作一个来读取，这个集体大脑演奏整个空间。
- 内容: 2014 年 5 月 31 日在加州 La Jolla 的 Mainly Mozart“Mozart and the Mind”音乐节首演，被称为 Rosenboom 自 1995 年以来的第一部脑波作品。四位“主动想象的聆听者”戴着 Tim Mullen 设计的 EEG 头戴设备，他们的信号被当作一个“超脑”来分析：主振荡模式和空间平均的事件相关电位驱动一个声音共振场，另有两位乐手用石琴和电小提琴加入这个反馈回路。
- 方法: 四副 EEG 头戴设备的超扫描；用主振荡模式和平均 ERP 控制共振声场，与两位现场乐手形成闭环。
- 注: 与 UCSD 的 Tim Mullen（计算神经科学）和 Alexander Khalil（民族音乐学与认知科学）合作完成。与“表演与共享的大脑”子领域有交叉。
- 页面: https://davidrosenboom.com/ringing-minds-premier

#### The Space Between Us — Joel Eaton, Weiwei Jin, Eduardo Miranda (2014)
- 类型: 表演与音乐会 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 由歌手和一位听众的情绪状态现场写出来的乐谱。
- 内容: 一部为人声、钢琴与现场电子而作的表演作品，歌手和一位观众都戴着 EEG 电极。系统从两人的 EEG 中估计效价与唤醒度，实时挑选并编排呈现给乐手的乐谱，形成一个意在引导表演者与听者之间情感联系的反馈回路，因此每场演出的编排都不一样。作品在 NIME 2014 上发表，并在柏林第九届跨学科音乐学会议（CIM14）上演出。
- 方法: 两人 EEG（从前额电极的 α、β 频段估计效价与唤醒度）驱动实时选谱，构成情感反馈回路。
- 注: 2015 年的评估论文（Eaton、Williams 与 Miranda，Brain-Computer Interfaces，doi:10.1080/2326263X.2015.1101922）发现，唤醒度指标比效价指标更容易被情绪化的音乐所影响。与“表演与共享的大脑”子领域有交叉。
- 论文: https://zenodo.org/records/1178756 (NIME 2014 (Goldsmiths, London))
- 视频: https://vimeo.com/116013316
- 页面: https://joeleaton.co.uk/projects/the-space-between-us/

#### Eunoia — Lisa Park (2013)
- 类型: 表演与音乐会 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 让心静到水面不再起波纹。
- 内容: 2013 年的表演：Lisa Park 戴着 NeuroSky EEG 头戴设备，定制软件把她的“专注”和“冥想”数值转成声音的音量、音高和声像，通过五只放在盛水铝盘下的扬声器播放，于是她的心理状态变成了看得见的水纹。她的目标是达到完全的静止：听不到声音，水面也不再波动。
- 方法: 消费级 EEG 头戴（NeuroSky）→ Processing 程序 → 声音参数 → 五只扬声器震动铝盘中的水。
- 注: 用的是头戴设备自带的“专注/冥想”指数，而不是原始 EEG 特征。编程与声音设计为 Tony Lim；2014 年有续作 Eunoia II。
- 视频: https://vimeo.com/65175792
- 页面: https://www.thelisapark.com/work/eunoia

#### Brain Pulse Music — Masaki Batoh (2012)
- 类型: 音乐与声音作品 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 一台自制的脑波机器，为 2011 年地震奏响安魂曲。
- 内容: 日本乐队 Ghost 的 Masaki Batoh（马头将器）2012 年 2 月 28 日由 Drag City 发行的专辑（DC471），被描述为献给东日本大地震遇难者的祈祷与安魂曲。其中一部分是 Batoh 用自制 BPM（Brain Pulse Music）机器做的实验，这台机器只有效果器踏板大小，用来监测并与人的脑电输出互动；在“Eye Tracking Test”一曲中，两台机器同时运行，受试者是 Tomoko Hosoi。
- 方法: 一台读取大脑生物电输出并转成声音的自制装置，与日本传统仪式旋律和乐器一起录制。
- 注: 这台机器的信号链只见于唱片公司的介绍文字，没有技术文档。Drag City 也出售过 BPM 机器。
- 页面: https://www.dragcity.com/products/brain-pulse-music

#### Brain-Computer Music Interfacing (BCMI): From Basic Research to the Real World of Special Needs — Eduardo R. Miranda, Wendy L. Magee, John J. Wilson, Joel Eaton, Ramaswamy Palaniappan (2011)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 注视一个闪烁的目标，音乐就随之改变：为无法动弹的人提供的演奏方式。
- 内容: 一套脑机音乐接口的概念验证系统，为伦敦 Royal Hospital for Neuro-disability 一位闭锁综合征患者设计并由她测试。屏幕上的目标以不同频率闪烁（SSVEP），用户注视其中一个就选中相应的音乐动作；她还能通过改变注视的强度来改变 EEG 幅度，从而改变音乐参数。她很快就掌握了这套系统，几乎不需要练习。
- 方法: 基于 SSVEP 的 EEG 接口，闪烁目标对应不同音乐动作；由一位闭锁综合征患者实地测试。
- 注: 只有一名受试者；作者也承认由治疗师放电极、做校准仍然太费时，不便临床使用。这条研究线后来发展为 Activating Memory（2015）。SSVEP 需要能控制注视，因此不适用于完全闭锁的人。
- 论文: https://doi.org/10.1177/1943862111399290 (Music and Medicine 3(3):134–140) doi:10.1177/1943862111399290
- 页面: https://www.plymouth.ac.uk/research/iccmr

#### On Being Invisible — David Rosenboom (1977)
- 类型: 音乐与声音作品 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 音乐倾听大脑如何倾听它，并据此重组自己。
- 内容: 1976–77 年创作，作曲家称之为“为独奏者而作的自组织音乐形式”，配有能提取听觉事件相关电位（ERP）和频谱信息的计算机辅助脑信号分析，以及一套交互式电子音乐系统。表演者大脑对系统发出声音的反应，又反过来决定音乐的结构。1977 年在温哥华 Western Front 的现场录音于 2019 年收入双张黑胶 Brainwave Music（Black Truffle，BT048）。
- 方法: 实时 EEG 分析，提取听觉 ERP 与频谱特征，驱动基于规则的感知模型与结构生成器。
- 注: 配图是作曲家网页上的系统图（输入分析、感知模型、结构生成器）。乐谱收在 Leonardo 专著 Extended Musical Interface with the Human Nervous System 中。
- 页面: https://davidrosenboom.com/compositions-19711980

#### Portable Gold and Philosophers' Stones — David Rosenboom (1972)
- 类型: 音乐与声音作品 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 当几颗大脑恰好同频共振时，音乐就从那里长出来。
- 内容: 一部脑波作品，1972 年有两个版本：为一到两位脑波表演者而作的“(Music with Trills)”和为四人而作的“(Music from Brains in Fours)”，乐谱收在 Rosenboom 的 Biofeedback and the Arts 中。系统在表演者脑波之间检测共振的巧合，把它们送入定制的现场电子电路，由此生长出音乐形式。2015 年 Rosenboom 用 Muse 无线 EEG 头带、电脑音乐软件和键盘做了第三个版本“(Deviant Resonances)”，曾在 Centre Pompidou-Metz、旧金山 Gray Area 等地演出。
- 方法: 提取一到四位表演者 EEG 的频谱成分，用它们之间的巧合控制现场电子电路（1972）或配合 Muse 头带的电脑音乐软件（2015）。
- 注: 视频是作曲家本人上传的 2017 年 CalArts Digital Arts Expo 演出录像。
- 视频: https://vimeo.com/239325478
- 页面: https://davidrosenboom.com/compositions

#### In Tune — Richard Teitelbaum (1968)
- 类型: 表演与音乐会 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 把一个人的大脑接进合成器，再围绕它即兴。
- 内容: 一部“为放大的脑电波、心跳、呼吸与 Moog 合成器”而作的作品，1968 年 12 月 4 日在罗马 St Paul's American Church 首演，1969 年 6 月 25 日在罗马美国学院再演，那一次两位受试者的信号还被用于 Musica Elettronica Viva 的集体即兴。表演者的 α 与 β 波被接入 Moog 合成器，直接改变声音参数，Teitelbaum 则即兴决定更高层的结构；大多数演出中的脑波表演者是 Barbara Mayfield。
- 方法: 把放大后的 EEG（α 与 β 波）、心跳和呼吸作为 Moog 合成器内部的控制信号，作曲家在其上即兴。
- 注: 首演年份各处说法不一：Wikipedia 说是 1967 年底，IRCAM 记为 1968 年创作并首演，本条依 IRCAM。电路图收在 Rosenboom 编的 Biofeedback and the Arts（1976）中。没有找到这部作品的开放许可图片。
- 页面: https://brahms.ircam.fr/en/work/in-tune

#### Music for Solo Performer — Alvin Lucier (1965)
- 类型: 表演与音乐会 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 静坐闭眼，α 波就会去敲鼓。
- 内容: 第一部用放大脑电波演奏的音乐会作品，1965 年 5 月 5 日在 Brandeis 大学 Rose Art Museum 首演，由 John Cage 负责把信号在各件乐器之间调度。电极从静坐的表演者头上拾取 α 波，经放大和 9–15 Hz 带通滤波后送进贴在定音鼓、大鼓、锣、镲等打击乐器上的扬声器，让 α 波的能量把这些乐器震响。
- 方法: 头皮电极、两台 Tektronix 前置放大器和一台 9–15 Hz 带通滤波器（设备由物理学家 Edmond Dewan 提供），驱动放在打击乐器上的扬声器。
- 注: 脑波音乐的开山之作；表演者要做的是“不用力”，因为 α 波在闭眼、放松注意时才出现。配图是 Lucier 2010 年在海牙排练这部作品。
- 页面: https://daily.redbullmusicacademy.com/2017/05/alvin-lucier-music-for-solo-performer/

### 脑数据视觉与装置

由记录到的脑活动生成的图像、雕塑、光与空间。

#### Resonance — Critical Matter Group (Behnaz Farahi), Ruipeng Wang, Yuxiang Cheng, Annie Xing et al. (2026)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 冥想中的心，化作光的涟漪。
- 内容: 一件悬挂在 MIT Thomas Tull 音乐厅约 40 英尺高顶棚下的水装置：冥想者（现场表演中包括一位资深的藏传佛教僧人）的 EEG 由 α 与 θ 频段算出“冥想指数”，调制驱动换能器的声音，使水面起伏，把流动的光纹投到地面。作品获 ACM SIGGRAPH 2026 最佳艺术论文奖。
- 方法: 原始 EEG 计算为归一化的 α/θ 冥想指数，经 OSC 送入 TouchDesigner，调制驱动水面换能器的音频；EEG 硬件合作方为 BrainCo。
- 注: 项目页没有写装置的具体日期；年份依据其 2026 年的图片与 SIGGRAPH 2026 奖项。
- 视频: https://www.youtube.com/watch?v=z7zeaNviG6U
- 页面: https://www.media.mit.edu/projects/resonance_criticalmattergroup/overview/

#### Brainstorms: A Great Gig in the Sky — Pollen Music Group (JJ Wiesler), Gala Wright; Imogen Heap (2024)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 125 个人的大脑所听到的一张专辑。
- 内容: 2024 年在伦敦 Frameless 推出的沉浸式展览，素材是 125 位志愿者戴 Emotiv 头戴设备聆听 Pink Floyd《The Great Gig in the Sky》时记录的 EEG；这些脑活动在四个展厅中驱动 Unreal 引擎生成的极光、太阳耀斑和一座“个人云朵”画廊，观众还可以付费，事后拿到自己的脑波摘要。
- 方法: 预先录制、与音轨同步的消费级 EEG，映射为实时游戏引擎画面。
- 注: 商业沉浸式展览；数字来自媒体报道（TechCrunch），并非论文。
- 页面: https://www.brainstorms.uk/

#### Melting Memories — Refik Anadol Studio; scientific support Adam Gazzaley / UCSF Neuroscape (2018)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 一段记忆在被回想时的样子。
- 内容: 一组数据绘画、增强数据雕塑与光投影，素材是参与者专注回忆特定长期记忆时、用 32 通道 Enobio 头戴设备记录的 EEG；选取十二个电极的 θ（3–7 Hz）与 β（13–17 Hz）频段，生成为 5 × 6 米 LED 墙与 4K 屏上的程序化形态。2018 年 2 月 7 日至 3 月 17 日在伊斯坦布尔 Pilevneli 画廊展出，科学支持来自 UCSF Adam Gazzaley 的 Neuroscape 实验室。
- 方法: 12 个通道去伪迹后的 EEG，取 θ 与 β 频段，驱动实时图形中的程序噪声场。
- 注: Anadol 基于脑数据的作品；他纯 AI 的作品（如 Unsupervised）收在“作为大脑的神经网络”子领域。
- 视频: https://vimeo.com/264369157
- 页面: https://refikanadol.com/works/melting-memories/

#### Mind in the Machine: Psyche in the Age of Mechanical Production — Ani Liu (2017)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 一块布，记下了织它的人的压力。
- 内容: Ani Liu 在中国一家工厂工作了一个月，记录下一位制衣工人一整个工作日的 EEG；定制的编织软件把数据转成织物的张力——越平静针脚越松，越焦虑针脚越紧，布面随工人的压力起伏。作品于 2017 年 6–8 月在 MIT Media Lab 完成，曾在皇后美术馆、深圳设计互联等地展出。
- 方法: 一整天的 EEG 记录经定制编织软件映射为针织张力。
- 页面: https://ani-liu.com/mind-in-machine

#### Brain Factory Prototype — Maurice Benayoun, Tobias Klein (2016)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 一座工厂：思考是劳动，念头被做成物件。
- 内容: 观众戴上 EEG 头戴设备，去想一个抽象概念，比如“爱”或“自由”，脑活动随即塑造出一个三维形体，再被 3D 打印成实物，艺术家称之为“物化”（reification）。Maurice Benayoun 与 Tobias Klein 的这一原型在 2016 年法国昂吉安莱班的 Bains Numériques 展出，此后在香港（Microwave 2018）及后续作品中延续。
- 方法: EEG 脑机交互驱动粒子系统生成形体，再输出到 3D 打印。
- 页面: https://benayoun.com/moben/?p=15648

#### The Octave of Visible Light: A Meditation Nightclub — Lia Chavez (2015)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 一家夜店，灯光秀就是你的冥想。
- 内容: 2015 年 1 月 7 日至 2 月 8 日，Lia Chavez 与 Art Production Fund 在拉斯维加斯 The Cosmopolitan 酒店的 P3Studio 推出此作：每次最多十位来宾戴上 EEG 头戴设备，由艺术家带领做一段短冥想；设备通过蓝牙发出随佩戴者脑波变化的信号，决定房间的色彩与声音——冥想越深，越能穿越整段光谱。
- 方法: EEG 头戴设备把定制编码的信号传给声光系统；神经科学顾问为 Joydeep Bhattacharya 与 Caroline Di Bernardi Luft。
- 页面: https://artproductionfund.org/projects/lia-chavez-p3studio

#### Brainlight — Laura Jade, Peter Simpson-Young, Sam Gentle, Sami Sabik (2015)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 看着自己的念头点亮一颗玻璃大脑。
- 内容: 一件用激光切割、雕刻的亚克力制成的大脑形雕塑，内部光线随戴着无线 Emotiv EPOC 头戴设备的观众的实时 EEG 而变化，把放松、专注、兴奋等状态显示为流动的光。Laura Jade 将其作为悉尼科技大学照明设计硕士项目，与神经科学家 Peter Simpson-Young 合作，于 2015 年在 Culture at Work 艺术与科学驻留项目中首展。
- 方法: 无线 EEG 头戴设备的信号实时映射到雕刻亚克力大脑内部的 LED 灯光。
- 视频: https://www.youtube.com/watch?v=ZQmA5X47ewU
- 页面: https://laurajade.com.au/interactive-brain-light-research-project/

#### Mind Art — Jody Xiong (2014)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 不用手，只用意念，泼出一幅画。
- 内容: 上海艺术家 Jody Xiong（熊超）请 16 位残障人士各自选一种颜料装进气球，并戴上 NeuroSky EEG 头戴设备；当脑信号越过阈值，处理单元便引爆微型雷管，气球炸开，颜料溅到四周的画布上。作品于 2014 年与 Winsor & Newton 合作完成，画作拍卖所得捐给残障公益。
- 方法: 单通道消费级 EEG 设定阈值，触发装满颜料的气球上的雷管。
- 注: 这是一个品牌委托项目（Winsor & Newton）；各来源报道的募款金额不一，这里不写。
- 视频: https://www.youtube.com/watch?v=SVKr8CpBGcg
- 页面: https://www.vice.com/en/article/this-art-project-lets-anyone-paint-with-brainwaves

#### NeuroKnitting — Varvara Guljajeva, Mar Canet, Sebastian Mealla (2013)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 把一段音乐如何打动你，织成一件可以穿的记录。
- 内容: 用脑活动织成的围巾：佩戴者戴着 14 通道 EEG 头戴设备，聆听约十分钟的巴赫《哥德堡变奏曲》（咏叹调与前七个变奏）；每秒采样一次的放松、兴奋与认知负荷被转成双色图案，再由艺术家自制的开源编织机 Knitic 一针一针织出来。
- 方法: 从 EEG 导出的情绪指标降采样为每秒一个值，映射到开源硬件编织机的针脚上。
- 注: 2023 年的后续作品 Interactive NeuroKnitting 直接用 EEG 驱动圆形编织机。
- 视频: https://vimeo.com/67714066
- 页面: https://var-mar.info/neuroknitting/

#### The Ascent — Yehuda Duenyas (xxxy), Michael Todd (2011)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 心静下来，人就会升起来。
- 内容: 2011 年 5 月 12 日在伦斯勒理工学院 EMPAC 展出的装置兼“乘坐体验”：参与者吊在剧场飞行吊索上并戴着 EEG 头戴设备，当测得的 α/θ 活动降到阈值以下（闭眼、缓慢呼吸）时，吊索把人升上空中，周围的灯光、声音与影像随之变化。
- 方法: 消费级 EEG 头戴设备通过自写的 C 程序连接剧场飞行吊索与舞台控制系统。
- 视频: https://vimeo.com/21252134
- 页面: https://news.rpi.edu/luwakkey/2866

#### Wave UFO — Mariko Mori (2003)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 三个心智同处一舱，只有彼此合拍时那一圈光才会出现。
- 内容: 一个水滴形的舱体，每次容纳三位观众：每人戴上脑波传感器，他们的 α、β、θ 波驱动投在穹顶上的彩色光球；当三人进入同一节律时，会亮起一圈“相干球”。Public Art Fund 于 2003 年 5 月 10 日至 7 月 31 日在纽约麦迪逊大道 590 号的玻璃中庭展出此作。
- 方法: 脑波接口驱动玻璃钢“视觉穹顶”内的实时计算机图形。
- 注: 各来源对各频段对应的颜色说法不一，这里不写。
- 页面: https://www.publicartfund.org/exhibitions/view/wave-ufo/

#### BrainWave Drawings — Nina Sobell, with Mike Trivich (1973)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 两个人用脑波共同画出一幅图，并亲眼看着它出现。
- 内容: Nina Sobell 从 1973 年开始创作《BrainWave Drawings》：两位参与者同时接上 EEG，在显示自己面孔的闭路电视画面上观看彼此的脑波图形是否趋于一致，同时尝试不用语言交流。作品与系统工程师 Mike Trivich 合作完成，延续了十年；1978 年的录像《Electro Encephalographic Interactive Video Brainwave Drawings》收藏于 ZKM，后来的版本搬到了互联网上（2004 年，伦敦 ICA）。
- 方法: 双人 EEG 与参与者的闭路电视画面实时叠合，形成即兴的反馈回路。
- 注: 今天各种“双脑同步”装置（如 Mutual Wave Machine）的早期先声。不同来源对最初实验室装置的细节说法不一，这里只写共同确认的事实。
- 页面: https://leonardo.info/led/22339

### 被解码的心智与梦境图像

建立在 fMRI 或 EEG 对所见、所想、所梦之重建上的作品。

#### Annlee – UUmwelt — Pierre Huyghe, with Kamitani Lab (Kyoto University / ATR) (2024)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 一个空洞的角色，从别人被解码的想象中得到一张脸。
- 内容: 当一个人想象 Annlee（Huyghe 自 2000 年《No Ghost Just a Shell》起使用的虚构动漫角色）时，经脑解码得到的心像。作品年代标为 2018–2024，材料列为实时生成的深度图像重建、人脸识别、传感器与脑波声音；曾在威尼斯 Punta della Dogana 的《Liminal》（2024 年 3 月 17 日至 11 月 24 日）和纽约 Marian Goodman 画廊的《In Imaginal》（2025 年 5 月 6 日至 6 月 21 日）展出。
- 方法: 对一个人想象 Annlee 时的脑活动做深度图像重建，并实时再生成，受传感器和观众在场情况的调制。
- 注: 画廊文字把来源称为脑机接口；Pinault Collection 的图注把深度图像重建归功于 Kamitani Lab。
- 页面: https://www.mariangoodman.com/exhibitions/606-pierre-huyghe-in-imaginal/

#### IMAGINE — Obvious (Hugo Caselles-Dupré et al.), with Alizée Lopez-Persem, Paris Brain Institute (2024)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 神经超现实主义：用想象解码器取代自动书写。
- 内容: 一组超现实主义版画，来自 Obvious 成员想象画作时的 fMRI 记录。每位成员在巴黎脑研究所的扫描仪里待了 8–10 小时：先观看 1000 多幅超现实肖像和风景，再回忆短暂呈现的图像，最后根据自动书写得到的诗句完全凭想象构思一幅画；他们的 Mind-to-Image 模型把想象阶段的脑数据转成图像，用深黑油墨印在纹理纸上，2024 年秋在巴黎 Galerie Danysz 展出。
- 方法: 对每位艺术家分阶段采集 fMRI（观看、回忆）学习脑到图像的映射，再用团队的 Mind-to-Image 流程应用到纯想象上。
- 注: Obvious 称模型使用了六小时的扫描数据；重建效果没有经过独立评估。
- 页面: https://www.obvious-art.com/serie/physical/imagine-

#### Mind's Eye — Pierre Huyghe, with Kamitani Lab (Kyoto University / ATR) (2021)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 被解码的心像变成一件实物，再由微生物不断改写。
- 内容: 一组三件雕塑，把深度图像重建“物质化”：来自《UUmwelt》（2018）和《Annlee – UUmwelt》（2018–24）、从一个人脑中提取的心像，被做成合成物与生物物质的聚合体。Kamitani Lab 列出的材料为糖、树脂、不锈钢及微生物；该系列曾在 Hauser & Wirth 香港（2022）和纽约 Marian Goodman 画廊（2025）展出。
- 方法: 由 fMRI 深度图像重建得到的三维形体，用糖、树脂和钢制成，并植入微生物。
- 页面: https://kamitani-lab.ist.i.kyoto-u.ac.jp/art/2022-huyghe-minds-eye/

#### Bright Green Field — Squid; artwork with Kamitani Lab (2021)
- 类型: 音乐与声音作品 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 专辑封面取自听众大脑在听这张专辑时“看到”的东西。
- 内容: Brighton 乐队 Squid 的首张专辑（Warp Records，2021 年 5 月 7 日），封面和内页使用了 Kamitani Lab 用深度图像重建生成的脑扫描图像。乐队把与专辑中某些段落相关的图片（高楼、燃烧的汽车、Louis Theroux 的照片）寄给 Yukiyasu Kamitani，他在给受试者看这些图片的同时播放音乐片段；返回的重建图像成了封面元素，比如封面上的草地。
- 方法: 受试者在 fMRI 中观看乐队挑选的图片并同时听音乐，从其脑活动得到的深度图像重建被用在专辑设计里。
- 注: 制作过程的细节来自乐队访谈（DIY Magazine）和实验室自己的页面。
- 视频: https://www.youtube.com/watch?v=NKqlwUOwF88
- 页面: https://kamitani-lab.ist.i.kyoto-u.ac.jp/art/2021-squid-bright-green-field/

#### morphecore — Daito Manabe, with Kamitani Lab (2020)
- 类型: 表演与音乐会 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 围绕从大脑解码出的图像而构成的讲座、舞蹈与音乐会。
- 内容: 2020 年 10 月 29 日在巴塞罗那 Sónar+D CCCB 演出的视听表演。Kamitani Lab 形容它介于视听表演、舞蹈与讲座之间，并融入了脑解码图像；实验室把它列为自己的艺术合作之一。
- 方法: 现场视听演出，把 Manabe 的音乐与影像和 Kamitani Lab 的脑解码图像结合。
- 注: 目前只有实验室的简短说明，具体用了哪种解码流程没有公开。
- 视频: https://www.youtube.com/watch?v=AN3CM7WBmBA
- 页面: https://kamitani-lab.ist.i.kyoto-u.ac.jp/art/2020-manabe-morphecore/

#### Of Ideal — Pierre Huyghe, with Kamitani Lab (Kyoto University / ATR) (2019)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 把解码出的心像当作原材料：由无人挑选的图像拼成的嵌合体。
- 内容: 属于 Huyghe 用 AI 呈现人类想象的系列：受试者在 fMRI 扫描中想象生物、史前工具、机器代码和艺术品等事物，深度神经网络再尝试重建这些“心像”。这件持续进行中（2019 年至今）的装置展示一串不断变化、只能部分辨认的深度图像重建与实时生成的重建图像，并结合人脸识别、屏幕、传感器和声音。
- 方法: 从想象内容的 fMRI 数据做深度图像重建，再加上由人脸识别与传感器驱动的实时生成重建。
- 页面: https://www.estherschipper.com/artists/41-pierre-huyghe/works/25655/

#### UUmwelt — Pierre Huyghe, with Kamitani Lab (Kyoto University / ATR) (2018)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 机器为看见一个人的念头所做的数千次失败尝试，被放进一个活的生态系统里展示。
- 内容: Huyghe 先挑选了一组图像和文字描述交给一个人；此人在脑中重现这些画面时，fMRI 扫描仪记录其脑活动，再由深度神经网络尝试重建这些图像，并从自己的图库中拼贴元素。数千次重建尝试在 Serpentine Gallery（2018 年 10 月 3 日至 2019 年 2 月 10 日）的大型 LED 屏上连续播放，节奏受光线、温度、湿度、昆虫和观众等传感器调制；中央展厅里还生活着一群苍蝇。
- 方法: 记录一个人想象指定图像时的 fMRI 数据，经 Kamitani Lab 的深度图像重建解码后，在受传感器驱动的 LED 屏上播放。
- 注: 这些重建图像是实验室研究方法用在想象图像上的结果，因此粗糙、只能部分辨认；MoMA 把这件作品标注为 2018 年至今持续进行。
- 视频: https://www.youtube.com/watch?v=enx-vyWn7UU
- 页面: https://www.serpentinegalleries.org/whats-on/pierre-huyghe-uumwelt/

#### dissonant imaginary — Daito Manabe + Kamitani Lab, Kyoto University and ATR (2018)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 看大脑在只听声音时“看见”了什么。
- 内容: 一件视听装置（16 段、每段一分钟），把人们听声音时视觉皮层和联合皮层脑活动的变化，以图像重建的过程可视化。作品源自 Manabe 自 2014 年起与 Kamitani 的脑解码合作，2018 年 11 月 16 日至 2019 年 1 月 14 日在霧島アートの森首展，之后巡展至 Sónar Barcelona、MUTEK、蓬皮杜中心的《Neurons: Simulated Intelligence》（2020）和东京都现代美术馆（2021）。
- 方法: 记录受试者听声音时的 fMRI，用 Kamitani Lab 的深度网络重建解码成图像，再配上 Manabe 的视听编排。
- 页面: https://rhizomatiks.com/work/dissonant-imaginary/

#### 夢 (Yume) — Maison book girl; dir. suzzken; tech. dir. 浦川通 (Qosmo / Dentsu Lab Tokyo); with Kamitani Lab (2018)
- 类型: 影片与影像 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 一支关于梦的流行音乐 MV，画面由从大脑解码出的图像构成。
- 内容: Maison book girl 第二张专辑《yume》中歌曲《夢》的 MV，画面是用 Kamitani Lab（京都大学与 ATR）的神经解码数据生成的梦境可视化图像。作曲サクライケンタ，导演 suzzken，技术指导为 Qosmo / Dentsu Lab Tokyo 的浦川通。
- 方法: 把 Kamitani Lab 神经解码数据生成的图像序列剪辑成 MV。
- 视频: https://www.youtube.com/watch?v=DwcKed26KQ8
- 页面: https://kamitani-lab.ist.i.kyoto-u.ac.jp/art/2018-maison-book-girl-yume/

### 表演与共享的大脑

表演者与观众接上设备的现场作品，从相互凝视到脑歌剧与同步的人群。

#### Delta-band audience brain synchrony tracks engagement with live and recorded dance — Laura A. Rai, Haeeun Lee, Emma Becke, Carlos Trenado et al. (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类
- 核心想法: “现场感”是社会性的：一起在场观看时，观众的大脑最同步。
- 内容: NEUROLIVE 项目在舞蹈双人作品《Detective Work》（编舞 Seke Chimutengwende，与 Stephanie McMann 合作）的三场现场演出中，每场给最多 23 位观众戴上移动式湿电极 EEG，共 59 人。观众之间的 δ 频段（1–4 Hz）脑间同步在舞者与观众直接互动时最高；在影院里一起看录像时仍然存在，独自在实验室看时则减弱。
- 方法: 在剧场里对观众做移动 EEG 超扫描，分析动态脑间同步，并与影院和实验室放映对比。
- 论文: https://doi.org/10.1016/j.isci.2025.112922 (iScience 28(7):112922) doi:10.1016/j.isci.2025.112922
- 页面: https://www.gold.ac.uk/news/2025/neurolive-study/

#### Meeting of the Minds — Musiqa, NobleMotion Dance, Jose Luis Contreras-Vidal (UH BRAIN Center) (2024)
- 类型: 表演与音乐会 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 在舞台上看舞者们的大脑踩上同一个节拍。
- 内容: 2024 年 1 月 19–20 日在休斯敦 MATCH 首演的舞蹈与音乐作品：NobleMotion 的舞者戴着 EEG 帽，演绎 Musiqa 作曲家的新作，休斯敦大学 BRAIN 中心把他们的脑活动（包括脑间同步）投影到屏幕上给观众看。此前该团队 2022 年的 LiveWire 也曾在 Wolf Trap 重演。
- 方法: 舞者佩戴移动 EEG 帽，数据传到投影界面，显示脑间同步。
- 页面: https://www.uh.edu/news-events/stories/2024/january/01172024-contreras-vidal-meeting-minds-dance-match.php

#### The Bloom (绽放) — Jody Xiong (creative director), Zhang Yimou (chief director); brainwave technology: Shiyou Technology (2022)
- 类型: 表演与音乐会 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 把用意念触发的绘画，搬上体育场和全球直播。
- 内容: 2022 年 3 月 4 日北京冬残奥会开幕式（鸟巢）上的一段表演：12 位残障人士戴着脑电设备，围站在直径 8 米的圆形画布旁，他们的信号引爆装满颜料的气球，溅出的颜色拼成一张笑脸。Jody Xiong（熊超）与张艺谋团队一起，把他 2014 年的《Mind Art》改编为开幕式节目。
- 方法: 可穿戴脑电设备设定阈值，触发围绕同一画布的颜料气球雷管。
- 注: 视频由 YouTube 频道“xiongchao7312”上传，应为艺术家本人（熊超）；来源中没有说明所用设备与信号处理方式。
- 视频: https://www.youtube.com/watch?v=6YyTBTF8fXM
- 页面: https://www.designboom.com/art/jody-xiong-the-bloom-installation-05-29-2022/

#### Dreamachine — Collective Act (Jennifer Crook), Assemble, Jon Hopkins; science lead Anil Seth (University of Sussex) (2022)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 以闪光为笔，在每位观众自己的视觉皮层里作画。
- 内容: 一场集体体验：观众闭眼躺下，在闪烁的白光与 Jon Hopkins 的 360 度声音中，看到由自己大脑生成的鲜艳图案与色彩。作品源自 Brion Gysin 1959 年的闪光装置，2022 年作为 UNBOXED 项目在伦敦、卡迪夫、贝尔法斯特与爱丁堡巡演；萨塞克斯大学的神经科学家借此研究闪光是否给脑活动强加节律，并由此发起了 Perception Census。
- 方法: 透过闭合眼睑的节律性频闪刺激加空间声音；通过问卷、绘画与软件收集观众报告。
- 注: 这是刺激而非记录：演出中并不测量大脑。闪光可能诱发光敏性癫痫。
- 页面: https://dreamachine.world/

#### AIBO: An Emotionally Intelligent Artificial Intelligence Brainwave Opera — Ellen Pearlman, Aleksander Väljamäe, Taavet Jansen, Hans-Gunther Lock, Sniedze Strauta et al. (2020)
- 类型: 表演与音乐会 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 一位接上脑电的歌者与一个带偏见的 AI 之间的爱情故事。
- 内容: 一部人类角色 Eva 与 AI 角色 AIBO 之间的脑波歌剧，2020 年 2 月 21 日在塔林爱沙尼亚音乐学院的黑匣子剧场首演：表演者 Sniedze Strauta 戴着 Emotiv EPOC+ 头戴设备，连着一件“光之身”紧身衣，把她的情绪显示为颜色，她的脑波还触发带有情绪主题的影像与声音。作品通过欧盟 VERTIGO STARTS 驻留项目，与塔林大学 HCI 团队合作完成。
- 方法: EEG 情绪指标驱动可穿戴光衣与媒体库，并与云端对话式 AI 角色同台。
- 视频: https://www.youtube.com/watch?v=18tqDS0VelM
- 页面: https://www.aiartonline.com/art-2020/ellen-pearlman/

#### Noor: A Brain Opera — Ellen Pearlman (2016)
- 类型: 表演与音乐会 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 一部由演员情绪指挥的歌剧，关于监控的边界。
- 内容: 一部 360 度沉浸式“脑歌剧”，在 2016 年香港 ISEA（邵逸夫创意媒体中心）首演：戴着无线 Emotiv EEG 头戴设备的表演者在观众中走动，她的放松、投入、兴趣与压力四种状态分别在四块屏幕上调出影像、声音与念白库，第五块屏幕实时显示她的脑波。故事取材于二战无线电报务员 Noor Inayat Khan，追问意识中是否存在监控无法抵达之处。
- 方法: 消费级 EEG 情绪指标经 Max/MSP 触发五块屏幕上的媒体库。
- 注: 情绪标签来自头戴设备厂商的专有指标，并非经过验证的测量。
- 页面: https://www.isea-symposium-archives.org/art-events/noor-a-brain-opera-by-ellen-pearlman/

#### Enheduanna – A Manifesto of Falling — Polina Zioga, Anastasia Katsinavaki, Minas Borboudakis (GSA Digital Design Studio) (2015)
- 类型: 表演与音乐会 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 观众的大脑参与剪辑舞台上的影像。
- 内容: 号称首部“现场脑机电影”表演，2015 年 7 月 30–31 日在格拉斯哥 CCA 首演：一位演员与两位观众的实时脑活动经 MyndPlay 干电极头戴设备读入被动式多脑 BCI，控制现场影像投影与舞台氛围。作品取材于阿卡德女祭司兼诗人 Enheduanna；2018 年发表于 Frontiers in Neuroscience 的研究记录了三场演出中的七位参与者。
- 方法: 被动式多脑 EEG BCI（前额双传感器头戴设备、OpenViBE、Max/MSP/Jitter）驱动现场声画投影。
- 论文: https://doi.org/10.3389/fnins.2018.00191 (Frontiers in Neuroscience 12:191 (2018)) doi:10.3389/fnins.2018.00191
- 视频: https://vimeo.com/134936018
- 页面: https://vimeo.com/134936018

#### Mutual Wave Machine — Suzanne Dikker, Matthias Oostrik, Peter Burr, Diederik Schoorl et al. (2013)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 一台告诉两个人何时“频率对上了”的机器。
- 内容: 两位观众戴着 EEG 头戴设备，面对面坐进一个贝壳形的舱体，在约十分钟里看到、听到两人脑信号相关性的声光呈现：越同步，光越亮。作品从 2013 年海牙 TodaysArt 一路巡展到 2019 年马德里 Espacio Telefónica，共 14 个场地、近 5,000 名参与者，数据同时作为一项众包式超扫描实验来分析。
- 方法: 两台 14 通道 Emotiv EPOC 头戴设备；以实时 EEG 相关作为神经反馈；离线用 MATLAB/FieldTrip 分析。
- 注: 艺术家强调，EEG 相关只是“同步”的近似指标，并不说明涉及哪些脑区。
- 视频: https://www.youtube.com/watch?v=nmMy42SuBns
- 页面: https://www.suzannedikker.net/mutualwavemachine

#### My Virtual Dream — Baycrest / Rotman Research Institute and University of Toronto; paper: Natasha Kovacevic, Petra Ritter, William Tays, Sylvain Moreno, Anthony Randal McIntosh (2013)
- 类型: 表演与音乐会 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 一场通宵艺术派对，同时也是一项 500 人的脑科学实验。
- 内容: 2013 年 10 月 5 日多伦多“不眠夜”（Nuit Blanche）上的一座 18 米网格穹顶：在观众面前，每批 20 人戴上 Muse EEG 头戴设备，玩一个集体神经反馈游戏，通过放松与专注来操控影像动画和声景，现场还有乐手伴奏。一夜之间有 577 人参与；PLOS ONE 论文分析了其中 523 人的数据，报告 α 与 β 功率在约一分钟内就出现与学习相关的变化。
- 方法: 20 台 Muse 原型头戴设备（分析两个前额通道），群体 α/β 神经反馈驱动穹顶投影。
- 论文: https://doi.org/10.1371/journal.pone.0130129 (PLOS ONE (2015)) doi:10.1371/journal.pone.0130129
- 页面: https://pmc.ncbi.nlm.nih.gov/articles/PMC4496007/

#### Measuring the Magic of Mutual Gaze — Marina Abramović, Suzanne Dikker, Matthias Oostrik, and participants of the Watermill Art & Science workshop (2011)
- 类型: 表演与音乐会 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 四目相对，会让两颗大脑一起律动吗？
- 内容: 把 Abramović 的《The Artist is Present》改编成一场艺术与科学实验：两位志愿者面对面静坐，同时戴着 EEG 头戴设备，两人脑波之间的同步程度以光的动画实时显示在他们上方。作品源于 2011 年 Watermill Art & Science 工作坊，同年在莫斯科 Garage 当代文化中心展出。
- 方法: 双人消费级 EEG，实时计算脑间相关并渲染成光。
- 注: Dikker 与 Oostrik 系列作品（Mutual Wave Machine、Compatibility Racer、课堂超扫描）的起点。
- 视频: https://www.youtube.com/watch?v=Ut9oPo8sLJw
- 页面: https://www.sciencefriday.com/segments/marina-abramovic-experimenting-on-consciousness-through-art

### 作为艺术家的活体神经元

半活体艺术：会画画、演奏或聆听的培养神经元与类器官。

#### Revivification — Guy Ben-Ary, Nathan Thompson, Stuart Hodgetts, Matt Gingold, in collaboration with Alvin Lucier (2025)
- 类型: 艺术作品与装置 · 方式: 离体 · 系统: 类器官, 人类
- 核心想法: 一位作曲家在去世后，借由用他自己细胞长出的脑组织继续作曲。
- 内容: 已故作曲家 Alvin Lucier（1931–2021）的血细胞在哈佛医学院被重编程为干细胞，再培育成大脑类器官，养在展厅中央的培养箱里，驱动墙上 20 块弧形黄铜板，在整个展期内实时作曲。麦克风采集展厅里的声音并反馈给类器官；作品 2025 年在西澳大利亚美术馆首展，2026 年 8 月巡展到墨尔本 Now or Never 艺术节。
- 方法: iPSC 来源的大脑类器官生长在 64 电极悬浮网状 MEA 上，自研的实时电生理软件驱动换能器并读取麦克风信号。
- 注: 创作者和美术馆称之为“历史性的第一次”；所谓类器官的创造力是艺术上的表述，而非测量结果。
- 视频: https://www.youtube.com/watch?v=ysGUO5vsRJE
- 页面: https://guybenary.com/projects/revivification.html

#### Cellular Ears — Daito Manabe, SoftBank Research Institute of Advanced Technology, Ikeuchi Lab (University of Tokyo) (2025)
- 类型: 艺术作品与装置 · 方式: 离体 · 系统: 类器官, 人类
- 核心想法: 给一盘迷你大脑放音乐，听它们怎样回应。
- 内容: 展览《Brain Processing Unit》（东京惠比寿 fil，2025 年 2 月 1–9 日）的三件作品之一，由真鍋大度与软银先端技术研究所、东京大学池内与志穂研究室自 2022 年起合作完成。作品把音乐作为刺激输入 iPS 细胞来源的大脑类器官，分析其反应，以探索音乐识别的基本机制；同展的其他作品用类器官回路控制机器人，并探索节奏。
- 方法: 用由音乐转换来的刺激模式刺激大脑类器官，分析记录到的活动，并以装置形式呈现。
- 注: 这是企业研发项目（软银“Brain Processing Unit”）的一部分；具体刺激方法只有简短说明。
- 视频: https://www.youtube.com/watch?v=FTxXHvZRLHM
- 页面: https://www.softbank.jp/en/corp/technology/research/bpu/

#### Simulacra Naturae: Generative Ecosystem driven by Agent-Based Simulations and Brain Organoid Collective Intelligence — Nefeli Manoudaki, Mert Toka, Iason Paterakis, Diarmid Flatley (2025)
- 类型: 艺术作品与装置 · 方式: 离体 · 系统: 类器官
- 核心想法: 把类器官活动当作生态系统的共同创作者，而不是操纵杆。
- 内容: 来自 UC Santa Barbara 的数据驱动装置，把预先录制的大脑类器官神经活动转化为由生成影像、空间声音、活体植物和嵌有电磁铁的陶土构件组成的多感官环境。作品并不把生物信号当作直接控制输入，而是让类器官活动调节仿照白蚁群和黏菌的智能体行为；它延续了作者此前的《Organoid Protonoesis》，入选 IEEE VISAP 2025。
- 方法: 录制的类器官放电活动调节基于智能体的模拟，再驱动影像、声音和陶土电磁铁构件。
- 注: 出于伦理与实际操作原因，使用的是预先录制的类器官数据；实时连接留待以后。
- 论文: https://arxiv.org/abs/2509.02924 (arXiv preprint (to be published in IEEE VISAP 2025))
- 页面: https://arxiv.org/abs/2509.02924

#### Music for Surrogate Performer — Guy Ben-Ary, Nathan Thompson, Darren Moore, Andrew Fitch, Stuart Hodgetts (2023)
- 类型: 表演与音乐会 · 方式: 离体 · 系统: 培养神经元, 人类
- 核心想法: Lucier 1965 年的脑波作品，在他身后由他自己的神经元来演奏。
- 内容: 受 2023 年威尼斯双年展音乐单元委托：用 Alvin Lucier 于 2020 年捐献的血液培育出的活体神经网络去敲击打击乐器，致敬他 1965 年的《Music for Solo Performer》（当年由他被放大的 α 波驱动共鸣打击乐器）。Lucier 在 2021 年 12 月去世前认可了这个项目；之后在里斯本 Ectopia（2024）和萨格勒布 KONTEJNER（2025）展演。
- 方法: 由 Lucier 血细胞来源的神经网络培养在电极培养皿上，其非周期性活动像原作装置那样触发打击乐器。
- 视频: https://www.youtube.com/watch?v=O2sWa23PyTU
- 页面: https://guybenary.com/projects/music-for-surrogate-performer.html

#### cellF — Guy Ben-Ary, Nathan Thompson, Darren Moore, Andrew Fitch, Stuart Hodgetts, Michael Edel, Douglas Bakkum (2015)
- 类型: 表演与音乐会 · 方式: 离体 · 系统: 培养神经元, 人类
- 核心想法: 一幅自画像：培养皿里的摇滚明星。
- 内容: 被称为世界上第一台“神经合成器”：用艺术家本人皮肤细胞（经 iPS 细胞）培育出的神经网络在培养皿中生长，不经过电脑，实时控制一组定制的模拟模块合成器。2015 年 10 月 4 日在珀斯首演时，鼓手 Darren Moore 的声音被转成电刺激输入神经元，神经元再通过合成器回应；之后在 MONA、柏林 CTM/HKW 和 Ars Electronica（2017 年荣誉提名）等地演出，巡演持续到 2025 年。
- 方法: 艺术家本人的 iPS 来源神经元培养在 MEA 上，经全模拟神经接口连接模块合成器；现场乐手的声音转为刺激信号。
- 视频: https://www.youtube.com/watch?v=8yGsmU4hryg
- 页面: https://guybenary.com/projects/cellf.html

#### In Potēntia — Guy Ben-Ary, Kirsten Hudson, Stuart Hodgetts, Mark Lawson (2012)
- 类型: 艺术作品与装置 · 方式: 离体 · 系统: 培养神经元, 人类
- 核心想法: 用包皮长出的大脑：不算死，也不算完全活着。
- 内容: 把网上购买的人类包皮细胞用 iPS 技术重编程为干细胞，再分化为神经元，在一个特制的雕塑式培养箱中长成能工作的神经网络；箱内有自制生物反应器和多电极阵列，把神经网络的电活动转成声景。作品曾在马里博尔 Kibla（2012）、悉尼 Powerhouse 博物馆的 ISEA、哥本哈根 PB43（2014）和格但斯克 Łaźnia（2015）展出，质疑以意识作为“人格”的标准。
- 方法: 把皮肤细胞经 iPS 重编程为神经元，培养在 MEA 上，在展厅的培养箱里把信号转成声音。
- 视频: https://www.youtube.com/watch?v=99S6TEDT0w8
- 页面: https://guybenary.com/projects/in-potentia.html

#### Silent Barrage — Guy Ben-Ary, Phil Gamblen, Peter Gee, Riley Zeller-Townson, Steve Potter (2009)
- 类型: 艺术作品与装置 · 方式: 离体 · 系统: 培养神经元, 机器人与身体
- 核心想法: 走进一盘神经元被放大成的房间，并试着让它安静下来。
- 内容: 一件建筑尺度的装置：一排会发出噪音的杆状机器人，每根杆代表培养皿中的一块区域，随那里的神经活动强弱上下移动，并在杆上留下痕迹。观众在空间中的移动被反馈为对神经元的刺激，试图让其类似癫痫的爆发（“barrage”）平静下来。作品获 2009 年 Ars Electronica 荣誉提名和 2010 年 VIDA 12.0 一等奖，曾在纽约 Exit Art（2009）、都柏林 Science Gallery（2010）和中国美术馆（2011）展出。
- 方法: MEA 记录培养神经元的活动来驱动杆状机器人；追踪到的观众移动再以电刺激形式返回给神经元。
- 注: 艺术家网站把作品年代标为 2007 年至今；首次展出在 2009 年。
- 视频: https://www.youtube.com/watch?v=aaIJoXlXHZM
- 页面: https://guybenary.com/projects/silent-barrage.html

#### MEART – The Semi-Living Artist — Guy Ben-Ary, Phil Gamblen, Ian Sweatman, Douglas Bakkum, Steve Potter (SymbioticA / Potter Lab) (2001)
- 类型: 艺术作品与装置 · 方式: 离体 · 系统: 培养神经元, 大鼠, 机器人与身体
- 核心想法: 大脑在亚特兰大，画画的手在珀斯：谁才算艺术家？
- 内容: 一个地理上分离的“半活体艺术家”：它的“大脑”是在亚特兰大 Georgia Tech 的 Steve Potter 实验室里、生长在多电极阵列上的胚胎大鼠皮层神经元，它的“身体”是展厅里的机械绘图臂，两者通过互联网实时通信。摄像头观察画面，再把信息反馈为对培养神经元的刺激；作品曾在纽约 Eyebeam（2003）、墨尔本 ACMI（2004）、第一届莫斯科双年展（2005）和上海证大现代艺术馆（2006）展出。
- 方法: 60 电极 MEA 上的培养神经元与气动绘图臂组成闭环，摄像头输入决定刺激模式。
- 注: 艺术家把项目年代标为 2001–2007，Potter 实验室则说合作始于 2002 年。Bakkum 等人（Frontiers in Neurorobotics 2007）报告：神经网络出现了可塑性，但没有学会画出指定形状。
- 论文: https://doi.org/10.3389/neuro.12.005.2007 (Frontiers in Neurorobotics 1:5 (2007)) doi:10.3389/neuro.12.005.2007
- 视频: https://www.youtube.com/watch?v=PM5Ui5KwmXQ
- 页面: https://guybenary.com/projects/meart.html

### 作为大脑的神经网络

像神经科学观察大脑那样观察人工网络而做出的艺术：梦境、特征与潜空间。

#### LeNet-1 — Nick Oh, Alex Park (socius labs) (2026)
- 类型: 艺术作品与装置 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 不是“像神经网络的雕塑”，而是“恰好是一件雕塑的神经网络”。
- 内容: 把 1989 年的卷积网络 LeNet-1 逐层重建为一件雕塑：透明电路板加上可单独寻址的 LED。它循环识别手写数字，每个数字以缓慢的光穿过整个结构，激活以亮度起伏呈现；网络结构、各层尺寸与运算顺序都依照原论文。入围 CVPR 2026 艺术展。
- 方法: 在嵌入式硬件上运行原始 LeNet-1 结构（28×28 输入、四个隐藏层、十个输出），以 LED 亮度显示激活。
- 视频: https://vimeo.com/1195133272
- 页面: https://thecvf-art.com/project.php?year=2026&artist=nick-oh&id=992

#### Paint with Ember (Painting with concepts using diffusion model latents) — Nick Cammarata, Mark Bissell, Nam Nguyen, Max Loeffler, … Daniel Balsam (Goodfire) (2025)
- 类型: 工具与方法 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 直接用模型的特征作画，而不是用文字去描述。
- 内容: 一个公开的图像工具，用一块连接到图像模型内部特征的画布取代提示词输入框：用户可以在 16×16 网格上的任意位置绘制、拖动和擦除“概念”。它用 BatchTopK 稀疏自编码器（10,240 个特征，k=10）读取 SDXL-Turbo 的 down.2.1 模块，再用非负矩阵分解把特征归并为每张图 3–8 个“概念”。
- 方法: 在 SDXL-Turbo 激活上训练稀疏自编码器（基于 Surkov 等人的工作），以 NMF 归并因子，并在生成过程中按空间位置编辑特征激活。
- 注: 它是工具而非艺术品，却是迄今把稀疏自编码器特征用作艺术媒介的最清楚的例子。本批次未能核实任何以 SAE 特征或 steering 向量为媒介的展出作品。
- 页面: https://www.goodfire.com/blog/painting-with-concepts
- 演示: https://paint.goodfire.ai/
- 代码: https://github.com/goodfire-ai/sdxl-turbo-interpretability

#### Unsupervised — Machine Hallucinations — MoMA — Refik Anadol Studio (2022)
- 类型: 艺术作品与装置 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 把一座博物馆的藏品变成一片可以看着它做梦的潜空间。
- 内容: 现代艺术博物馆（MoMA）大厅里的大型装置（2022 年 11 月 19 日至 2023 年 10 月 29 日），追问一台机器看过 MoMA 的藏品后会梦见什么。工作室用 StyleGAN2-ADA 在 138,151 件跨越两百多年的藏品数据上训练模型，16 分钟的主作品在其潜空间中持续穿行，按邻近潜坐标的密度为连接着色。
- 方法: 在 MoMA 藏品图像上训练 StyleGAN2-ADA，用工作室的 Latent Space Browser 探索；《Data Universe》部分使用 UMAP。
- 注: 它更重视觉奇观而非分析；收录是因为作品明确以模型的潜空间本身为对象。
- 视频: https://vimeo.com/778348607
- 页面: https://refikanadol.com/works/unsupervised/

#### Activation Atlas — Shan Carter, Zan Armstrong, Ludwig Schubert, Ian Johnson, Chris Olah (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 一张可以像卫星图一样放大的网络视觉世界地图。
- 内容: 一张可缩放的 InceptionV1 “学习地图”：把来自 ImageNet 图像的约一百万个激活用 UMAP 铺到二维平面，在网格上取平均，再对每个格子做特征可视化。浏览它可以看到“消防船”如何由窗户、吊车和水拼成，也能看到识别棒球缝线的特征同样会对鲨鱼牙齿起反应；用这些特征手工拼出的贴片可以改变分类结果。
- 方法: 对约一百万个空间激活做 UMAP，按网格平均后用特征可视化渲染，并以归因结果标注。
- 注: 文字与图表为 CC BY 4.0。它在语言模型上的延续，是“可解释性”领域中列出的特征研究。
- 论文: https://distill.pub/2019/activation-atlas/ (Distill) doi:10.23915/distill.00015
- 页面: https://distill.pub/2019/activation-atlas/
- 演示: https://distill.pub/2019/activation-atlas/app.html
- 代码: https://github.com/distillpub/post--activation-atlas

#### Deep Meditations — Memo Akten (2018)
- 类型: 影片与影像 · 方式: 计算机内 · 系统: 视觉模型, 语音与音频模型
- 核心想法: 潜空间是用来编排旅程的地方，而不是随机抽样的地方。
- 内容: 一组抽象影片与装置，把生成模型的潜空间当作讲故事的媒介：Akten 不做随机游走，而是在其中精心铺设路径。图像模型（ProGAN）在数十万张以 love、pain、faith、grief、joy 等词标注的 CC0 Flickr 图片上训练；声音模型则用世界各地的颂歌与祈祷录音训练。
- 方法: 在 ProGAN 潜空间中设计有方向的轨迹，配合自研声音模型 GranNMA；技术在 NeurIPS 2018 创造力研讨会上发表。
- 注: 艺术家写道，模型学到的是“我们以为它们长什么样”：也就是网上被拍下来的内心状态的图像。
- 视频: https://vimeo.com/486087661
- 页面: https://memo.tv/projects/2018/deep-meditations/

#### Memories of Passersby I — Mario Klingemann (2018)
- 类型: 艺术作品与装置 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 一台只能靠梦见新面孔来记住面孔的机器。
- 内容: 一件装置：放在手工栗木控制台里的“AI 大脑”驱动两块 4K 屏幕，实时、逐像素地生成源源不断的新肖像。它不含任何图像数据库，只有在数千幅 17–19 世纪肖像上训练的 GAN；有时人脸会融化成抽象图案。苏富比在 2019 年当代艺术日间拍卖中推出此作（估价 3–4 万英镑）。
- 方法: 在专用硬件上实时运行的串联 GAN，不保存任何图像。
- 注: 它偏向生成而非分析；收录是因为作品被呈现为一个自足的人工大脑。据苏富比，拍品为 3 版中的第 2 版。
- 视频: https://vimeo.com/298000366
- 页面: https://www.sothebys.com/en/auctions/ecatalogue/2019/contemporary-art-day-auction-l19021/lot.109.html

#### Neural Glitch / Mistaken Identity — Mario Klingemann (2018)
- 类型: 艺术作品与装置 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 损伤一个训练好的网络，看它如何误认世界。
- 内容: Klingemann 自 2018 年 4 月开始的一种技法：拿已训练好的 GAN，随机修改、删除或交换它学到的权重，相当于对人工大脑做“损毁研究”。受损的模型会在纹理和语义两个层面误读输入；串联的模型还能“治愈”前面的故障，形成他所说的“神经超现实主义”（Neurealism）。由此衍生的《Mistaken Identity》是三段各近两小时的影像，2018 年 10 月在 ZKM 卡尔斯鲁厄的 Beyond Festival 展出。
- 方法: 对串联的图像到图像 GAN 的已训练权重做随机编辑，以人脸标记点作为输入。
- 页面: https://quasimondo.com/2018/10/28/neural-glitch/

#### Neural Zoo — Sofia Crespo (2018)
- 类型: 艺术作品与装置 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 一部关于“网络以为自然长什么样”的博物志。
- 内容: 一个持续的系列（2018–2022）：画中的生物和植物看起来像自然，却并不存在。卷积神经网络把从真实物种图像中学到的纹理与形态重新组合成推测性的标本。Crespo 把它看作对创造力的研究，即“把已知元素重组为新事物”。曾在德国卫生博物馆（2021–22）、蔚山美术馆（2024）等地展出。
- 方法: 基于物种图像数据集的 CNN 纹理与图像合成。
- 注: 比起网络分析，它更接近生成艺术；收录是因为它是基于网络习得特征创作、展出很广的代表作。
- 页面: https://sofiacrespo.com/neural-zoo/

#### Perception Engines — Tom White (dribnet) (2018)
- 类型: 艺术作品与装置 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 机器和人都会读成同一样东西的抽象画。
- 内容: 十张 A3 孔版印刷作品，“由神经网络绘制”：一个绘图系统让图像分类器摆放抽象的墨水笔触，使它对某一个 ImageNet 类别的响应最大（大提琴、卷心菜、双髻鲨、熨斗、蜱虫、海星、双筒望远镜、量杯、吹风机、南瓜灯）。White 随后的论文显示，这些图在不同网络结构之间都能被识别，参与测试的学生也全部把每张画对上了正确类别。
- 方法: 针对一组 ImageNet 分类器优化受限的笔触绘图，再以双色孔版印刷输出。
- 注: 论文《Shared Visual Abstractions》（arXiv:1912.04217，SVRHM 2019 研讨会，CC0）介绍了该系统与人类测试。
- 论文: https://arxiv.org/abs/1912.04217 (arXiv preprint (SVRHM workshop 2019))
- 页面: https://drib.net/perception-engines

#### Differentiable Image Parameterizations — Alexander Mordvintsev, Nicola Pezzotti, Ludwig Schubert, Chris Olah (2018)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 换一块画布，同样的神经元就能用光、透明层和砂岩作画。
- 内容: 一篇 Distill 文章，通过改变图像的参数化方式，把特征可视化变成了一套艺术工具。文中展示了神经元可视化之间的对齐插值、在 VGG 以外网络上的风格迁移、任意分辨率的 CPPN“光绘”、半透明图案，以及透过 3D 模型渲染来优化的纹理；其中一只经过 3D 风格迁移的 Stanford Bunny 被用全彩砂岩打印了出来。
- 方法: 通过不同的参数化（傅里叶、CPPN、透明通道、可微渲染下的 3D 纹理）来优化神经元或风格目标。
- 注: 文字与图表为 CC BY 4.0。
- 论文: https://distill.pub/2018/differentiable-parameterizations/ (Distill) doi:10.23915/distill.00012
- 页面: https://distill.pub/2018/differentiable-parameterizations/

#### Adversarially Evolved Hallucinations — Trevor Paglen (2017)
- 类型: 艺术作品与装置 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 用象征和预兆训练一台机器，再问它这些东西长什么样。
- 内容: Paglen 用一批“非理性”的语料训练分类器（弗洛伊德的梦境象征、凶兆与预兆、美国的掠食者、资本主义的怪物等），再让生成网络不断作画，直到分类器把画面认作该类的样本。得到的“幻觉”，如《Vampire》《Comet》，在现实中没有对应物，展示的是训练后的网络以为这些类别长什么样。2017 年在纽约 Metro Pictures 的“A Study of Invisible Images”中展出。
- 方法: 生成器与定制训练的判别器博弈数千到数百万轮，直到生成器稳定骗过判别器；结果以热升华打印输出。
- 页面: https://paglen.studio/2020/04/09/hallucinations/

#### Closed Loop — Jake Elwes (2017)
- 类型: 影片与影像 · 方式: 计算机内 · 系统: 视觉模型, 多模态模型
- 核心想法: 两种机器感知，永无止境地互相描述。
- 内容: 一部双屏、200 分钟的影像，记录两个网络的对话：一个图像描述网络（DenseCap，在 410 万张带描述的图像上训练）描述另一个生成网络（在 ImageNet 1420 万张照片上训练）根据上一句描述生成的图像。艺术家不提供任何文字或图像输入，对话从合乎逻辑一路漂向不可理解。
- 方法: 密集描述 RNN 与 Plug & Play 生成网络之间的反馈循环。
- 视频: https://vimeo.com/206500912
- 页面: https://www.jakeelwes.com/project-closedLoop.html

#### Latent Space — Jake Elwes (2017)
- 类型: 影片与影像 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 在网络的类别之间游荡。
- 内容: 一段循环影像（2017 年版 45 分钟；2021 年版 6 小时，配有声音），它不在可辨认的类别之间移动，而是穿行于网络从 1420 万张 ImageNet 照片中学到的“中间地带”，不断生成新图像。曾在 Ars Electronica 2017 与伦敦 Sculpture in the City（2021）展出。
- 方法: 用 Plug & Play Generative Networks（Nguyen 等 2016）沿新的路径穿越潜空间。
- 视频: https://vimeo.com/219526743
- 页面: https://www.jakeelwes.com/project-latentSpace.html

#### Learning to See — Memo Akten (2017)
- 类型: 艺术作品与装置 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 网络只能看见它见过的东西，我们也一样。
- 内容: 一个系列作品：定制的神经网络注视着摄像头拍下的桌面日常物件，并根据各自从训练数据中学到的东西，尝试实时重建这一场景。Akten 借此呈现既往经验如何塑造我们“看见”的东西。曾在 Ars Electronica（2017）、Barbican“AI: More than Human”（2019）和北京泰康美术馆（2024–25）展出。
- 方法: 在单一图像领域上训练的图像到图像网络（webcam-pix2pix），实时输入经预处理的摄像头画面。
- 注: 据艺术家网站，其论文发表于 SIGGRAPH 2019。视频为《Learning to see: Gloomy Sunday》（2017）。
- 视频: https://vimeo.com/260612034
- 页面: https://memo.tv/projects/2017/learning-to-see/
- 代码: https://github.com/memo/webcam-pix2pix-tensorflow

#### What Neural Networks See — Gene Kogan (2017)
- 类型: 演示 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 一扇通过摄像头看进网络各层的窗户。
- 内容: Google AI Experiments 系列中的开源应用：打开摄像头，就能实时看到卷积网络每一层如何响应镜头里的画面。它属于 Kogan 为艺术家编写的 openFrameworks 工具集（ml4a-ofx）。
- 方法: 摄像头画面实时输入预训练 CNN，并即时显示各层激活（openFrameworks）。
- 视频: https://www.youtube.com/watch?v=Gu0MkmynWkw
- 页面: https://experiments.withgoogle.com/what-neural-nets-see
- 代码: https://github.com/ml4a/ml4a-ofx

#### Feature Visualization — Chris Olah, Alexander Mordvintsev, Ludwig Schubert (2017)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 一本视觉网络内部“视觉词汇”的野外图鉴。
- 内容: 一篇 Distill 交互式文章，讲如何生成图像来显示 GoogLeNet 中某个神经元、通道或层在响应什么。文章梳理了优化目标（神经元、通道、DeepDream 式的整层、类别 logit），用于展示同一特征多个侧面的多样性项，以及把对抗噪声变成可读图像的正则化手段（频率惩罚、变换鲁棒性、学习先验、去相关的傅里叶参数化）。附录把网络中每一个通道都可视化了。
- 方法: 带多样性与正则化的激活最大化，在开源库 Lucid 中实现。
- 注: 它本身不是艺术品，却是这一子领域许多作品背后的技术与图像语言。文字与图表为 CC BY 4.0。
- 论文: https://distill.pub/2017/feature-visualization/ (Distill) doi:10.23915/distill.00007
- 页面: https://distill.pub/2017/feature-visualization/
- 代码: https://github.com/tensorflow/lucid

#### Neural synthesis — Gene Kogan (2017)
- 类型: 影片与影像 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 把几个神经元各自的“愿望”逐帧混合在同一块画布上。
- 内容: 为 NIPS 2017 机器学习与创造力展览制作的影片。它在 DeepDream 基础上延伸：每一帧都从上一帧开始，用遮罩图案把 Google Inceptionism 网络中多个通道的像素梯度混合起来，同时不断扭曲画布，生成一片片流动的神经元图像。
- 方法: 带通道梯度遮罩与画布扭曲的反馈式 DeepDream；方法以 ml4a 笔记本公开。
- 注: Kogan 表示其出发点是 Mike Tyka 早期的反馈与缩放实验。
- 视频: https://vimeo.com/246047871
- 页面: https://genekogan.com/works/neural-synth/
- 代码: https://github.com/ml4a/ml4a-guides/blob/master/notebooks/neural-synth.ipynb

#### Machine Learning Porn — Jake Elwes (2016)
- 类型: 影片与影像 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 去问审查者它在找什么，它就把自己的幻想给你看。
- 内容: 一部 12 分钟的循环影片，呈现一个审查网络“想象”出来的东西。Elwes 拿来 Yahoo 开源的 NSFW 分类器（被训练来标记色情图像），用生成网络反向工程，合成最能激活它的图像。画面在阴性与阳性形态之间流转，不再是二元性别的。
- 方法: 用深度生成网络（Nguyen 等 2016）对 Yahoo NSFW 卷积网络做激活最大化，此组合最初由 Gabriel Goh 提出。
- 视频: https://vimeo.com/213923669
- 页面: https://www.jakeelwes.com/project-MLPorn.html

#### DeepDream: The Art of Neural Networks — Gray Area Foundation for the Arts, Research at Google (curated by Joshua To) (2016)
- 类型: 项目与计划 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 网络可视化第一次走进艺术市场的时刻。
- 内容: 2016 年 2 月 26–27 日在旧金山 Gray Area 举办的 DeepDream 艺术慈善拍卖与展览，由 Gray Area 与 Research at Google 共同呈现，并附带一场艺术与机器学习研讨会。参展者包括 Mike Tyka、Memo Akten、Mario Klingemann、JT Nimoy、Samim Winiger、Jessica Brillhart、Alexander Mordvintsev 和 Ross Goodwin 等。Gray Area 称拍卖为基金会筹得近 98,000 美元。
- 方法: 以 DeepDream 及相关神经网络可视化代码制作的版画群展与现场拍卖。
- 注: 常被称为第一场神经网络艺术展。配图为 Mike Tyka 的作品，取自 Gray Area 的活动页面。
- 页面: https://grayarea.org/event/deepdream-the-art-of-neural-networks/

#### All watched over by machines of loving grace: Deepdream edition — Memo Akten (2015)
- 类型: 艺术作品与装置 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 从“云端”俯瞰一座监控机构——看它的是一台会产生幻觉的机器。
- 内容: 一幅 1800 × 1000 毫米的版画：把 Google 地图上英国切尔滕纳姆 GCHQ（政府通信总部）的卫星图交给 Google 的 DeepDream 代码，直到网络的幻觉爬满这座监控机构的总部。Akten 为 2016 年 Gray Area 的 DeepDream 拍卖创作此作，据艺术家网站，它以 8,000 美元成交，是当晚的最高价。
- 方法: 对卫星图像应用 DeepDream（GoogLeNet，文件名指向 inception_4b 层），再大尺幅打印。
- 页面: https://memo.tv/projects/2015/all-watched-over-by-machines-of-loving-grace-deepdream-edition/

#### Just before DeepDream: 1000 classes; Sunset; Father Cat (early DeepDream images) — Alexander Mordvintsev (2015)
- 类型: 艺术作品与装置 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 最早的 DeepDream，是一位研究者在深夜拨弄网络的中间层。
- 内容: Mordvintsev 本人在 DeepDream 诞生前后几个月里做出的最早一批图像，Kate Vass Galerie 在 DeepDream 十周年之际展出。2015 年 1 月起他用 AlexNet 做实验（《Just before DeepDream: 1000 classes》）；2015 年 5 月 18 日夜里，他让网络在中途停下，直接操纵中间层，得到了《Sunset》《Father Cat》等作品（2015 年 5 月）。
- 方法: 让图像分类网络（AlexNet）只运行到一半，把中间层激活放大回图像。
- 注: 日期与标题以画廊列出的为准；画廊页面未给出媒介与版数。
- 页面: https://www.katevassgalerie.com/blog/deepdream-by-alexander-mordvintsev

#### Inceptionism: Going Deeper into Neural Networks — Alexander Mordvintsev, Christopher Olah, Mike Tyka (2015)
- 类型: 项目与计划 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 让网络把它“看到”的东西再放大一点，它就开始做梦了。
- 内容: Google Research 的这篇博文首次发布了后来被称为 DeepDream 的图像。把一张照片输入图像分类网络（GoogLeNet），选定某一层，再修改图像，放大这一层所“看到”的东西。反复迭代后，隐约的相似会长成鸟、宝塔和动物；低层产生笔触与纹饰，高层产生完整的物体。如果从噪声开始，网络就会生成自己的“梦”。
- 方法: 对输入图像做梯度上升，放大 GoogLeNet 某一层的激活，并在反馈循环中边缩放边迭代。
- 注: 这个子领域的源头图像。文中还展示了可视化如何暴露训练缺陷：网络画出的“哑铃”总带着一只手臂。文中图像由 Google 以 CC BY 4.0 授权，基于 MIT Places 的图像除外。
- 页面: https://research.google/blog/inceptionism-going-deeper-into-neural-networks/

### 作为艺术的连接组与神经影像

把接线图、细胞标记与脑扫描转化为图像、版画与影片。

#### Living Connectome — Refik Anadol, with the Allen Institute (MICrONS) (2026)
- 类型: 艺术作品与装置 · 系统: 小鼠
- 核心想法: 科学家每修正一个神经元，这幅画就随之改变。
- 内容: Refik Anadol 在 Allen Institute 驻留期间的第一件作品，2026 年 12 月 8 日在西雅图首次预览。作品取材于 MICrONS——一立方毫米小鼠视觉皮层的图谱，追踪了约 20 万个细胞和 5 亿多个突触；由于研究人员仍在校对这张由 AI 初步追踪的图谱，每次图谱被修正，作品都会重新绘制自己，“图谱完成之时，作品才完成”。
- 方法: 直接由持续校对中的 MICrONS 连接组数据实时驱动的生成式可视化。
- 注: 目前只做了预览；据 GeekWire 报道，计划在 Anadol 的 DATALAND 展出一个版本，Allen Institute 也计划在 2027 年中举办艺术与科学活动。
- 视频: https://www.youtube.com/watch?v=GCdpUTbLHsM
- 页面: https://www.geekwire.com/2026/ai-artist-refik-anadol-turns-allen-institute-brain-map-into-a-living-painting-that-grows-with-research/

#### Self Reflected — Greg Dunn, Brian Edwards (with John Pyles, Carnegie Mellon University) (2016)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类, 脑模型
- 核心想法: 大脑看着自己的画像，而画像像大脑放电那样亮起来。
- 内容: 一件黄金反射微蚀刻作品，完整尺寸 122 × 88 英寸：移动的光让人脑斜矢状切面中 50 万个神经元的回路动态活起来，相当于模拟“脑时间”中的 500 微秒。作品于 2014–2016 年在美国国家科学基金会资助下完成，结合手绘、逐区整理自文献的数据、神经回路的算法模拟，以及卡内基梅隆大学科学家 John Pyles 本人大脑的扩散谱成像白质纤维追踪；原型在费城 Franklin Institute 永久展出。
- 方法: 用光刻制作的黄金微蚀刻，数百万个微镜编码了模拟的神经活动，依据扩散谱成像纤维追踪与各脑区的神经科学文献。
- 注: 神经活动是为作品模拟和风格化的，并非真实记录；为了清晰，部分结构被移入或移出了切面。
- 视频: https://vimeo.com/210205037
- 页面: https://www.gregadunn.com/self-reflected/

#### Brainbow Hippocampus — Greg Dunn, Brian Edwards (2014)
- 类型: 艺术作品与装置 · 系统: 小鼠
- 核心想法: 不用荧光蛋白，而用光的角度做出 Brainbow。
- 内容: 一件 22K 金微蚀刻（24 × 32 英寸，限量 10 版），描绘啮齿类海马体，呈现从穿通通路经齿状回到 CA3、再到 CA1 的三突触回路。作品把 Brainbow 标记技术转译成光：每个神经元只从特定角度反光，在彩色灯光下各自呈现不同颜色，而颜色随观者位置改变，正如 Brainbow 的颜色在每只小鼠身上都各不相同。
- 方法: 手工设计的反射微蚀刻，每个神经元的微槽朝向不同，配以可独立调光的白光和彩色灯。
- 页面: https://www.gregadunn.com/microetchings/brainbow-hippocampus/

#### Transgenic strategies for combinatorial expression of fluorescent proteins in the nervous system — Jean Livet, Tamily A. Weissman, Hyuno Kang, Ryan W. Draft, … Jeff W. Lichtman (2007)
- 类型: 论文 · 状态: 同行评审 · 系统: 小鼠
- 核心想法: 给每个神经元一种颜色，连接组就成了一幅画。
- 内容: Brainbow 论文：在转基因小鼠中，Cre 重组让红、黄、青三种荧光蛋白随机组合，使单个神经元呈现许多不同的颜色，从而能在致密组织中追踪它们。这些图像成了神经科学中最知名的画面之一；共同作者 Tamily Weissman 拍摄的海马体与皮层 Brainbow 图像在 2006 年获得一项国际比赛第一名，并被巴塞罗那科学博物馆收入永久艺术收藏。
- 方法: 在转基因小鼠中基于 Cre/lox 随机表达多种荧光蛋白，再用共聚焦显微镜成像。
- 注: 这是一篇科学论文，因其图像而收在这里；论文本身不是开放获取，卡片图用的是 Lichtman 与 Sanes（2008）的开放许可 Brainbow 图像。
- 论文: https://doi.org/10.1038/nature06293 (Nature 450 (2007)) doi:10.1038/nature06293
- 页面: https://www.lclark.edu/live/news/20162-tamily-weissmanunni-and-the-amazing-technicolor

### 脑机接口使用者的创作

通过脑机接口进行创作的人所完成的绘画、音乐与文字。

#### Audrey Crews: art made with Neuralink Telepathy — Audrey Crews (2026)
- 类型: 艺术作品与装置 · 方式: 侵入式 · 系统: 人类
- 核心想法: “我的心思自由了一点”：植入物不只用来完成任务，也用来创作。
- 内容: Audrey Crews 是 Neuralink 试验中的第一位女性受试者，脊髓损伤后近二十年无法直接操作电脑；植入 Telepathy 后，她学会用意念移动光标，创作细密的抽象数字艺术。Neuralink 在 2026 年 1 月 28 日的“Two Years of Telepathy”更新中介绍了她的作品和开设实体画廊的打算，她也通过自己的 NeuraArt Studio 出售版画。
- 方法: Neuralink 植入物（Telepathy）解码意图中的光标移动，在家用数字绘画软件创作。
- 注: 信息来自公司和艺术家本人，没有经同行评审的记录。视频为 Neuralink 发布的“Neuralnauts | Audrey”。
- 视频: https://www.youtube.com/watch?v=R03-DWvWmAY
- 页面: https://neuralink.com/updates/two-years-of-telepathy/

#### Wirehead — Siggy (with Galen Buckwalter); BCI software by Sean Darcy (2026)
- 类型: 音乐与声音作品 · 方式: 侵入式 · 系统: 人类
- 核心想法: 单个神经元变成朋克歌里的音符。
- 内容: 洛杉矶朋克乐队 Siggy 2026 年同名专辑的主打曲，用到了乐队成员 Galen Buckwalter 通过脑内植入物生成的声音。Buckwalter 69 岁，是研究心理学家，四肢瘫痪，参加了加州理工学院的一项脑机接口研究。他植入了六个 Blackrock Neurotech 阵列（每个 64 通道，共 384 通道）；加州理工研究生 Sean Darcy 编写的软件给单个神经元分配一个音，他激活这个神经元时音高上升，抑制时音高下降。
- 方法: 六个皮层内阵列记录的单个神经元放电率映射到音高；超过阈值才发声，Darcy 现场调节参数。
- 注: 由 VICE（2026 年 4 月 3 日）等媒体根据 Wired 采访报道，不是同行评审的成果。目前 Buckwalter 能同时发出两个音；通道会漂移，所以每次都要重新校准。
- 视频: https://www.youtube.com/watch?v=T6E5hAdhgUQ
- 页面: https://www.vice.com/en/article/a-quadriplegic-punk-rocker-got-brain-implants-that-let-him-make-music-well-have-a-complete-dj-booth-coming-out-of-my-head/

#### Tesseract Mindflow: Synthaesthetic Robotic Painting via Shared Autonomy to Restore Creative Agency for Diverse Abilities — Justin Baird, Jackie Tan, Richard Savery (2026)
- 类型: 艺术作品与装置 · 状态: 预印本 · 方式: 非侵入式 · 系统: 人类, 机器人与身体
- 核心想法: 当身体无法表演时，让微弱的信号去引导一台与你共同作画的机器人。
- 内容: 一套面向重度运动障碍者的机器人绘画系统，论文展示了一位 ALS 参与者使用它的场景。消费级 Muse 2 头带提供四个 EEG 通道以及咬牙、眨眼和头部运动信号，在共享自主与生成式 AI 的配合下调节机械臂作画。它延续了作者此前用现场小提琴演奏驱动机器人画笔的创作。
- 方法: 把 Muse 2 的信号映射为绘画参数，由机器人负责底层动作。
- 注: 作者明确表示，这并不是高带宽的意图解码：咬牙、眨眼和运动信号承担了一部分工作。
- 论文: https://arxiv.org/abs/2612.31897 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.31897

#### The BCI Exhibit — AAAS and Blackrock Neurotech; artists Nathan Copeland, James Johnson and others (2023)
- 类型: 艺术作品与装置 · 方式: 侵入式 · 系统: 人类
- 核心想法: 一面展墙，上面每幅画都出自植入者的运动皮层。
- 内容: 号称首个专门展示脑机接口创作的艺术展，2023 年 4 月 14 日至 11 月 15 日在华盛顿特区 AAAS 总部展出（4 月 13 日预展）。使用 Blackrock 植入式“意念控光标”脑机接口的瘫痪者，包括 Nathan Copeland 和 James Johnson，用 Photoshop、MS Paint 等软件创作数字作品；展览同时陈列了植入装置和神经技术简史，并展出神经科学家兼艺术家 Greg Dunn 的微蚀刻作品。
- 方法: 植入式皮层内脑机接口解码光标控制，配合普通绘图软件；展览同时陈列装置与科普展板。
- 注: 由脑机接口公司参与主办；“首个”是主办方的说法。视频是 Blackrock 拍摄的 James Johnson 用 Photoshop 作画的短片。
- 视频: https://www.youtube.com/watch?v=eW0jn7jAe1w
- 页面: https://www.aaas.org/news/creating-art-thought-alone-first-bci-generated-art-exhibit-opens-washington-dc

#### Using BCI to Draw a Cat! — Nathan Copeland (2021)
- 类型: 艺术作品与装置 · 方式: 侵入式 · 系统: 人类
- 核心想法: 一个科研植入物，在实验之外被用来画猫、卖画。
- 内容: Nathan Copeland 于 2021 年 3 月 23 日发布的视频，记录他用脑内植入物画一只猫；他称这是第一只用脑机接口画出的猫，并打算把它作为 NFT 出售。Copeland 在 2004 年一次车祸后胸部以下瘫痪，当时已参加匹兹堡大学的皮层内脑机接口研究六年；Blackrock Neurotech 介绍说，他用神经活动创作并出售过 NFT，其中就包括这只完全靠意念画出的猫。
- 方法: 皮层内电极阵列（Blackrock）解码意图中的光标移动，在绘图软件里作画。
- 注: 由艺术家本人发布；“第一只”是他自己的说法。他的作品后来在 AAAS 与 Blackrock 的 BCI 艺术展（2023）中展出。
- 视频: https://www.youtube.com/watch?v=7Ktu1Yfxp0U
- 页面: https://blackrockneurotech.com/insights/nathan-copeland-bci-pioneer/

#### Music of Today: Performing with the Brain — Thomas Deuel, Juan Pampin, Richard Karpen (directors); Jeremy Best, Jonathan Sari (Encephalophone); Allan Loucks (composer) (2019)
- 类型: 表演与音乐会 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 瘫痪的演奏者用脑乐器加入爵士乐队。
- 内容: 2019 年 4 月 19 日在华盛顿大学 Meany Hall Studio Theatre 举行的音乐会：Encephalophone 临床试验的两位四肢瘫痪参与者 Jeremy Best 和 Jonathan Sari 用 EEG 免手演奏，与一支爵士四重奏一起即兴。Allan Loucks 为这套编制写了作品，包括改编自 Mingus“Sue's Changes”的“Jeremy's Changes”、“Motor Neuron”，以及两位 Encephalophone 演奏者的 Disklavier 二重奏“Epilogue”；晚会最后以“So What”上的自由即兴收尾。
- 方法: Encephalophone（用 EEG 的 α/μ 节律控制音符）与职业乐队现场合奏；并为它新写作品。
- 注: 由 DXARTS 的 Art + Brain Lab 与 Swedish Neuroscience Institute 主办，获美国国家艺术基金会 Creativity Connects 资助。乐器本身见 deuel-2017-encephalophone。
- 页面: https://music.washington.edu/events/2019-04-20/music-today-performing-brain

#### Brain Paintings by Heide Pfützner — Heide Pfützner (2012)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类
- 核心想法: “脑绘画就像灵魂的周日早餐。”
- 内容: Heide Pfützner 生于 1939 年，退休教师，也是画家，2007 年被诊断为 ALS。2012 年 1 月她开始与维尔茨堡大学合作画第一批脑绘画，此后用 P300 Brain Painting 系统在家独立创作。她的作品先后展于维尔茨堡“Psychologie und Gehirn”大会（2013 年 5–6 月）、苏格兰 Easdale 的个展（2013 年 7 月），以及维尔茨堡 FORUM 举办的德国首个脑绘画展（2014 年 7 月 3 日至 12 月 31 日）。
- 方法: BackHome 项目装在家中的 P300 脑绘画系统（EEG 帽、放大器、两块屏幕），每周在没有研究人员在场的情况下使用。
- 注: 信息来自维尔茨堡教席网站上的艺术家简历与展览通告。配图是 2014 年 FORUM 展的海报，本身就是一幅脑绘画。
- 页面: https://www.psychologie.uni-wuerzburg.de/int/seite-2

#### Pingo ergo sum — Adi Hösle (2012)
- 类型: 艺术作品与装置 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 我画故我在：把脑绘画当作艺术来展出，而不是治疗。
- 内容: 一个脑绘画展览（副题“图像从大脑中浮现”），2012 年 4 月 6 日至 5 月 27 日在林茨 Ars Electronica Center 的 Deep Space 展出。开幕时，一位闭锁综合征患者从罗斯托克美术馆远程现场作画，Hösle 本人也在现场完成一幅脑绘画；展览还放映了画家 Erwin Wurm、Franz West 和 Christian Stock 的延时录像，观众也可以亲自试用这套脑机接口。
- 方法: P300 EEG 脑绘画系统；从罗斯托克直播现场作画，配延时录像和观众体验站。
- 注: Hösle 先受训为重症监护护士，后来学艺术，他从为闭锁患者开发的脑机接口软件出发，与 Andrea Kübler 课题组一起发展出脑绘画（见 kubler-2010-brain-painting）。
- 视频: https://www.youtube.com/watch?v=D61ewavGWL8
- 页面: https://ars.electronica.art/mediaservice/en/2012/04/03/exhibition-opening-pingo-ergo-sum/

#### Brain Painting — Andrea Kübler, Adi Hösle, Jana I. Münßinger et al. (2010)
- 类型: 项目与计划 · 方式: 非侵入式 · 系统: 人类
- 核心想法: 把拼写用的脑机接口改造成调色盒，留给再也无法动手的画家。
- 内容: 一套用于绘画的 P300 脑机接口，由 Andrea Kübler 课题组与艺术家 Adi Hösle 于 2000 年代中期开始开发：颜色、形状和笔刷在矩阵中按行列闪烁，大脑对所选项目产生的 P300 反应会把它“印”到第二块数字画布上。首次评估中有三位 ALS 患者和 20 位健康志愿者参与，其中两位患者的准确率超过 89%。自 2012 年起，欧盟 BackHome 项目把它改造成可在家独立使用的版本，两位患 ALS 的闭锁艺术家每周在家用它作画。
- 方法: 非侵入式 EEG 帽；对闪烁的绘画工具矩阵产生的 P300 怪球反应；由 ALS 患者（3 人）和健康受试者（20 人）评估。
- 注: 关键论文：Münßinger 等 2010（Frontiers in Neuroscience，首次评估），Zickler 等 2013（可用性），Holz、Botrel 与 Kübler 2013（长期居家使用）。配图是维尔茨堡项目页上的 P300 绘画矩阵；2010 年论文的图片不是开放许可。
- 论文: https://doi.org/10.3389/fnins.2010.00182 (Frontiers in Neuroscience 4:182) doi:10.3389/fnins.2010.00182
- 页面: https://www.psychologie.uni-wuerzburg.de/int/projekte/brain-painting/

## 机器神经美学

利用生成模型的神经表征去寻找新作品：发现音乐或图像模型学到的概念（其中许多没有人类的名字），通过它们引导生成，测绘并漫游潜空间，开放式地搜索新颖之物，由大脑模型引导的生成，以及机器自身的品味。

### 发现生成模型中的概念

用字典学习、稀疏自编码器和网络解剖，揭示音乐、图像与视频生成模型内部表征了什么。

#### Interpretable Motion-Attentive Maps: Spatio-Temporally Localizing Concepts in Video Diffusion Transformers — Youngjun Jun, Seil Kang, Woojung Han, Seong Jae Hwang (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 在视频生成模型里逐帧找到“奔跑”住在哪里。
- 内容: 研究视频扩散 Transformer 如何把描述运动的词变成动态画面。GramCol 能为任意文本概念生成逐帧显著性图，运动特征选择算法则得到可解释的运动注意力图（IMAP），在不计算梯度、不更新参数的情况下定位物体何时、何处在运动；该方法在运动定位和零样本视频语义分割上表现出色。
- 方法: 通过查询–键匹配得到文本代理词元，用基于 Gram 矩阵的显著性（GramCol），并在视频 DiT 中挑选对运动敏感的注意力特征。
- 注: CVPR 2026。在视频生成模型中定位概念，但不做引导。
- 论文: https://arxiv.org/abs/2603.02919 (CVPR 2026)
- 页面: https://arxiv.org/abs/2603.02919

#### Interpreting and Steering a Text-to-Speech Language Model with Sparse Autoencoders — Nikita Koriagin, Georgii Aparin, Nikita Balagansky, Daniil Gavrilov (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语音与音频模型, 语言模型
- 核心想法: 语音模型里有一个“笑声”特征；把它调高，声音就笑了。
- 内容: 作者在文本转语音系统 CosyVoice3 的语言模型主干上训练 BatchTopK 稀疏自编码器，并用一套区分模态的自动解释流程，按特征在哪里被激活（文本前缀、1 秒语音片段或两者）为其打标签。特征涵盖音素、笑声、口音提示和说话人性别；对它们的引导具有因果效力：笑声概率从 0.02 升到 0.79，听感上的说话人性别被翻转，语速改变而说话内容保持不变。
- 方法: 在 CosyVoice3 语言模型残差流上训练 BatchTopK SAE，做区分模态的自动解释，并在生成语音上评估 SAE 潜变量引导。
- 论文: https://arxiv.org/abs/2606.10029 (arXiv preprint)
- 页面: https://arxiv.org/abs/2606.10029

#### DifFRACT: Diffusion Feature Reconstruction and Attribution for Circuit Tracing — Artyom Mazur, Nina Konovalova, Aibek Alanov (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 不只看图像生成模型的零件，还要追踪它的线路，并拉对线来纠正它的习惯。
- 内容: 把基于转码器的回路追踪从语言模型扩展到多模态扩散 Transformer FLUX.1[schnell]，为其双流块的 MLP 子层训练以时间步为条件的转码器；在稀疏度与保真度的权衡上，它们与稀疏自编码器持平或略优。基于可解释特征的归因图再现了去噪过程中从“由提示驱动”到“由图像驱动”的转变，并解释了系统性的生成错误；从图中选出的特征比单独的目标特征更常修正颜色先验。
- 方法: 用以时间步为条件的转码器替换 FLUX 的 MLP，构建线性化归因图，并按图选择特征做干预。
- 注: NeurIPS 2026（据 arXiv 备注）。FLUX.1[dev] 复现了结果，SD3.5-medium 在方向上复现。卡片使用代码库图片。
- 论文: https://arxiv.org/abs/2606.15796 (NeurIPS 2026)
- 页面: https://github.com/Artalmaz31/DifFRACT
- 代码: https://github.com/Artalmaz31/DifFRACT

#### Dual-Contrastive Sparse Autoencoders Reveal Features of Musical Interpretation — Jan Chen, Manuel Cherep, Pattie Maes, Nikhil Singh (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 音乐生成模型内部有一套可以分离出来的“演绎”编码，而且可以操控。
- 内容: 一段音乐里，什么属于作品，什么属于演绎？双对比稀疏自编码器把冻结的音乐生成模型的内部活动分成“作品身份”和“演奏变化”两部分，数据来自爵士标准曲、古典作品和流行翻唱，模型为 MusicGen 与 Magenta RealTime 2。演奏变化部分在不知道演奏者的情况下就能预测演奏者标签；沿单个特征引导生成时，听众认为结果比其他描述更符合该特征的说明。
- 方法: 在残差流上训练双分支稀疏自编码器，只用粗略的作品级元数据，并以探针、特征图库和听测验证。
- 注: 作者提醒，演奏者标签与配器、场地和制作混杂在一起。
- 论文: https://arxiv.org/abs/2612.41246 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.41246

#### SliderSpace: Decomposing the Visual Capabilities of Diffusion Models — Rohit Gandikota, Zongze Wu, Richard Zhang, David Bau, … et al. (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 不必告诉模型你想要哪个滑杆；让它把一个词背后藏着的所有滑杆都展示给你。
- 内容: 只需一个文本提示，SliderSpace 就能自动发现扩散模型能力中许多可解释且多样的方向，每个方向都训练成一个可相互组合的低秩适配器。作者展示了它在概念分解、艺术风格探索和多样性增强上的应用；用户研究表明，它产生的变体比基线更多样、更有用。
- 方法: 为一个提示词采样大量图像，找到它们在 CLIP 空间中变化的主方向，再为每个方向训练一个 LoRA 滑杆。
- 论文: https://arxiv.org/abs/2502.01639 (ICCV 2025)
- 页面: https://sliderspace.baulab.info/

#### ConceptAttention: Diffusion Transformers Learn Highly Interpretable Features — Alec Helbling, Tuna Han Salih Meral, Ben Hoover, Pinar Yanardag, … et al. (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 图像生成模型早已知道每个概念在画面中的位置；去问它的注意力层就行。
- 内容: ConceptAttention 复用 Flux 等多模态扩散 Transformer 的注意力参数，生成带上下文的概念嵌入和清晰的显著性图，无需额外训练就能显示任意文本概念在图中的位置。在注意力输出空间做线性投影，得到的图比交叉注意力图清晰得多，在 ImageNet-Segmentation 上超过另外 15 种零样本可解释性方法，并能推广到 CogVideoX 等视频生成模型。
- 方法: 让概念词元与图像词元一同经过 DiT 注意力层，在注意力输出空间做投影得到显著性图。
- 注: ICML 2025 口头报告；它定位概念，但不做引导。
- 论文: https://arxiv.org/abs/2502.04320 (ICML 2025)
- 页面: https://arxiv.org/abs/2502.04320

#### Emergence and Evolution of Interpretable Concepts in Diffusion Models — Berk Tinaz, Zalan Fabian, Mahdi Soltanolkotabi (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 画面在可见之前就已决定：先定构图，再定风格，最后是纹理。
- 内容: 在一个流行的文生图扩散模型上训练稀疏自编码器，发现了大量人类可理解的概念；而且在第一次反向扩散步骤完成之前，激活概念的空间分布就能相当准确地预测最终画面构图。干预实验揭示出一条时间线：早期可以控制构图，中期构图已定但风格仍可改变，末期只剩细微纹理还能被改动。
- 方法: 在不同时间步的扩散模型激活上训练 SAE，用概念图预测布局，并做特定时间步的干预。
- 注: NeurIPS 2025（据 arXiv 备注）。未找到开放许可的图片或项目页面，卡片以文字呈现。
- 论文: https://arxiv.org/abs/2504.15473 (NeurIPS 2025)
- 页面: https://arxiv.org/abs/2504.15473

#### Discovering and Steering Interpretable Concepts in Large Generative Music Models — Nikhil Singh, Manuel Cherep, Pattie Maes (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 音乐模型已经学会了一套音乐理论；把它逐个特征读出来，包括那些还没有人命名过的概念。
- 内容: 作者在自回归 Transformer 音乐生成模型 MusicGen 的残差流上训练稀疏自编码器，并用自动标注与验证流程为提取出的数千个特征命名、打分。这些特征既有熟悉的音乐概念，也有连贯却从未被命名、在乐理和语言中都找不到对应物的模式。项目页面可以试听 23 个人工标注的概念（从“Bb4 持续音”“巴洛克羽管键琴”到 Hardstyle、Ska 和太鼓），交互式仪表板里还有自动标注的概念；论文还展示了调高某个特征即可引导模型的生成。
- 方法: 在 MusicGen 残差流激活上训练 top-k 稀疏自编码器，用多模态大模型和音频分类器自动标注，再用选出的特征做激活引导。
- 注: 本领域的范本：先发现，后引导。论文把这些未被命名的特征视为重新审视人类媒介理论的新视角。代码见 PapayaResearch/musicdiscovery。
- 论文: https://arxiv.org/abs/2505.18186 (ICLR 2026)
- 视频: https://musicdiscovery.media.mit.edu/landing-assets/steering/steering_1-steered.mp4
- 页面: https://musicdiscovery.media.mit.edu/
- 演示: https://musicdiscovery.media.mit.edu/dashboard
- 代码: https://github.com/PapayaResearch/musicdiscovery

#### Interpreting Large Text-to-Image Diffusion Models with Dictionary Learning — Stepan Shabalin, Ayush Panda, Dmitrii Kharlapenko, Abdur Raheem Ali, … Arthur Conmy (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 源自语言模型的 SAE 工具箱，也能用在前沿图像生成模型上。
- 内容: 作者把稀疏自编码器和推理时激活分解（ITDA）用于大型文生图扩散 Transformer Flux 1 的残差流，并提出一套视觉化的自动解释流程。SAE 能准确重建嵌入，可解释性优于 MLP 神经元；SAE 特征可以通过激活相加来引导图像生成；ITDA 的可解释性与 SAE 相当。
- 方法: 在 Flux 1 残差流嵌入上训练 SAE 和 ITDA，自动化视觉解释，并用激活相加做引导。
- 注: 研讨会论文（CVPR 2025 Mechanistic Interpretability for Vision）。未找到开放许可的图片或项目页面，卡片以文字呈现。
- 论文: https://arxiv.org/abs/2505.24360 (Mechanistic Interpretability for Vision workshop, CVPR 2025)
- 页面: https://arxiv.org/abs/2505.24360

#### Attention of a Kiss: Generative Video Attention Maps as Explainable and Creative Material — Adam Cole, Mick Grierson (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 成为作品的不是模型的输出，而是它的注意力。
- 内容: 这是一项兼具艺术与技术的研究：受早期操纵模拟视频信号的录像艺术家启发，作者从开源文生视频扩散 Transformer Wan 中提取并可视化交叉注意力图。通过探索性实验和艺术案例，他们把注意力图既当作观察模型如何处理时间与空间的分析窗口，也当作创作的原材料。
- 方法: 从 Wan 中按词元、步数、层和注意力头提取交叉注意力，渲染成视频并用于艺术案例。
- 注: XAIxArts 2025（ACM Creativity & Cognition）研讨会论文，后扩写为《Explainable AI for the Arts》一书的章节草稿。非开放许可，未找到项目页面，卡片以文字呈现。
- 论文: https://arxiv.org/abs/2509.05323 (XAIxArts workshop, ACM Creativity & Cognition 2025)
- 页面: https://arxiv.org/abs/2509.05323

#### Learning Interpretable Features in Audio Latent Spaces via Sparse Autoencoders — Nathan Paek, Yongyi Zang, Qihui Yang, Randal Leistikow (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 一步步看着音高和音色在音乐生成模型内部成形。
- 内容: 作者在音频自编码器的潜变量上训练稀疏自编码器（连续的 DiffRhythm VAE，以及离散的 EnCodec 和 WavTokenizer），再用线性映射把 SAE 特征与离散化的音高、响度和音色联系起来。由此可以有控制地操纵声音，并分析文本生成音乐模型 DiffRhythm，展示音高、音色和响度在生成过程中如何逐步出现。
- 方法: 在音频编解码器潜变量上训练 SAE，用线性探针对应声学属性，构造控制向量，并追踪 DiffRhythm 生成过程中的探针变化。
- 注: NeurIPS 2025 机制可解释性研讨会论文。
- 论文: https://arxiv.org/abs/2510.23802 (NeurIPS 2025 Mechanistic Interpretability Workshop)
- 页面: https://arxiv.org/abs/2510.23802

#### The Hidden Language of Diffusion Models — Hila Chefer, Oran Lang, Mor Geva, Volodymyr Polosukhin, … et al. (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 问模型“护士”或“蜗牛”由什么构成，它的答案是一份由其他词和风格组成的配方。
- 内容: Conceptor 通过把一个文本概念分解成一小组人类可理解的文本元素，来解释 Stable Diffusion 如何表征这个概念，并把每个元素与它在生成图像中的视觉效果对应起来。这些分解揭示出不平凡的结构：概念之间超越语义的视觉联系，由范例、偏见和著名艺术风格混合而成的概念，以及同时融合多种含义的概念。
- 方法: 学习词表中词元嵌入的稀疏加权组合，使之能重建模型为某个概念生成的图像。
- 论文: https://arxiv.org/abs/2306.00966 (ICLR 2024)
- 页面: https://hila-chefer.github.io/Conceptor/

#### NoiseCLR: A Contrastive Learning Approach for Unsupervised Discovery of Interpretable Directions in Diffusion Models — Yusuf Dalva, Pinar Yanardag (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 在人们找到合适的词之前，先找到模型能做的编辑。
- 内容: NoiseCLR 在不需要文本提示、标注或微调的情况下，从 Stable Diffusion 中发现编辑方向：只需某一领域（人脸、猫、汽车、绘画）的少量无标注图像，对比学习目标会把相似的编辑拉近、把不同的编辑推开。这些方向可以在同一领域内或跨领域地在一张图里叠加而互不干扰。作者认为这对艺术、时尚或医学尤其重要，因为这些领域很难写出合适的提示词。
- 方法: 在冻结的文生图扩散模型的噪声预测空间里，用对比学习学出潜在方向。
- 论文: https://arxiv.org/abs/2312.05390 (CVPR 2024)
- 视频: https://www.youtube.com/watch?v=RA2KzZ25F5I
- 页面: https://noiseclr.github.io/

#### One-Step is Enough: Sparse Autoencoders for Text-to-Image Diffusion Models — Viacheslav Surkov, Chris Wendler, Antonio Mari, Mikhail Terekhov, … David Bau (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 在图像生成的过程中开关模型的单个特征，看画面随之改变。
- 内容: 在 SDXL Turbo 单步去噪 U-Net 的 Transformer 块更新量上训练稀疏自编码器，得到的特征可解释，并能因果地改变图像；而且无需重新训练就能推广到 4 步的 SDXL Turbo，乃至多步的 SDXL 基础模型。作者构建了 RIEBench 图像编辑基准，在生成过程中开关单个 SAE 特征来完成编辑，并发现不同的块各有分工。
- 方法: 在 SDXL Turbo 的四个 Transformer 块上训练 top-k SAE，做特征级干预，并用 RIEBench 编辑基准评估。
- 注: 在 NeurIPS 2025 上报告（neurips.cc 上有幻灯片）；后续版本把 SAE 扩展到 Flux-schnell 和 Flux-dev。交互演示代码见 surkovv/sdxl-unbox。
- 论文: https://arxiv.org/abs/2410.22366 (NeurIPS 2025)
- 页面: https://github.com/surkovv/sdxl-unbox
- 代码: https://github.com/surkovv/sdxl-unbox

#### Diffusion Models already have a Semantic Latent Space — Mingi Kwon, Jaeseok Jeong, Youngjung Uh (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 人们以为扩散模型没有 GAN 那样的潜空间；其实它藏在 U-Net 的瓶颈层里。
- 内容: 非对称反向过程（Asyrp）在冻结的预训练扩散模型的瓶颈层里找到一个语义潜空间，称为 h-space。h-space 具有同质性、线性、鲁棒性，并且在各时间步之间一致，因此同一个方向可以编辑许多图像；该方法适用于 DDPM++、iDDPM 和 ADM，覆盖 CelebA-HQ、AFHQ-dog、LSUN-church、LSUN-bedroom 和 MetFaces。
- 方法: 在部分反向过程中只沿 U-Net 最深层特征（h-space）改变预测的 x0 路径，编辑区间和质量增强区间按可量化的指标选定。
- 注: arXiv 版本采用 CC BY-NC-ND 4.0 许可；卡片使用作者项目页面的图片，而不是论文插图。
- 论文: https://arxiv.org/abs/2210.10960 (ICLR 2023)
- 页面: https://kwonminki.github.io/Asyrp/

#### Unsupervised Compositional Concepts Discovery with Text-to-Image Generative Models — Nan Liu, Yilun Du, Shuang Li, Joshua B. Tenenbaum, Antonio Torralba (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 把文生图倒过来用：从一堆画里找回描述其风格的“词”，再重新混合。
- 内容: 给定一组图像，该方法借助文生图扩散模型，在无标注的情况下发现构成这些图像的生成概念：它能从绘画中分离出不同的艺术风格，从厨房场景中分离出物体与光照，从 ImageNet 中发现图像类别。这些概念可以重新组合，生成新的艺术图像和混合图像，也可以作为分类任务的表征。
- 方法: 学习一组概念嵌入，使它们经冻结的扩散模型组合后能重建集合中的每张图像。
- 论文: https://arxiv.org/abs/2306.05357 (ICCV 2023)
- 页面: https://energy-based-model.github.io/unsupervised-concept-discovery/

#### StyleSpace Analysis: Disentangled Controls for StyleGAN Image Generation — Zongze Wu, Dani Lischinski, Eli Shechtman (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 有时一个通道就是一个概念：一个数管“微笑”，一个数管“头发”。
- 内容: StyleGAN2 中按通道排列的风格参数空间 StyleSpace，比此前研究过的潜空间解耦得多。作者发现了大批单个风格通道，每个通道控制一种独立、局部的视觉属性，并给出用分类器或少量示例图像找到对应通道的简单方法；他们还提出了 Attribute Dependency 指标，证明这种编辑更干净。
- 方法: 对 StyleGAN2 的风格参数逐通道分析，结合梯度图与基于分类器或示例图像的通道选择。
- 论文: https://arxiv.org/abs/2011.12799 (CVPR 2021)
- 视频: https://www.youtube.com/watch?v=U7qRotRGr1w
- 页面: https://github.com/betterze/StyleSpace
- 代码: https://github.com/betterze/StyleSpace

#### Codified audio language modeling learns useful representations for music information retrieval — Rodrigo Castellon, Chris Donahue, Percy Liang (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 一个只学着把歌接着唱下去的模型，已经懂得调性、流派和情绪。
- 内容: 这项研究探测了音乐生成系统 Jukebox 的内部表征（其语言模型在 100 万首歌曲的编码音频上训练），在这些表征上训练浅层模型来完成音乐信息检索任务。与在标签数据上预训练的模型相比，Jukebox 的表征在标注、流派分类、情绪识别和调性检测四项任务上平均提升 30%，在调性检测上的优势尤其明显。
- 方法: 在 Jukebox 激活上训练线性与浅层探针完成四项 MIR 任务，并与基于标签预训练的基线比较。
- 注: 这是探针研究，而非概念发现或引导：作为背景，说明生成式音乐模型内部蕴含丰富的音乐知识。
- 论文: https://arxiv.org/abs/2107.05677 (ISMIR 2021)
- 页面: https://arxiv.org/abs/2107.05677
- 代码: https://github.com/p-lambda/jukemir

#### GANSpace: Discovering Interpretable GAN Controls — Erik Härkönen, Aaron Hertzmann, Jaakko Lehtinen, Sylvain Paris (2020)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 让主成分分析告诉你，生成器本来就有哪些旋钮。
- 内容: 对 GAN 的潜空间或特征空间做主成分分析，就能在无监督的情况下找到重要方向；沿这些方向逐层扰动，可以得到大量可解释的控制，例如视角、年龄、光照和一天中的时间。该方法适用于 StyleGAN、StyleGAN2 和 BigGAN，并表明 BigGAN 也能像 StyleGAN 那样逐层控制。
- 方法: 对采样得到的潜变量或中间特征做 PCA，再沿主方向逐层编辑。
- 论文: https://arxiv.org/abs/2004.02546 (NeurIPS 2020)
- 视频: https://www.youtube.com/watch?v=jdTICDa_eAI
- 页面: https://github.com/harskish/ganspace
- 代码: https://github.com/harskish/ganspace

#### GAN Dissection: Visualizing and Understanding Generative Adversarial Networks — David Bau, Jun-Yan Zhu, Hendrik Strobelt, Bolei Zhou, … Antonio Torralba (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 打开生成器，找到“树”神经元，然后用它们作画。
- 内容: 这套框架用基于分割的网络解剖，在 GAN 生成器内部找到对应树、门、穹顶等物体的单个单元，再通过开关这些单元来测量它们对输出的因果作用。作者用它比较不同层、模型和数据集，定位并移除造成瑕疵的单元，并把物体插入场景中。配套的 GANPaint 演示让人直接用这些单元“作画”。
- 方法: 在 LSUN 场景上对 Progressive GAN 的单元做基于分割的解剖，再做单元消融与插入干预。
- 注: 本子领域的奠基之作。后来的 PNAS 论文《Understanding the role of individual units in a deep neural network》（interp 领域的 bau-2020-network-dissection）同时讨论分类器与 GAN；本条是 ICLR 2019 的 GAN 论文本身。会议信息来自作者代码库中的引用。
- 论文: https://arxiv.org/abs/1811.10597 (ICLR 2019)
- 视频: https://www.youtube.com/watch?v=yVCgUYe4JTM
- 页面: https://github.com/CSAILVision/GANDissect
- 代码: https://github.com/CSAILVision/GANDissect

### 通过特征引导生成

把发现的单元、方向与特征变成控制手段：滑杆、改写，以及在特征层面编辑模型生成的内容。

#### TADA! Tuning Audio Diffusion Models through Activation Steering — Łukasz Staniszewski, Katarzyna Zaleska, Mateusz Modrzejewski, Kamil Deja (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 在音乐扩散模型中，“加一支萨克斯”只住在几层里；只在那里引导就够了。
- 内容: 激活修补实验表明，近期的音频扩散模型存在语义瓶颈：少数几层相邻的共享注意力层控制着不同的音乐概念，例如特定乐器、人声或流派。作者在新基准上比较了激活引导与提示词层面、得分空间和权重空间的干预，并做了大规模用户研究，发现局部化的激活引导在音频概念调节上达到新的最佳水平。
- 方法: 用激活修补定位音频扩散 Transformer 中的概念层，再做局部层引导，并与其他干预方式比较。
- 论文: https://arxiv.org/abs/2602.11910 (arXiv preprint)
- 页面: https://arxiv.org/abs/2602.11910

#### Sparse Autoencoders for Interpretable Emotion Control in Text-to-Speech — Hongfei Du, Jiacheng Shi, Sidi Lu, Gang Zhou, … et al. (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语音与音频模型, 语言模型
- 核心想法: 合成语音中的情绪是由许多小特征组成的和弦，而不是一个大开关。
- 内容: 在基于大语言模型的文本转语音模型的语义隐藏状态上训练稀疏自编码器后发现，情绪变化分布在许多稀疏潜在特征上，但只干预其中一小部分就能实现可解释的控制。作者提出特征级干预框架，在不改动主干参数的情况下双向地诱发或抑制情绪；不同特征分别对应音高等具体声学属性；该方法与全局引导和现有 TTS 基线相当或更好。
- 方法: 在 LLM-TTS 隐藏状态上训练 SAE，按情绪选择性给潜变量排序，并做稀疏特征干预。
- 注: ICML 2026（据 arXiv 备注）。非开放许可，也未找到项目页面，卡片以文字呈现。
- 论文: https://arxiv.org/abs/2606.01479 (ICML 2026)
- 页面: https://arxiv.org/abs/2606.01479

#### Activation Steering of Video Generation Models via Reduced-Order Linear Optimal Control — Jihoon Hong, Alice Chan, Qiyue Dai, Julian Skifstad, … Glen Chou (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 像控制工程师驾驶飞机那样引导视频生成模型：轻柔，而且带反馈。
- 内容: LA-LQR 把文生视频推理看作一个动力系统，计算闭环反馈，把激活引向期望的特征设定点，同时惩罚不必要的扰动。激活被投影到由对比提示对得到的低维子空间，在其中拟合局部线性动力学，再求解潜空间 LQR，得到按时间步和层区分的引导信号；在概念引导和视频安全基准上，它减少了不安全的生成，同时保持提示遵从度和画质。
- 方法: 基于对比提示的子空间、拟合的局部线性动力学，以及用于 Wan 类文生视频模型激活引导的潜空间线性二次调节器。
- 注: NeurIPS 2026 海报论文。图 3 展示了在 Wan 中以递增强度引导“红色”这一概念。
- 论文: https://arxiv.org/abs/2606.04775 (NeurIPS 2026)
- 页面: https://neurips.cc/virtual/2026/poster/150198

#### EraseSAE: Surgical Concept Erasure in Text-to-Video Diffusion Models via Sparse Autoencoders — Xinghao Wang, Dong Li, Wei Yu, Yingwei Pan, … et al. (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 视频生成模型内部的第一本特征词典，被用作手术刀。
- 内容: 分区卷积稀疏自编码器把基于 DiT 的文生视频扩散模型中稠密的时空激活分解为解耦、可解释的特征，同时保持其时间上的连贯性。通过对比成对提示的激活，可以分离出特定概念的特征核；再用随时间步变化的时空掩码把擦除限制在概念出现的区域。在 CogVideoX-5B 和 HunyuanVideo 上，该方法能精确去除目标概念，画质损失很小。
- 方法: 在视频 DiT 激活上训练分区卷积 SAE，用对比归因找到概念特征核，并在推理时做掩码擦除。
- 注: ECCV 2026（据 arXiv 备注）。目标是安全与版权，但这是目前找到的对视频生成模型最清晰的 SAE 分解。卡片使用代码库图片。
- 论文: https://arxiv.org/abs/2609.03629 (ECCV 2026)
- 页面: https://github.com/HiDream-ai/EraseSAE
- 代码: https://github.com/HiDream-ai/EraseSAE

#### D-Scope: Decomposing and Steering Diffusion Transformers with Sparse Autoencoders — Xinyue Xu, Jiahao Zhang, Lijie Hu, Peter Hase, … et al. (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 可解释的特征只有能用来引导才有用；D-Scope 用同一份视觉证据同时检验两者。
- 内容: D-Scope 把“解释扩散 Transformer 中的稀疏自编码器特征”与“用它们来控制生成”连接起来：它把每个特征最强激活图像块的 SigLIP 2 嵌入平均成视觉质心，用文本与质心匹配来检索特征，再用空间掩码干预检验其解码方向。在两个模型家族、五个层位的 150 个 SAE，以及包含 100 个目标概念（各有十种语境）的基准上，高重建保真度与低字典利用率可以同时存在；对比检索比直接检索带来更大的区域增益。
- 方法: 用 SigLIP 2 视觉质心检索 DiT 中的 SAE 特征，并以不同强度做掩码解码方向干预。
- 注: 非开放许可；演示页面可以访问，但没有可用图片。卡片以文字呈现。
- 论文: https://arxiv.org/abs/2609.39625 (arXiv preprint)
- 页面: https://jiahaozhang-public.github.io/d-scope/
- 演示: https://jiahaozhang-public.github.io/d-scope/

#### MI-MIDI 2: From Observation to Control with Sparse Autoencoders in Text-to-MIDI Generation — Jakub Poćwiardowski, Mateusz Modrzejewski (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语音与音频模型, 语言模型
- 核心想法: 对“音乐发现”这一承诺的严格检验：哪些被命名的特征真的能引导音乐？
- 内容: 这是一套端到端的流程：在文本生成 MIDI 的模型（text2midi 和 MIDI-LLM）中发现稀疏自编码器特征，并检验对特征的解释能否预测控制效果，同时设置了音符密度校正、匹配的未激活片段和置换校准等对照。一个描述为“合成器主音”音色的特征，在预先设定的确认实验和新提示的复现实验中都引入了该音色；按密度校正相关性选出的特征整体上让目标指标略有偏移，而按原始相关性选出的特征则没有。
- 方法: 在文本生成 MIDI 的 Transformer 上训练 SAE，基于相关性和描述筛选候选特征，再做受控干预并在生成的 MIDI 中测量效果。
- 注: 一个有益的纠偏：基于观察的标签对控制效果的预测力很弱。论文附有包含 MIDI、钢琴卷帘和音频示例的特征图集。
- 论文: https://arxiv.org/abs/2610.32007 (arXiv preprint)
- 页面: https://arxiv.org/abs/2610.32007
- 演示: https://jpocwiar.github.io/MI-MIDIv2-Demo/

#### SAeUron: Interpretable Concept Unlearning in Diffusion Models with Sparse Autoencoders — Bartosz Cywiński, Kamil Deja (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 想让模型忘掉一种风格，就找到对应的特征并把它关掉。
- 内容: 在文生图扩散模型多个去噪时间步的激活上无监督地训练稀疏自编码器，可以得到对应具体概念与风格的稀疏、可解释特征。选中并屏蔽这些特征即可去除不想要的内容：SAeUron 在 UnlearnCanvas 的概念与风格遗忘基准上超过现有方法，在 I2P 上有效去除裸露内容，一个 SAE 就能同时去除多个概念，并能抵御对抗攻击。
- 方法: 在 Stable Diffusion 各时间步的交叉注意力块激活上训练 SAE，按重要性评分选择特征，并在推理时消融。
- 注: 论文以安全（遗忘）为目标，但同一批特征里也有“卡通”之类的绘画风格，可用于美学控制。
- 论文: https://arxiv.org/abs/2501.18052 (ICML 2025 (PMLR 267))
- 页面: https://proceedings.mlr.press/v267/cywinski25a.html
- 代码: https://github.com/cywinski/SAeUron

#### Concept Steerers: Leveraging K-Sparse Autoencoders for Test-Time Controllable Generations — Dahye Kim, Deepti Ghadiyaram (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型, 多模态模型
- 核心想法: 从文字那一侧引导图像：为提示词的真实含义建一本稀疏词典。
- 内容: 在扩散模型的文本嵌入上训练 k-稀疏自编码器，可以找到可解释的单义概念，并在测试时用它们把生成推离或推向某个概念（例如裸露），或者加入新的概念（例如某种摄影风格）。该方法无需重新训练，也不需要 LoRA 适配器，不安全概念去除效果提升 20.01%，能够操纵风格，速度约为此前最佳方法的 5 倍。
- 方法: 在文本编码器嵌入上训练 k-SAE，推理时加上按比例缩放的特征方向来引导 Stable Diffusion 和 FLUX。
- 论文: https://arxiv.org/abs/2501.19066 (arXiv preprint)
- 页面: https://steerers.github.io/
- 代码: https://github.com/kim-dahye/steerers

#### Activation Patching for Interpretable Steering in Music Generation — Simone Facchiano, Giorgio Strano, Donato Crisostomi, Irene Tallini, … et al. (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: “更明亮”和“更快”是音乐模型内部可以拧动的方向。
- 内容: 作者称这是首个在大型音频模型中研究潜在方向向量、用以连续控制音乐属性的工作。他们在 MusicGen 上用精选提示集的均值差，为速度（快/慢）和音色（明亮/暗淡）等二元概念计算引导向量，再按比例注入中间激活，在保持音质的同时调节这些特征；论文比较了不同的注入策略，并找出影响最大的层。
- 方法: 用对比提示集的均值差得到引导向量，按系数逐层注入 MusicGen 残差流。
- 论文: https://arxiv.org/abs/2504.04479 (arXiv preprint)
- 页面: https://arxiv.org/abs/2504.04479

#### Genre Controlled Music Generation via Activation Steering — Swathi Narashiman, Pranay Mathur, Dipanshu Panda, Jayden Koshy Joe, … et al. (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 模型内部的流派分类器，同时也是一个流派旋钮。
- 内容: 作者在 MusicGen 的残差流上训练线性探针，再用探针权重在推理时引导残差流，实现对流派的细粒度控制，目标是精确地融合多种音乐元素。他们把激活引导看作一种人可以掌控的交互方式，用于人机共创的音乐生成，并公开了音频样例。
- 方法: 在 MusicGen 残差激活上训练流派线性探针，推理时把探针权重作为引导向量加入。
- 注: 早期版本题为《Fine-Grained control over Music Generation with Activation Steering》。论文唯一的插图是相似度矩阵。
- 论文: https://arxiv.org/abs/2506.10225 (arXiv preprint)
- 页面: https://arxiv.org/abs/2506.10225

#### EmoSteer-TTS: Fine-Grained and Training-Free Emotion-Controllable Text-to-Speech via Activation Steering — Tianxin Xie, Shan Yang, Chenxing Li, Dong Yu, … Li Liu (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 不重新训练任何东西，就能把一个声音从平静滑向悲伤再滑向愤怒。
- 内容: 作者发现，修改流匹配文本转语音模型中的一部分内部激活，就能改变语音的情绪色彩。他们据此构建了一种无需训练的方法，包括激活提取、情绪词元搜索和推理时引导，实现对情绪的连续控制（转换、插值和消除）。该方法可接入 F5-TTS、CosyVoice2、E2-TTS 等预训练模型，并用一个说话人多样的情绪语音数据集来推导引导向量。
- 方法: 从流匹配 TTS Transformer 的激活差中得到情绪引导向量，在推理时作用于选中的词元。
- 论文: https://arxiv.org/abs/2508.03543 (arXiv preprint)
- 页面: https://emosteer-tts-demo.pages.dev/
- 演示: https://emosteer-tts-demo.pages.dev/

#### Steering Autoregressive Music Generation with Recursive Feature Machines — Daniel Zhao, Daniel Beaglehole, Taylor Berg-Kirkpatrick, Julian McAuley, … et al. (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 在音乐模型里找到“升 C”的方向，然后像演奏乐器一样演奏这个模型。
- 内容: MusicRFM 借助递归特征机（Recursive Feature Machines）在 MusicGen 的隐藏状态中找到对应音符、和弦等音乐属性的可解释“概念方向”，并在生成时把它们注入回去，支持随时间变化的调度和同时施加多个属性。它把生成目标音符的准确率从 0.23 提高到 0.82，而对文本提示的遵从度与未引导时相差约 0.02 以内。
- 方法: 在 MusicGen 隐藏状态上训练轻量 RFM 探针得到概念方向，推理时直接注入，无需逐步优化。
- 论文: https://arxiv.org/abs/2510.19127 (ICLR 2026)
- 页面: https://iclr.cc/virtual/2026/poster/10009852
- 演示: https://musicrfm.github.io/controllable-music-rfm/
- 代码: https://github.com/astradzhao/music-rfm

#### Concept Sliders: LoRA Adaptors for Precise Control in Diffusion Models — Rohit Gandikota, Joanna Materzynska, Tingrui Zhou, Antonio Torralba, … David Bau (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 给每个概念一个滑杆，然后滑动它。
- 内容: 概念滑杆是扩散模型中的一个低秩参数方向，只改变一种属性，同时尽量不干扰其他属性；只需几条提示词或几张示例图就能创建。天气、年龄、风格、表情等滑杆可以组合并连续调节，可以把 StyleGAN 的潜变量迁移过来以表达难以用语言描述的视觉概念，还能帮助修复 Stable Diffusion XL 中的物体变形和畸形的手。
- 方法: 用引导式得分目标（或图像对）训练 LoRA 适配器，使适配器强度沿某一概念推动生成。
- 注: 滑杆是根据用户选定的提示词训练出来的，而不是自动发现的；后续的 SliderSpace（gandikota-2025-sliderspace）才是“发现”版本。
- 论文: https://arxiv.org/abs/2311.12092 (ECCV 2024)
- 页面: https://sliders.baulab.info/
- 代码: https://github.com/rohitgandikota/sliders

#### Interpreting the Weight Space of Customized Diffusion Models — Amil Dravid, Yossi Gandelsman, Kuan-Chieh Wang, Rameen Abdal, … et al. (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 把整个模型当作一个空间里的点，在其中行走，就能得到新的模型。
- 内容: 作者微调了 6 万多个扩散模型，每个模型都植入了一个不同人物的身份，并把这些权重所在的流形建模为一个子空间，称为 weights2weights。从中采样会得到一个编码全新身份的模型；其中的线性方向可以编辑身份（例如加上胡子）；把单张图像（哪怕是一幅画）反演到这个空间，就能把一个逼真的身份编码进模型。这些线性性质也适用于其他视觉概念。
- 方法: 对 6 万多个经 LoRA 个性化的 Stable Diffusion 权重做 PCA，用线性分类器找编辑方向，并用投影做反演。
- 注: NeurIPS 2024。同样与权重空间领域相关。
- 论文: https://arxiv.org/abs/2406.09413 (NeurIPS 2024)
- 视频: https://www.youtube.com/watch?v=95raWv_k08c
- 页面: https://snap-research.github.io/weights2weights/
- 代码: https://github.com/snap-research/weights2weights

#### Interpreting the Latent Space of GANs for Semantic Face Editing — Yujun Shen, Jinjin Gu, Xiaoou Tang, Bolei Zhou (2020)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 属性就是一个方向：越过那条线，脸就变老了。
- 内容: InterFaceGAN 发现，训练良好的人脸 GAN 的潜码在线性变换后就是解耦的表征，性别、年龄、表情、眼镜和姿态等属性各自对应一个分隔超平面。沿超平面的法向移动即可编辑人脸，子空间投影能把纠缠的属性分开；这些方向还能修复 GAN 的瑕疵，并结合 GAN 反演来编辑真实照片。
- 方法: 在由属性分类器标注的潜码上训练线性 SVM，沿超平面法向编辑，并用条件子空间投影去耦。
- 论文: https://arxiv.org/abs/1907.10786 (CVPR 2020)
- 视频: https://www.youtube.com/watch?v=uoftpl3Bj6w
- 页面: https://genforce.github.io/interfacegan/
- 代码: https://github.com/genforce/interfacegan

#### Rewriting a Deep Generative Model — David Bau, Steven Liu, Tongzhou Wang, Jun-Yan Zhu, … Antonio Torralba (2020)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 不是编辑一张图，而是改写模型的规则，让它此后生成的每张图都遵循新规则。
- 内容: 提出一个新问题：改写生成模型中编码的某条具体规则，例如马头或教堂穹顶长什么样。作者把网络中的一层看作线性联想记忆，只修改其中一个条目。配套界面让用户以复制、粘贴、点选上下文的方式交互式地改写模型规则；在多个数据集上，该方法优于普通微调和编辑迁移基线。
- 方法: 把 StyleGAN2 的一个卷积层视为键–值联想记忆，对其做受约束的低秩更新。
- 注: 项目网站 rewriting.csail.mit.edu 在 2026-12-21 访问超时，因此改用代码库和作者视频。
- 论文: https://arxiv.org/abs/2007.15646 (ECCV 2020)
- 视频: https://www.youtube.com/watch?v=i2_-zNqtEPk
- 页面: https://github.com/davidbau/rewriting
- 代码: https://github.com/davidbau/rewriting

### 在潜空间中探索新作品

通过插值、杂交育种、地图与乐器，在模型空间中漫游，找到没人要求过的声音与图像。

#### Probing Latent Space Interactions with Real-time Generative Audio Models Through a Physical Controller — Domenico Stefani, Francesco Ardan Dal Rì, Luca Turchet (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 把潜空间当作乐器的演奏面，而不是藏起来的实现细节。
- 内容: 一个可触摸、可重新配置的控制器，作为设计探针，用来研究“探索潜空间”与“能回到某个声音”之间的权衡。它配合三个实时模型展示：RAVE（不透明的高维潜变量）、MT-GEN_DDSP（带有标注音色簇的潜空间）和 GrooveTransformer（节奏型）；每个模型都有专门的传感器-潜空间映射与视觉反馈，从带交互热图的三维穿行，到由音频描述子引导的导航。
- 方法: 一个可更换映射与视觉反馈的物理控制器，用于三个生成模型；以设计探针的方式展示用例。
- 论文: https://nime.org/proceedings/2026/nime2026_58.pdf (NIME 2026)
- 页面: https://nime.org/web_archive/2026/proceedings/357.html

#### Latent Terrain: Adapting Neural Audio Autoencoders as Design Materials in NIME — Shuoyang Jasper Zheng, Keigo Yoshida, Nico García-Peguinho, Jiatong Liu, … Nick Bryan-Kinns (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 把模型的潜空间变成一片地形，可以在上面画路径、演奏。
- 内容: Latent Terrain 是一个 Max/MSP 工具包，把神经音频自编码器（如 RAVE，或 Stable Audio Open 中的自编码器）的潜空间裁剪成一个低维、基于语料的声音空间，可以实时在其中行走。这篇 NIME 2026 论文介绍了它的设计，以及四位艺术家-研究者用它做出的乐器作品集。
- 方法: 用小型 MLP 把控制空间的轨迹与编码得到的潜空间轨迹配对（仅用解码器的潜空间漫游），配合 nn~ 外部对象运行；与四位 NIME 创作者开展基于实践的研究。
- 注: 配套章节：《Explainable AI through the Lens of Material Agency》（arXiv:2607.23309，CC BY 4.0），讲述围绕该工具包建立社区的经验。
- 论文: https://arxiv.org/abs/2611.07210 (NIME 2026)
- 视频: https://www.youtube.com/watch?v=_WH9rb6IQ5E
- 页面: https://jasper-zheng.github.io/nn_terrain/

#### Latent Lineages — Joel Simon (2025)
- 类型: 艺术作品与装置 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 一张被成千上万陌生人在潜空间里共同育种的图像，它的家谱。
- 内容: 一组版画，画出单张 Artbreeder 图像的完整谱系网络：每个节点是一次迭代，每条边是一次亲代到子代的变化，跨越成千上万次协作变换。作品于 2025 年巴塞尔艺术展期间在 Automata Gallery 展出，把多年来众人对 GAN 潜空间的探索，变成一张图像与创作方法如何演化的地图。
- 方法: 对单张 Artbreeder 图像的亲子记录做网络布局（如 sfdp、neato）。
- 注: 艺术家页面给出了展览信息，但没有写创作日期和版数。
- 页面: https://www.joelsimon.net/latent-lineages

#### PromptMap: An Alternative Interaction Style for AI-Based Image Generation — Krzysztof Adamkiewicz, Paweł W. Woźniak, Julia Dominiak, Andrzej Romanowski, … Stanislav Frolov (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型, 语言模型
- 核心想法: 用一张“模型能画出什么”的地图，代替空白的提示框。
- 内容: PromptMap 的用户不必从零写提示词，而是在一张可缩放的地图上浏览一大批由 LLM 生成的合成提示及其图像，地图按语义相似度把图像分组。在一项组间在线研究（60 人）和一项质性研究（12 人）中，这张地图帮助不熟悉提示词的人找到样例，写出能得到满意图像的提示。
- 方法: 用 LLM 递归扩展概念，构建大规模提示-图像集合；按语义嵌入布局并支持语义缩放；开展线上与实验室用户研究。
- 注: 不要与另一个同名系统混淆：Guo 等人 2025 年的 PromptMap（arXiv:2510.02814）可视化的是文生图探索过程的历史。
- 论文: https://arxiv.org/abs/2503.09436 (IUI 2025)
- 页面: https://arxiv.org/abs/2503.09436

#### Magenta RealTime (Live Music Models) — Lyria Team (Google DeepMind / Magenta), Antoine Caillon, Brian McWilliams, … et al. (2025)
- 类型: 模型 · 状态: 预印本 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 像演奏乐器一样演奏模型：推子混合的是风格空间里的点，音乐随之而动。
- 内容: 一个开放权重的“现场音乐模型”：8 亿参数的 Transformer，在约 19 万小时的版权音乐库上训练，以两秒为单位持续生成音乐，同时由演奏者实时驾驭。它的风格控制是文本或音频提示的 MusicCoCa 嵌入的加权平均，因此实时混合提示，就是让音乐在一个文本与音频共享的嵌入空间中移动；它能在免费的 Colab TPU 上以 1.6 的实时系数运行。
- 方法: 基于音频编解码器 token 的自回归 Transformer，以风格嵌入（文本/音频的 MusicCoCa 嵌入加权平均）为条件，音频上下文为 10 秒。
- 注: 论文为《Live Music Models》（arXiv:2508.04651），同时介绍了 API 模型 Lyria RealTime。权重以宽松许可加附加条款发布。Antoine Caillon 也是 RAVE 的第一作者。
- 论文: https://arxiv.org/abs/2508.04651 (arXiv preprint)
- 视频: https://www.youtube.com/watch?v=vHIf2UKXmp4
- 页面: https://magenta.tensorflow.org/magenta-realtime

#### Latent Diffusion : Multi-Dimension Stable Diffusion Latent Space Explorer — Zhihua Zhong, Xuanyang Huang (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 把 GAN 式的潜空间漫游带回扩散模型，并找到它的空间在哪里不再有意义。
- 内容: 扩散模型缺少艺术家在 GAN 时代熟悉的潜向量操控；这个框架在 Stable Diffusion 的去噪过程中加入可定制的潜空间运算，作用于概念表征与空间表征。作者用两件作品来展示：Infinitepedia（生物与百科页面的概念融合）和 Latent Motion，并报告潜空间中既有有语义的区域，也有无意义的区域。
- 方法: 在 Stable Diffusion 采样循环中注入逐查询的概念潜变量运算与条件向量操控。
- 论文: https://arxiv.org/abs/2509.22038 (arXiv preprint)
- 页面: https://arxiv.org/abs/2509.22038

#### Exploring gestural affordances in audio latent space navigation — Shuoyang Jasper Zheng, Anna Xambó Sedó, Nick Bryan-Kinns (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语音与音频模型, 人类
- 核心想法: 当潜空间变成一张可以画的平面，音乐人会为它发明新的手势。
- 内容: 一项工作坊研究：用一件 AI 增强乐器，以手写笔在平板上导航神经音频模型的潜空间。十八位音乐人尝试了开放式手势并创作了图形乐谱；作者分析了音乐人对发声手势的感知如何塑造他们的演奏技巧，以及他们在“潜在地形”中发现了哪些新的手势可供性。
- 方法: 手写笔-平板数字乐器，把二维笔迹映射为神经音频自编码器的潜空间轨迹；18 位音乐人参加工作坊，分析其乐谱与质性资料。
- 论文: https://doi.org/10.3389/fcomp.2025.1575202 (Frontiers in Computer Science 7) doi:10.3389/fcomp.2025.1575202
- 页面: https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2025.1575202/full

#### Neutone Morpho — Neutone (2024)
- 类型: 工具与方法 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 一款把潜变量本身交到音乐人手里的商业插件。
- 内容: 一款实时“音色变形”插件：自编码器分析输入音频，用训练模型的音色重新合成，同时保留演奏的轮廓。四个宏旋钮（如“Serendipity”）设定整体行为，实验性的 Micro 视图则直接暴露 6 个以上的潜变量，演奏者可以偏移、缩放它们来引导输出；用户还能训练自己的模型。
- 方法: 在 DAW 插件中做编码器-解码器式音色迁移；宏控制映射到潜在的“Morpho Modifiers”；通过在线后台训练自定义模型。
- 注: Neutone 由 Qosmo 发起，现为 Neutone Inc.。发布年份（2024）来自第三方列表；潜变量控制见 Morpho 使用手册。手册没有说明模型是否基于 RAVE。
- 视频: https://www.youtube.com/watch?v=CI79qnstFN0
- 页面: https://neutone.jp/morpho

#### Stacco: Exploring the Embodied Perception of Latent Representations in Neural Synthesis — Nicola Privato, Victor Shepardson, Giacomo Lepri, Thor Magnusson (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语音与音频模型, 人类
- 核心想法: 用磁铁去触摸潜空间：双手学会每个维度意味着什么。
- 内容: Stacco 是一件乐器：在一块装有四个磁性吸引子的木板上移动磁性物体，来演奏神经音频模型（RAVE）的潜参数。作者比较了用相同数据、不同随机种子训练的模型，尝试让音频到潜空间的映射更一致，提出把一个模型的潜空间“缝合”到另一个上，并通过用户研究考察演奏者如何在具身实践中感知这些差异。
- 方法: 四个三轴磁力计提供八路连续控制，映射到 RAVE 的潜维度；比较随机种子、对齐并缝合潜空间；开展用户研究。
- 注: 同届 NIME 2024 的音乐作品《Magnetologues》用 Stacco 演奏多个叠加的 RAVE 模型。
- 论文: https://nime.org/proc/nime2024_62/ (NIME 2024)
- 视频: https://www.youtube.com/watch?v=AJpuVTn_tPM
- 页面: https://nime.org/proc/nime2024_62/

#### MusicFX DJ — Google DeepMind, Google Labs, with Jacob Collier (2024)
- 类型: 工具与方法 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 一台 DJ 混音台，它的通道不是曲目，而是概念。
- 内容: 一个面向公众的工具，让玩家把音乐概念当作文本提示混在一起，生成全新的音乐：滑杆为每个提示加权，模型按权重混合提示嵌入，同时实时输出 48 kHz 立体声。玩家还可以加减乐器、改变质感、调性和速度；2024 年 10 月的版本与 Jacob Collier 合作开发，现在由 Lyria RealTime 驱动。
- 方法: 把离线音乐模型改造成流式生成：根据之前的音频和当前加权混合的提示嵌入生成下一段；输出带 SynthID 水印。
- 注: 以上为 Google DeepMind 的产品介绍；MusicFX DJ 没有单独的技术论文。其底层模型家族见《Live Music Models》（参见 Magenta RealTime 条目）。
- 视频: https://www.youtube.com/watch?v=y7gKlzvg8xk
- 页面: https://deepmind.google/discover/blog/new-generative-ai-tools-open-the-doors-of-music-creation/

#### GANzilla: User-Driven Direction Discovery in Generative Adversarial Networks — Noyan Evirgen, Xiang 'Anthony' Chen (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 像浏览搜索结果一样浏览 GAN 的方向，逐步收拢到你想要的那一个。
- 内容: GANzilla 不用算法去提取 GAN 的编辑方向，而是让用户用经典的“分散/聚集”方法自己去发现：工具把候选方向聚成簇、以缩略图展示，用户聚集喜欢的簇，再把它们分散成新的簇。在 12 名参与者的研究中，用户既找到了与给定样例匹配的方向，也找到了满足开放目标（如让人脸更开心）且因人而异的方向。
- 方法: 在 StyleGAN2 中对采样得到的潜空间方向簇做迭代的分散/聚集，可选区域高亮；开展封闭式与开放式用户研究（12 人）。
- 论文: https://doi.org/10.1145/3526113.3545638 (UIST 2022) doi:10.1145/3526113.3545638
- 页面: https://arxiv.org/abs/2207.08320

#### Riffusion — Seth Forsgren, Hayk Martiros (2022)
- 类型: 模型 · 方式: 计算机内 · 系统: 语音与音频模型, 视觉模型
- 核心想法: 用图像模型做音乐：画出频谱图，再在提示词之间滑动。
- 内容: 一个业余项目：用带文字描述的短音频频谱图，微调 Stable Diffusion v1.5 图像模型，让一个画图的模型来作曲。它的实时应用在起始与结束两个提示词（以及种子图像）之间插值，生成从一种风格漂移到另一种风格的连续音乐。
- 方法: 在带描述的频谱图上微调 Stable Diffusion v1.5；带图像条件的提示词插值；频谱图到音频的转换。
- 注: 开源仓库（riffusion-hobby）已不再维护，riffusion.com 现在跳转到另一个产品。
- 页面: https://github.com/riffusion/riffusion-hobby
- 代码: https://github.com/riffusion/riffusion-hobby
- 数据: https://huggingface.co/riffusion/riffusion-model-v1

#### Emergent Rhythm — Real-time AI Generative DJ Set — Nao Tokui (Qosmo) (2022)
- 类型: 表演与音乐会 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 一位 DJ，混的不是曲目，而是模型潜空间里的方向。
- 内容: 一场视听 DJ 演出，音乐不是从唱片里播放，而是现场生成的。用不同声源的频谱图训练的 StyleGAN 模型生成循环片段，再由 MelGAN 转成音频；徳井直生（Nao Tokui）沿 GANSpace 在潜在风格空间中找到的方向移动来驾驭它们，实时音色迁移又把声音变成佛教诵经等人声。首演于东京 MUTEK.JP（2022 年 12 月 8 日），之后在 Sónar+D、Digital Art Zurich 和 NeurIPS 2023 演出。
- 方法: 在频谱图上训练 StyleGAN，配合 MelGAN 声码器；用 GANSpace（PCA）在风格空间中找到的方向作为现场控制；视觉部分由 Stable Diffusion 生成（超过一百万张图像）。
- 注: Qosmo AI DJ Project 的第三部分。相关研究：Tokui，《Can GAN originate new electronic dance music genres?》（arXiv:2011.13062）。
- 视频: https://vimeo.com/803748040
- 页面: https://qosmo.jp/en/art/emergent-rhythm-ai-dj-project-ver3

#### RAVE: A variational autoencoder for fast and high-quality neural audio synthesis — Antoine Caillon, Philippe Esling (2021)
- 类型: 模型 · 状态: 预印本 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 一个足够小、足够快的声音模型，它的潜维度在舞台上直接变成了旋钮。
- 内容: IRCAM ACIDS 团队的 RAVE（实时音频变分自编码器）能生成 48 kHz 音频，在笔记本 CPU 上比实时快 20 倍。训练后对潜空间的分析可以在重建保真度与紧凑度之间取舍，留下少数可以直接驱动的潜维度；配合 Max/MSP 和 Pure Data 的 nn~ 外部对象，它成了潜空间乐器与音色迁移的标准引擎。
- 方法: 在原始波形上分两阶段训练多频带 VAE（先表征学习，再对抗微调）；训练后对潜空间做类似 PCA 的分析。
- 注: 本栏后面的许多条目（Stacco、Latent Terrain、Neutone Morpho 一类插件、各种 NIME 乐器）都建立在 RAVE 之上。
- 论文: https://arxiv.org/abs/2111.05011 (arXiv preprint)
- 视频: https://www.youtube.com/watch?v=dMZs04TzxUI
- 页面: https://github.com/acids-ircam/RAVE
- 代码: https://github.com/acids-ircam/RAVE

#### Introducing Latent Timbre Synthesis — Kıvanç Tatar, Daniel Bisig, Philippe Pasquier (2020)
- 类型: 工具与方法 · 状态: 预印本 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 选两段录音，演奏它们之间乃至之外的声音。
- 内容: 一种开源合成方法，让作曲家和声音设计师利用 VAE 学到的音频帧潜空间，在多个声音的音色之间插值，甚至外推。它附带一个可用的图形界面程序 interpolate_two，用来探索任意两段音频之间的音色，并比较了两种 VAE 架构。
- 方法: 在常数 Q 变换（CQT）帧上训练 VAE；在潜空间中逐帧插值与外推，再经逆 CQT 解码；前端为 Max 图形界面。
- 论文: https://arxiv.org/abs/2006.00408 (arXiv preprint)
- 页面: https://arxiv.org/abs/2006.00408

#### Latent Compass: Creation by Navigation — Sarah Schwettmann, Hendrik Strobelt, Mauro Martino (2020)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 让艺术家在图像中指认一种感受，再在潜空间里找到能把它带到任何地方的方向。
- 内容: 一篇短论文和一个工具，把创作者放进 GAN 方向搜索的回路中。它不靠分类器寻找预设的方向，而是让用户标出自己感知到的视觉效果，由工具在潜空间里找到产生该效果的方向；这个“罗盘方位”随后可以用到其他场景上，既可作用于整个场景，也可作用于细节。
- 方法: 根据用户挑选的图像集合，在 GAN 潜空间中进行人在回路的方向发现；在网页界面中实时施加变换。
- 注: 被 NeurIPS 2020 创造力与设计机器学习研讨会接收（3 页）。论文中给出的演示域名（latentcompass.com）现已跳转到别处。
- 论文: https://arxiv.org/abs/2012.14283 (NeurIPS 2020 Workshop on Machine Learning for Creativity and Design)
- 页面: https://arxiv.org/abs/2012.14283

#### Latent Space Cartography: Visual Analysis of Vector Space Embeddings — Yang Liu, Eunice Jun, Qisheng Li, Jeffrey Heer (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 把潜空间当作未知的领土：勘测它，为它的方向命名，再核对地图。
- 内容: 华盛顿大学 Interactive Data Lab 的一个可视分析系统，用于“潜空间制图”：在模型的潜空间中寻找、绘制并比较有意义的语义维度。作者从文献调研中提炼出工作流程，构建了在点群之间定义和验证属性向量的工具，并用三个案例检验，其中包括比较图像生成模型的不同潜空间变体。
- 方法: 对嵌入做交互式投影并提供属性向量工具；案例涵盖图像生成、癌症转录组与词嵌入基准。
- 论文: https://doi.org/10.1111/cgf.13672 (Computer Graphics Forum (EuroVis 2019) 38(3)) doi:10.1111/cgf.13672
- 视频: https://www.youtube.com/watch?v=war0DRbRGNE
- 页面: https://idl.uw.edu/papers/latent-space-cartography
- 代码: https://github.com/uwdata/latent-space-cartography

#### Mosaic Virus — Anna Ridler (2019)
- 类型: 艺术作品与装置 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 让市场来驱动在一朵花的潜空间中的漫游。
- 内容: 一件三屏 GAN 生成视频装置，每块屏幕上是一朵郁金香：比特币价格上涨时花瓣条纹变多，下跌时变成单色。GAN 用 Ridler 亲手标注的郁金香照片数据集（Myriad (Tulips)）训练，市场数据决定生成器走向哪里，把 17 世纪 30 年代的郁金香泡沫与加密货币投机连在一起。
- 方法: 在自建、带标注的郁金香照片数据集上训练 GAN；用实时比特币价格数据控制条纹特征来生成。
- 注: 2018 年先有单屏版本，此处为 2019 年三屏版本。艺术家页面描述了比特币与条纹的对应，但没有说明潜空间层面的机制。
- 页面: https://annaridler.com/works/mosaic-2019

#### GANSynth: Adversarial Neural Audio Synthesis — Jesse Engel, Kumar Krishna Agrawal, Shuo Chen, Ishaan Gulrajani, … Adam Roberts (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 一个潜向量对应一种音色：固定它就是一件稳定的乐器，移动它，乐器就在演奏中变化。
- 内容: 一个用单个潜向量并行生成整个音符的 GAN，在 NSynth 上训练，建模对数幅度与瞬时频率。音高与音色可以分开控制，于是能在整首曲子里保持音色不变，也能在演奏时让音色沿潜空间滑动；Magenta 报告其速度约为标准 WaveNet 的 5 万倍。
- 方法: 在 NSynth 上训练频谱域的 Progressive GAN（对数幅度与瞬时频率）；用巴赫《第一号无伴奏大提琴组曲》前奏曲演示音色插值。
- 论文: https://arxiv.org/abs/1902.08710 (ICLR 2019)
- 页面: https://magenta.tensorflow.org/gansynth
- 代码: http://goo.gl/magenta/gansynth-code

#### Universal audio synthesizer control with normalizing flows — Philippe Esling, Naotake Masuda, Adrien Bardet, Romeo Despres, Axel Chemla--Romeu-Santos (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 不再拧上百个旋钮：在合成器声音的地图里移动，让模型去设置旋钮。
- 内容: FlowSynth 为一台商用合成器的全部声音能力学习一个有组织的潜在音频空间，并建立从该空间到合成器参数的可逆映射。于是同一个模型既能从音频反推预设，又能把潜维度学成宏控制，还能让声音设计师在音频空间中移动来探索预设；论文还介绍了在 Ableton Live 中的实时实现。
- 方法: 用 VAE 构建音频空间，再用归一化流（“解耦流”）把潜空间中的点映射到合成器参数。
- 论文: https://arxiv.org/abs/1907.00971 (DAFx 2019)
- 页面: https://arxiv.org/abs/1907.00971

#### Ganbreeder / Artbreeder — Joel Simon (2018)
- 类型: 工具与方法 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 建在 GAN 之上的 Picbreeder：一群人在潜空间里为图像育种。
- 内容: Joel Simon 的“发现图像的协作艺术工具”，名字致敬 Picbreeder：由 BigGAN（后来还有 StyleGAN）生成的图像可以“生孩子”、与其他图像混合，并通过链接分享，于是整个社区一起在 GAN 的潜空间里漫游。它 2018 年以 Ganbreeder 之名上线，后来发展为 Artbreeder，是很多人第一次亲手接触 AI 图像生成。
- 方法: 在 BigGAN/StyleGAN 模型中让图像“生孩子”、与其他图像混合；每张图都有链接和谱系，别人可以接着育种。
- 注: 页面描述了育种与混合，但没有细讲潜空间运算；Artbreeder 的 About 页写明使用 BigGAN 与 StyleGAN，并致谢 Studio Morphogen。另见 Simon 的版画系列 Latent Lineages（2025）。
- 页面: https://www.joelsimon.net/ganbreeder
- 演示: https://www.artbreeder.com/

#### Beat Blender — Torin Blankensmith, Kyle Phillips, with the Magenta team (2018)
- 类型: 演示 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 画一条路径，就听到节拍沿着它变化：节奏成了可以走过的地方。
- 内容: 一个基于 MusicVAE 的浏览器实验：鼓点位于一个由网络学到的空间中（该网络用 380 多万个鼓型训练），玩家拖动圆点或画出一条路径在其间移动，一路听到节拍渐变。它与 Melody Mixer、Latent Loops 一起随 MusicVAE 博文发布。
- 方法: 在浏览器中运行 MusicVAE 鼓模型（Magenta.js）；以鼓型之间的潜空间插值张成一个二维网格。
- 注: Experiments 页面本身没有写出 MusicVAE；两者的关联来自 Magenta 的 MusicVAE 博文，其中把 Beat Blender 列为演示之一。
- 页面: https://experiments.withgoogle.com/beat-blender
- 演示: https://experiments.withgoogle.com/ai/beat-blender/view/

#### A Hierarchical Latent Vector Model for Learning Long-Term Structure in Music — Adam Roberts, Jesse Engel, Colin Raffel, Curtis Hawthorne, Douglas Eck (2018)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 乐谱的调色板：在模型空间里混合两段旋律，中间的每一步听起来都还是音乐。
- 内容: MusicVAE 是一个带层级解码器的循环变分自编码器，学习旋律、鼓型和多乐器乐谱的潜空间。Magenta 称之为乐谱的“调色板”：在潜空间中移动，可以把一段低音线渐变成一段旋律，中间的每一步依然是音乐；加上一个属性向量（例如音符密度），就能以模型学到的方式改变旋律。
- 方法: 面向音符序列的层级循环 VAE；潜空间插值与属性向量运算；同时发布了 TensorFlow.js 演示（Beat Blender、Melody Mixer、Latent Loops）。
- 论文: https://arxiv.org/abs/1803.05428 (ICML 2018)
- 视频: https://www.youtube.com/watch?v=G5JT16flZwM
- 页面: https://magenta.tensorflow.org/music-vae

#### NSynth Super — Google Magenta, Google Creative Lab (2018)
- 类型: 设备与产品 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 一台合成器，它的旋钮不是振荡器，而是一个学习得到的声音空间的四个角。
- 内容: 一件开源硬件乐器，把 NSynth 的潜空间放到了手指底下。四个旋钮各选一个源声音，手指在触摸屏上滑动，就在它们之间移动；项目录制了 16 个源声音、每个 15 个音高，让音乐人探索由 NSynth 生成的 10 万多个声音，每一个都融合了四个源声音的特质。
- 方法: 用 NSynth 预先生成四个源嵌入之间各点的声音，通过触摸屏和旋钮探索；基于 TensorFlow 与 openFrameworks 构建，可由任何 MIDI 设备演奏。
- 注: 电路图、代码与设计模板都在 GitHub 上（googlecreativelab/open-nsynth-super）。
- 视频: https://www.youtube.com/watch?v=0fjopD87pyw
- 页面: https://nsynthsuper.withgoogle.com/
- 代码: https://github.com/googlecreativelab/open-nsynth-super

#### Generative timbre spaces: regularizing variational auto-encoders with perceptual metrics — Philippe Esling, Axel Chemla--Romeu-Santos, Adrien Bitton (2018)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语音与音频模型, 人类
- 核心想法: 一个按人类听觉塑形的潜空间，在其中行走，听起来就像在我们感知到的音色之间移动。
- 内容: 音乐心理学中的经典“音色空间”依据听者的相异度评分排列乐器，但不能合成声音。这篇论文训练 VAE，用这些感知评分来约束其潜空间，使空间既保留人类感知到的音色关系，又能把其中任何一点变成声音；论文把新乐器放进这个空间，并生成乐器之间的路径。
- 方法: 在频谱变换上训练 VAE（NSGT 效果最好），用正则项把感知相异度距离施加到潜空间上；沿潜空间路径做基于音频描述子的合成。
- 论文: https://arxiv.org/abs/1805.08501 (DAFx 2018)
- 页面: https://arxiv.org/abs/1805.08501

#### Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders — Jesse Engel, Cinjon Resnick, Adam Roberts, Sander Dieleman, … Karen Simonyan (2017)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 不是把两件乐器混在一起，而是在模型的空间里从一件走向另一件，听见介于两者之间的乐器。
- 内容: Google Magenta 与 DeepMind 在原始音频上训练了一个 WaveNet 式自编码器，并发布了 NSynth 数据集（约 30 万个音符，来自约 1000 件乐器）。编码器每 512 个采样点把声音压缩成一个 16 维嵌入；论文表明，这个学到的流形可以在乐器之间“变形”：在嵌入空间里插值，而不是直接混合两段音频，会得到兼具两者特质的新音色。
- 方法: 在 NSynth 音符数据集上训练带时间嵌入的 WaveNet 自编码器；对两个音符的嵌入做插值，再解码回音频。
- 注: 这条“潜在音色”脉络的源头，之后有 NSynth Super、GANSynth 与 RAVE。配图取自 Magenta 博客（arXiv 论文本身不是开放授权）。
- 论文: https://proceedings.mlr.press/v70/engel17a.html (ICML 2017 (PMLR 70))
- 页面: https://magenta.tensorflow.org/nsynth
- 数据: https://magenta.tensorflow.org/datasets/nsynth

#### The Infinite Drum Machine — Manny Tan, Kyle McDonald, with Yotam Mann and Google Creative Lab (2017)
- 类型: 演示 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 在一张所有声音的地图上漫游找到的鼓组，排布它们的机器从没读过它们的名字。
- 内容: Google 的一个 A.I. Experiment，把成千上万个日常声音铺在一张地图上。计算机只拿到音频本身，没有标签和描述，由 t-SNE 把相似的声音放得更近；玩家在地图上挑选区域，用那些谁也不会归为“鼓”的声音拼出鼓点循环。
- 方法: 把短音频片段的特征用 t-SNE 投影到二维；交互式步进音序器从地图区域取样。
- 注: 它不是生成模型：地图是对已有声音的嵌入。Experiments 页面标注为 2017 年 5 月；视频注明 t-SNE 动画由 Gene Kogan 制作。同一作者的姊妹作 Bird Sounds 用同样方法为 Macaulay Library 的鸟鸣画了地图。
- 视频: https://www.youtube.com/watch?v=9x-_My5yjQY
- 页面: https://experiments.withgoogle.com/drum-machine
- 演示: https://experiments.withgoogle.com/ai/drum-machine/view/

#### Picbreeder: Evolving Pictures Collaboratively Online — Jimmy Secretan, Nicholas Beato, David B. D'Ambrosio, Adelein Rodriguez, … Kenneth O. Stanley (2008)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 没有人想要画一辆车；大家只是一直挑有趣的，车就出现了。
- 内容: Picbreeder 是一个在线社区：人们挑选自己喜欢的图像来让它们演化，还可以接着演化别人发布的图像。每张图都由一个用 NEAT 演化出的小型神经网络（CPPN）绘制，所以“育种”就是只凭人的品味在网络空间中漫游；它在无计划中发现的人脸、汽车和骷髅，成了新颖性搜索与开放式演化的奠基案例。
- 方法: 用 NEAT 对 CPPN 图像生成器做交互式演化；用户在共享的在线档案中从彼此的图像继续分支。
- 注: 期刊完整版：Secretan 等，《Picbreeder: A Case Study in Collaborative Evolutionary Exploration of Design Space》，Evolutionary Computation 19(3)，2011（doi:10.1162/EVCO_a_00030）。2026 年 Earle 等人用视觉语言模型代替人类重演了 Picbreeder（arXiv:2605.23908，GECCO 2026）；配图即该论文复原的原始网站。Crossref 中 CHI 论文的标题只记为“Picbreeder”。
- 论文: https://doi.org/10.1145/1357054.1357328 (CHI 2008) doi:10.1145/1357054.1357328
- 页面: https://doi.org/10.1145/1357054.1357328
- 演示: https://pub.sakana.ai/picbreeder-vlm/breed/

### 开放式地搜索新颖

新颖性搜索、质量多样性，以及用基础模型做评判，持续寻找有趣之物而不是得分最高之物。

#### In Search of the Ingredients of Open-Endedness: Replicating Picbreeder with Large Vision-Language Models — Sam Earle, Kai Arulkumaran, Andrew Dai, Akarsh Kumar, … Sebastian Risi (2026)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 多模态模型, 人类
- 核心想法: 把 Picbreeder 交给 AI 智能体，看看人类还多了什么：顺着意外走下去的勇气。
- 内容: 用前沿视觉语言模型代替人类用户，重建了 Picbreeder（人们协作演化小型神经网络图像的网站）：智能体浏览共享档案、挑选图像分支、演化并发布最喜欢的作品，没有任何目标。与人类发布的 9,758 张图像相比，VLM 的档案多样性更低，演化谱系树也远不平衡；加入随机探索（ε ≈ 0.25）和许多“性格”各异的智能体能缩小大部分差距，但在 1,000 个智能体时，档案中有 10–20% 变成了无法辨认的花纹。
- 方法: 以 NEAT 演化的 CPPN 图像（128×128）为对象，智能体为 gemini-2.5-pro（另测 Qwen3-VL 与其他 Gemini 模型），10 个智能体 × 2,000 次会话 × 6 个随机种子；新颖性用 SigLIP-2 嵌入和图像描述的嵌入来衡量。
- 注: Sakana AI 与 MIT、NYU 合作；发表于 GECCO 2026，并获最佳论文提名（据 Sakana 博客）。作者报告，一次完整的一万张图像运行约花费 1 万美元。
- 论文: https://arxiv.org/abs/2605.23908 (GECCO 2026)
- 页面: https://sakana.ai/picbreeder-ai/
- 代码: https://github.com/smearle/picbreeder-vlm

#### Quality-Diversity Search in Sound Generation: Investigating Innovation Engines for Audio Exploration — Björn Þór Jónsson, Çağrı Erdem, Stefano Fasciani, Kyrre Glette (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 把音频分类器的类别当作生态位，进化就会用没人设计过的声音把它们填满。
- 内容: 一台“声音创新引擎”：用 CPPN 和 DSP 图搭建的合成器在 MAP-Elites 中演化，而在 AudioSet 类别上预训练的音频分类器 YAMNet 负责划分生态位并给每段声音打分。追踪谱系可以看到进化中的“垫脚石”：例如，声音经由“回声”等非音乐类别，最终成为卡纳提克音乐、班卓琴、西塔琴等音乐类别的最佳者。生成的声音发布在一个在线浏览器中，并用于一个实验性的作曲应用。
- 方法: 以 CPPN 加 DSP 图为基因组运行 MAP-Elites，以 YAMNet 的类别置信度作为生态位与质量，共 10 次运行；采用分频段的多个 CPPN，并分析垫脚石（目标切换）。
- 注: 这是 EvoMUSART 2024 论文《Towards Sound Innovation Engines Using Pattern-Producing Networks and Audio Graphs》（doi:10.1007/978-3-031-56992-0_14）的扩展版。视频为作者录制的声音浏览器演示。
- 论文: https://arxiv.org/abs/2606.09780 (arXiv preprint)
- 视频: https://www.uio.no/ritmo/english/people/phd-fellows/bthj/publications/sie1/kromosynth-evoruns-explorer-goal-switching.mp4
- 页面: https://www.uio.no/ritmo/english/people/postdoctoral-fellows/bthj/publications/sound-innovation-engine-1.0.html

#### Uncovering the Generative Landscape of Diffusion Models: A Spectral-Guided Quality-Diversity Diffusion Framework — Hannah Janmohamed, Joao Correia, Penousal Machado, Antoine Cully (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 读取模型自身的激活，知道该往哪个方向推，再把它的整个表达范围填满。
- 内容: 在文生图扩散模型内部进行质量多样性搜索，优化其潜噪声与条件嵌入，用 DreamSim 嵌入衡量多样性、用 CLIP 分数衡量质量。新的变异算子沿“语义最敏感”的方向移动，这些方向来自输入到模型 h-space 激活的雅可比矩阵的主奇异向量。在 Parti Prompts 上用 SDXL-Turbo 和 FLUX.1 [dev] 测试，它在 12 个基线中取得了最低的 FID。
- 方法: 在扩散潜变量与条件嵌入上进行质量多样性搜索；用输入到激活的雅可比矩阵做 h-space 谱变异；DreamSim 衡量多样性，CLIP 分数作为适应度。
- 注: 模型、指标与基线细节来自论文正文。报告结果：在 SDXL-Turbo 上 FID 为 81.90，最好的变异算子基线为 91.52。
- 论文: https://arxiv.org/abs/2610.15724 (arXiv preprint)
- 页面: https://arxiv.org/abs/2610.15724

#### Discovering sensorimotor agency in cellular automata using diversity search — Gautier Hamon, Mayalen Etcheverry, Bert Wang-Chak Chan, Clément Moulin-Frier, Pierre-Yves Oudeyer (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 在宇宙规则里搜索多样性，带着身体与感知的小生物就自己冒了出来。
- 内容: 在类 Lenia 的元胞自动机中搜索能从无到有自组织出“个体”的环境规则：这些局部结构能移动、保持身体完整，并对障碍物做出协调的反应。方法结合了多样性搜索、课程学习和梯度下降，系统地找到了这类原始智能体；它们对尺度变化、随机更新以及训练中未见过的扰动都表现出很强的泛化能力。
- 方法: 以生物到达的位置为目标空间、加入障碍物进行 IMGEP 目标采样，并沿课程用反向传播优化可微的 Lenia 规则。
- 注: 这里的多样性是在人工选定的目标空间（位置）中衡量的，而不是学出来的；收录它是因为结果和视频都很惊人。
- 论文: https://doi.org/10.1126/sciadv.adp0834 (Science Advances 11(44)) doi:10.1126/sciadv.adp0834
- 视频: https://www.youtube.com/watch?v=mSy4z8nDLno
- 页面: https://developmentalsystems.org/sensorimotor-lenia/

#### Lluminate — Joel Simon (2025)
- 类型: 工具与方法 · 方式: 计算机内 · 系统: 语言模型, 多模态模型
- 核心想法: 给 LLM 一副 Brian Eno 的“迂回策略”卡片和一个 CLIP 空间的新颖性分数，它就会不停地发明。
- 内容: 一个开源的进化算法：用推理型 LLM（o3-mini）创作并变异作品，在每次提示中注入七种创意策略之一（Oblique Strategies、概念整合、SCAMPER 等），并保留在 CLIP 嵌入空间里最新颖的作品。新颖性取与最近三个邻居的平均余弦距离；在一次 60 代的运行中，新颖性前 15 代迅速上升，之后仍稳步增长。演示领域包括用 Flux-dev 渲染的图像提示、p5.js 时钟、着色器和网页。
- 方法: 种群循环：总结当前种群，抽取一种创意策略，用 o3-mini 变异或新建作品，用 CLIP 嵌入，保留最新颖者（k=3 最近邻余弦距离）。
- 注: 艺术家兼研究者的项目文章，未经同行评审；日期根据 2025 年 3 月 3–4 日的实验文件夹推断。
- 页面: https://www.joelsimon.net/lluminate
- 代码: https://github.com/joel-simon/lluminate

#### Guiding Evolution of Artificial Life Using Vision-Language Models — Nikhil Baid, Hannah Erlebach, Paul Hellegouarch, Frederico Wieser (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 多模态模型, 语言模型
- 核心想法: 一个模型负责评判，另一个模型构想下一步要变成什么：一部边发生边书写的进化史。
- 内容: ASAL++ 在 ASAL 之上加了第二个基础模型：每轮结束后，Gemma-3 观看模拟的视觉历史，用文字提出下一个进化目标，于是目标随时间变得越来越复杂。在 Lenia 中，每次朝一个新提示进化能带来更多视觉新颖性，而朝整串提示进化则得到更连贯、更好解释的进化序列。
- 方法: 在 Lenia 中进行 ASAL 式的 CLIP 对齐搜索，由 Gemma-3 根据模拟视频生成新的目标提示（比较 EST 与 ETT 两种策略）。
- 论文: https://arxiv.org/abs/2509.22447 (ALIFE 2025 (MIT Press))
- 页面: https://arxiv.org/abs/2509.22447

#### Cultural Alien Sampler: Open-ended art generation balancing originality and coherence — Alejandro H. Artiles, Hiromu Yakura, Levin Brinkmann, Mar Canet Sola, … Iyad Rahwan (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型, 视觉模型, 人类
- 核心想法: 像艺术家一样协调，却又偏离文化的常规：用一个关于惯例的模型去离开惯例。
- 内容: 一个开放式艺术智能体用两个在 WikiArt 概念上微调的 GPT-2 模型来挑选概念组合：一个判断这些概念能否合理地出现在同一件作品里，另一个判断这种组合在艺术家作品中有多常见。它专找协调却在文化上不典型的组合；在一项人类评估（N = 100）中，它胜过随机选择和 GPT-4o，在感知原创性与和谐度上与艺术学生相当。
- 方法: 由概念协调模型与文化语境模型（微调的 GPT-2）为概念选择打分，GPT-4o 组合提示，文生图模型出图，新颖性在迭代中反馈。
- 论文: https://arxiv.org/abs/2510.20849 (NeurIPS 2025 Creative AI Track)
- 页面: https://arxiv.org/abs/2510.20849

#### Evolve to Inspire: Novelty Search for Diverse Image Generation — Alex Inch, Passawis Chaiyapattanaporn, Yuchen Zhu, Yuan Lu, … Davide Paglieri (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型, 视觉模型
- 核心想法: 只提一次需求，让进化换着法子一直问下去，直到图像彼此不再相像。
- 内容: WANDER 通过进化提示词本身，从一个提示出发生成一组多样的图像：GPT-4o-mini 负责变异和重组提示，FLUX-dev 负责出图，CLIP 图像嵌入用来衡量新颖性。“发射器”（emitter）把搜索引向提示空间中的不同区域；在多样性指标上，WANDER 显著优于进化式提示优化的基线，多样性分数一直上升到约第 100 代才趋于平稳。
- 方法: 在自然语言提示上做新颖性搜索：LLM 变异与交叉，FLUX-dev 生成，CLIP 嵌入衡量新颖性，由发射器引导选择；多样性用 Vendi 分数衡量。
- 注: 研讨会论文（NeurIPS 2025 GenProCC Workshop）。论文把 Innovation Engine 视为最接近的前作，把 Lluminate 视为同期工作。
- 论文: https://arxiv.org/abs/2511.00686 (NeurIPS 2025 GenProCC Workshop)
- 页面: https://arxiv.org/abs/2511.00686

#### Exploring Definitions of Quality and Diversity in Sonic Measurement Spaces — Björn Þór Jónsson, Çağrı Erdem, Stefano Fasciani, Kyrre Glette (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 让声音的地图根据已发现的东西不断重画，搜索就永远不会安定下来。
- 内容: 研究如何在不强加专家分类的前提下定义声音之间的“不同”。高维音频特征经 PCA 或自编码器投影到 MAP-Elites 搜索的网格上，并随着发现的积累定期重新训练投影。自动生成的行为空间获得的多样性显著高于人工设计的行为空间，动态重构则避免了停滞，其中 PCA 效果最好。
- 方法: 在 CPPN 加 DSP 图的合成器上运行 MAP-Elites，行为描述子来自对音频特征定期重训的 PCA 或自编码器投影。
- 论文: https://arxiv.org/abs/2512.02783 (arXiv preprint)
- 页面: https://arxiv.org/abs/2512.02783

#### LVNS-RAVE: Diversified audio generation with RAVE and Latent Vector Novelty Search — Jinyue Guo, Anna-Maria Christodoulou, Balint Laczko, Kyrre Glette (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语音与音频模型
- 核心想法: 在声音模型的潜空间里漫游，只保留另一个模型听来是新的东西。
- 内容: 直接在神经音频生成器 RAVE 的潜空间中进行新颖性搜索，并用预训练音频分类器 VGGish 的嵌入来判断每段声音有多新颖。用多个预训练 RAVE 模型做的实验产生了多样而新颖的音频样本，变异参数则让音乐人可以控制生成过程的走向。
- 方法: 潜向量新颖性搜索：变异 RAVE 的潜向量，以与档案在 VGGish 嵌入空间中的距离衡量新颖性。
- 注: 没有找到开放授权的图（arXiv 无 HTML 版，ACM 版本非开放）或作者视频，卡片只显示标题。
- 论文: https://arxiv.org/abs/2404.14063 (GECCO 2024 Companion) doi:10.1145/3638530.3654432
- 页面: https://arxiv.org/abs/2404.14063

#### OMNI-EPIC: Open-endedness via Models of human Notions of Interestingness with Environments Programmed in Code — Maxence Faldor, Jenny Zhang, Antoine Cully, Jeff Clune (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型, 机器人与身体
- 核心想法: 一个懂得人类觉得什么有趣的模型，用代码写出一个接一个、永无止境的新世界。
- 内容: 在 OMNI 的基础上更进一步：由基础模型直接写出下一个环境及其奖励函数的代码，挑选当前智能体学得会、且相对于历史任务档案而言有趣（有价值又新颖）的任务。在长时间运行中，它生成了一棵不断分叉的任务树，既有截然不同的目标，也有同类任务的有趣变体，并能根据强化学习智能体的进度调整难度。
- 方法: 基础模型提出下一个任务，写出环境与奖励代码，并对照已学会和失败的任务档案判断是否有趣；随后强化学习智能体在仿真中训练。
- 注: 这里的产物是任务与世界，而非图像或声音；收录它，是因为它最清楚地展示了基础模型如何充当新颖性的评判者。
- 论文: https://arxiv.org/abs/2405.15568 (ICLR 2025)
- 页面: https://omni-epic.vercel.app/

#### Open-Endedness is Essential for Artificial Superhuman Intelligence — Edward Hughes, Michael Dennis, Jack Parker-Holder, Feryal Behbahani, … Tim Rocktäschel (2024)
- 类型: 综述与观点 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 所谓开放，就是对旁观者而言永远新颖、却又始终可学。
- 内容: 一篇来自 Google DeepMind 作者的立场论文，相对于观察者来定义开放性：如果一个系统不断产出对该观察者而言既新颖又可学的产物，它就是开放的。论文认为在基础模型之上构建这类系统的条件已经具备，并讨论了其安全影响。
- 方法: 通过观察者的预测模型与率失真视角给出形式化定义，并以例子说明；没有实验。
- 注: 这是背景文献，不是系统。它提供的“新颖 × 可学”这套词汇被后来的艺术搜索论文沿用。
- 论文: https://arxiv.org/abs/2406.04268 (arXiv preprint)
- 页面: https://arxiv.org/abs/2406.04268

#### Toward Artificial Open-Ended Evolution within Lenia using Quality-Diversity — Maxence Faldor, Antoine Cully (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 只要求每只人工生物“看起来不同”，而“不同”由系统自己学出来，就能培育出一整个物种谱系。
- 内容: Leniabreeder 把质量多样性算法与 Lenia 结合，演化出一群群栩栩如生、可自组织的自主图案。多样性既可以人工定义（如颜色或速度），也可以无监督地定义为图案在自编码器潜空间中的位置，而这个自编码器就是在这些图案上训练的；无监督的运行显示出多样性与复杂性的持续增长。
- 方法: 在 Lenia 中运行 MAP-Elites 和 AURORA，用在图案快照上训练的编码器给出无监督描述子（潜轨迹的均值）。
- 论文: https://arxiv.org/abs/2406.04235 (ALIFE 2024)
- 视频: https://leniabreeder.github.io/static/experiments/me/pos_linear_velocity_avg/video/0971.mp4
- 页面: https://leniabreeder.github.io/

#### Automating the Search for Artificial Life with Foundation Models — Akarsh Kumar, Chris Lu, Louis Kirsch, Yujin Tang, … David Ha (2024)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 多模态模型, 视觉模型
- 核心想法: 让基础模型观看模拟出来的世界、说出哪些是新的，它就能为“可能的生命”绘制地图。
- 内容: ASAL 让一个视觉语言基础模型（CLIP）去“观看”人工生命模拟的视频，并以三种方式搜索参数：寻找符合文字描述的目标，寻找随时间不断产生新颖性的模拟，以及照亮整个多样化的模拟空间。在 Boids、Particle Life、Game of Life、Lenia 和神经元胞自动机上，它发现了前所未见的 Lenia 与 Boids 生命形态，以及与 Conway 生命游戏一样开放的元胞自动机。
- 方法: 在视觉语言嵌入空间中计算目标并搜索模拟参数：与文字提示对齐、单次模拟内随时间的新颖性，以及一组模拟之间的多样性。
- 注: 目前最清楚的例子：在模型的表征空间里搜索新造物。代码开源。
- 论文: https://arxiv.org/abs/2412.17799 (arXiv preprint)
- 页面: https://pub.sakana.ai/asal/
- 代码: https://github.com/SakanaAI/asal

#### OMNI: Open-endedness via Models of human Notions of Interestingness — Jenny Zhang, Joel Lehman, Kenneth Stanley, Jeff Clune (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 基础模型吸收了人类觉得什么有趣，就拿它当开放式搜索的指南针。
- 内容: 把基础模型当作“有趣性模型”：它读过人类写下的、关于什么有趣什么无聊的大量文字，因此能在无数可学的任务中判断哪些既有价值又新颖。让智能体专注于既可学又有趣的任务，开放式学习的效果优于均匀抽样任务或只看学习进度。
- 方法: 把已掌握的任务列表交给 LLM，由它挑出有趣的新任务，再结合基于学习进度的课程，在 Crafter、BabyAI 和 AI2-THOR 中实验。
- 论文: https://arxiv.org/abs/2306.01711 (ICLR 2024)
- 视频: https://data.jennyzhangzt.com/omni_video.mp4
- 页面: https://www.jennyzhangzt.com/omni/

#### ConceptLab: Creative Concept Generation using VLM-Guided Diffusion Prior Constraints — Elad Richardson, Kfir Goldberg, Yuval Alaluf, Daniel Cohen-Or (2023)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 多模态模型, 视觉模型
- 核心想法: 不断问 VLM“这像什么？”，再把答案禁掉，直到它不像任何已有之物。
- 内容: 提出“创意文生图”任务：为一个宽泛类别发明一个新成员，比如一种不同于任何现有宠物的宠物。新概念在扩散先验的输出空间中优化，约束它留在该类别内、同时远离已知成员；一个问答式视觉语言模型不断说出结果像什么，并把它加为新的约束，把生成推向越来越独特的造物。
- 方法: 在扩散先验的输出空间中，按正约束与自适应添加的负约束优化新概念，负约束由问答式 VLM 提出。
- 注: 它不是进化搜索，但在一次优化里体现了同样的逻辑：用模型对“已知”的表征来避开已知。
- 论文: https://arxiv.org/abs/2308.02669 (arXiv preprint)
- 视频: https://kfirgoldberg.github.io/ConceptLab/static/figures/conceptlab.mp4
- 页面: https://kfirgoldberg.github.io/ConceptLab/

#### Quality Diversity through Human Feedback: Towards Open-Ended Diversity-Driven Optimization — Li Ding, Jenny Zhang, Jeff Clune, Lee Spector, Joel Lehman (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型, 人类
- 核心想法: 问人哪些图看起来相似，由此学出应该在哪个空间里寻找差异。
- 内容: QDHF 不再人工设定方案之间该沿哪些轴区分，而是从人类的相似性判断中学出这些轴。用在文生图扩散模型的潜空间照明上，它显著提高了生成图像的多样性，用户研究也更偏爱它的结果。
- 方法: 从人类的相似性判断中逐步推断多样性度量，再用作质量多样性搜索的度量，在扩散模型的潜空间中搜索。
- 注: 论文中给出的项目页（liding.info/qdhf）在 2026-12-21 无法访问，这里改用代码仓库的预览图。
- 论文: https://arxiv.org/abs/2310.12103 (ICML 2024)
- 页面: https://github.com/ld-ing/qdhf
- 代码: https://github.com/ld-ing/qdhf

#### Quality-Diversity through AI Feedback — Herbie Bradley, Andrew Dai, Hannah Teufel, Jenny Zhang, … Joel Lehman (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 一首诗的“好”与“不同”没人写得出公式，那就让语言模型来同时评判两者。
- 内容: QDAIF 在创意写作上运行质量多样性搜索：语言模型既负责写出变体，也负责评判质量和多样性（例如观点、故事的类型或结局，以及诗歌）。与非 QD 的对照相比，它用高质量样本覆盖了更多搜索空间；人工评估表明 AI 反馈与人的判断大体一致。
- 方法: MAP-Elites 用 LMX（语言模型交叉）产生变体，再用提示让语言模型给质量打分，并把每段文字放到多样性坐标轴上。
- 论文: https://arxiv.org/abs/2310.13032 (ICLR 2024)
- 视频: https://qdaif.github.io/video/qdaif.mp4
- 页面: https://qdaif.github.io/

#### Evolution through Large Models — Joel Lehman, Jonathan Gordon, Shawn Jain, Kamal Ndousse, … Kenneth O. Stanley (2022)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型
- 核心想法: 语言模型会做人类会做的那种修改，于是进化变成了在有意义的变体之间搜索。
- 内容: 把一个在代码上训练过的语言模型当作遗传编程里的变异算子。与 MAP-Elites 结合后，ELM 生成了几十万个可运行的 Python 程序，在 Sodarace 环境中造出会走路的机器人，而这个领域从未出现在模型的预训练数据里。这些结果又被用来训练一个新的条件模型，能为给定地形输出合适的行走者。
- 方法: 在 Python 程序上运行 MAP-Elites，由在代码上训练的 LLM 提出变异；再用得到的档案微调一个以地形为条件的生成器。
- 注: “用 LLM 做变异算子”的思路由此而来，后来的 QDAIF、OMNI-EPIC、Lluminate 和 WANDER 都沿用了它。
- 论文: https://arxiv.org/abs/2206.08896 (arXiv preprint)
- 页面: https://openai.com/index/evolution-through-large-models/

#### Hierarchically Organized Latent Modules for Exploratory Search in Morphogenetic Systems — Mayalen Etcheverry, Clément Moulin-Frier, Pierre-Yves Oudeyer (2020)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型, 人类
- 核心想法: 多样性因观者而异，那就给搜索很多双眼睛，再让人来挑。
- 内容: 论文认为不存在唯一正确的“有趣多样性”，什么算有趣取决于观察者。在 Lenia 中，单一的学习嵌入会让发现结果产生偏向；HOLMES 因此生长出一棵层级化的表征模块树，只需极少的用户反馈，就能把探索引向用户的偏好。
- 方法: 用一种可动态扩展的模块化架构，无监督地学出一组层级化的多样表征，作为 Lenia 中内在动机目标探索的目标空间，并以少量用户反馈加以引导。
- 论文: https://arxiv.org/abs/2007.01195 (NeurIPS 2020 (oral))
- 页面: https://mayalenE.github.io/holmes/

#### Intrinsically Motivated Discovery of Diverse Patterns in Self-Organizing Systems — Chris Reinke, Mayalen Etcheverry, Pierre-Yves Oudeyer (2019)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 让探索者自己学会“什么算不同”，它就能测绘出一片人工生命的世界。
- 内容: 把在 Lenia（连续版生命游戏）中发现自组织图案的工作，表述为一个自动探索问题。目标探索算法在图案的表征空间中采样目标点，再寻找能到达这些目标的参数；而这个表征由深度自编码器边探索边学习。它发现多样图案的效率，与一个在人类专家整理的图案库上预训练过的系统相当。
- 方法: 在 Lenia 中运行基于种群的内在动机目标探索（IMGEP），目标空间由增量训练的 VAE 学得，初始状态由 CPPN 生成。
- 论文: https://arxiv.org/abs/1908.06663 (ICLR 2020)
- 页面: https://automated-discovery.github.io/

#### Understanding Innovation Engines: Automated Creativity and Improved Stochastic Optimization via Deep Learning — Anh Nguyen, Jason Yosinski, Jeff Clune (2016)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 用训练好的网络的眼睛去衡量新颖，得到的是有意思的新颖，而不是雪花噪点。
- 内容: 提出 Innovation Engine：在新颖性搜索中，用一个能识别“有意义差异”的深度网络取代人工设计的行为距离。在图像空间里，这意味着搜索被推向产生新种类的图像（教堂、清真寺、方尖碑），而不是新的像素噪声。期刊版扩展了 GECCO 2015 的会议论文，认为这一方法可以自动产出源源不断的有趣方案，包括艺术。
- 方法: 在图像空间中实现简化版 Innovation Engine：一个训练来识别图像类别的 DNN，在产生多样性的进化算法（MAP-Elites）中充当评委。
- 注: 会议版为 GECCO 2015 的《Innovation Engines》（doi:10.1145/2739480.2754703）。它是 WANDER、Lluminate 和 ASAL 的直系祖先。没有找到开放授权的图片，卡片只显示标题。
- 论文: https://doi.org/10.1162/EVCO_a_00189 (Evolutionary Computation 24(3)) doi:10.1162/EVCO_a_00189
- 页面: https://doi.org/10.1162/EVCO_a_00189

#### Deep Neural Networks are Easily Fooled: High Confidence Predictions for Unrecognizable Images — Anh Nguyen, Jason Yosinski, Jeff Clune (2015)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型
- 核心想法: 让分类网络当唯一的评委，进化就会找到它深信不疑、人类却叫不出名字的图像。
- 内容: 研究者让进化搜索（MAP-Elites 加 CPPN 编码的图像）对抗一个 ImageNet 分类网络（AlexNet），生成网络以 99.99% 置信度判为某一类、人眼却只看到花纹的图像。作者把其中一批图像投给怀俄明大学艺术博物馆的一项评审制艺术比赛，作品入选并展出。
- 方法: 以 DNN 的类别置信度为适应度，在 ImageNet 各类别上运行 MAP-Elites，图像用 CPPN（间接编码）和直接编码表示，另加梯度上升。
- 注: 这项研究的副产品后来发展为 Innovation Engine（见下一条）：同一个循环，被重新理解为批量产出多样、可辨认图像的机器。
- 论文: https://doi.org/10.1109/CVPR.2015.7298640 (CVPR 2015) doi:10.1109/CVPR.2015.7298640
- 视频: https://www.youtube.com/watch?v=M2IebCN9Ht4
- 页面: https://anhnguyen.me/project/fooling/

#### Abandoning Objectives: Evolution Through the Search for Novelty Alone — Joel Lehman, Kenneth O. Stanley (2011)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 机器人与身体
- 核心想法: 别再瞄准目标，只奖励新东西，目标常常在路上被顺带找到。
- 内容: 新颖性搜索的奠基论文。算法不奖励向目标靠近，而是奖励与以往不同的行为，即与历史行为之间的距离。由于简单行为数量有限，追求新颖会自然走向越来越复杂。在具有欺骗性的迷宫导航和双足行走任务上，只追求新颖的搜索反而胜过以目标驱动的搜索。
- 方法: 进化搜索中用行为新颖性取代适应度，新颖性在人工设计的行为空间里、相对于已见过的行为来衡量。
- 注: 这个子领域的背景条目：这里的行为空间是人工设计的，后面的条目都把它换成了学到的表征（分类器、CLIP、VLM）。没有找到开放授权的图片或作者视频，卡片只显示标题。
- 论文: https://doi.org/10.1162/EVCO_a_00025 (Evolutionary Computation) doi:10.1162/EVCO_a_00025
- 页面: https://doi.org/10.1162/EVCO_a_00025

### 由大脑引导的生成

以皮层编码模型为目标，生成能驱动指定脑区或神经元的图像、声音与刺激。

#### BrainACTIV: Identifying visuo-semantic properties driving cortical selectivity using diffusion-based image manipulation — Diego Garcia Cerdas, Christina Sartzetaki, Magnus Petersen, Gemma Roig, … Iris I. A. Groen (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 人类, 脑模型, 视觉模型
- 核心想法: 不必为大脑从零作画：拿一张照片，沿着某个脑区的偏好把它往上推或往下推。
- 内容: 以往为大脑优化的图像合成一次只生成一张图，缺少可以对照的参照。BrainACTIV（Brain Activation Control Through Image Variation）改为从一张真实参照图出发，用预训练扩散模型把它朝目标皮层区预测激活更高或更低的方向改，同时保持原图结构。这些改动确实调节了预测的 fMRI 响应，与已知脑区的偏好类别一致，还能放大偏好同一类别的不同脑区之间的差异。
- 方法: 用为大脑优化过的 CLIP 嵌入作为扩散模型的条件，并用 SDEdit 从参照图得到初始潜变量，以保留低层结构。
- 注: ICLR 2025 论文（bioRxiv 预印本 2024 年 10 月）。未找到开放许可的图或项目页，卡片暂无图片。
- 论文: https://proceedings.iclr.cc/paper_files/paper/2025/hash/19741c617c87a25627682e5714af1501-Abstract-Conference.html (ICLR 2025) doi:10.1101/2024.10.29.620889
- 页面: https://proceedings.iclr.cc/paper_files/paper/2025/hash/19741c617c87a25627682e5714af1501-Abstract-Conference.html

#### MindSimulator: Exploring Brain Concept Localization via Synthetic FMRI — Guangyin Bao, Qi Zhang, Zixuan Gong, Zhuojia Wu, Duoqian Miao (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 人类, 脑模型, 视觉模型
- 核心想法: 把功能定位实验搬进模拟大脑里做：凡是能展示的概念，都能做一次定位。
- 内容: MindSimulator 反过来做：不是为大脑生成图像，而是为图像生成脑数据。生成模型学习在概念相关视觉刺激条件下的 fMRI 活动分布，因此可以为任意概念大量合成“模拟记录”。作者用这些合成数据定位了几个研究充分的概念选择性脑区，与实证结果对照验证，并提出了新的概念选择性脑区候选。
- 方法: 把 fMRI 自编码器与预训练视觉表征空间对齐，用生成模型为概念图像采样合成 fMRI，再对合成数据做统计定位。
- 注: ICLR 2025 论文。arXiv 为默认许可、未找到项目页，卡片暂无图片。
- 论文: https://arxiv.org/abs/2503.02351 (ICLR 2025)
- 页面: https://iclr.cc/virtual/2025/poster/27898

#### BrainSCUBA: Fine-Grained Natural Language Captions of Visual Cortex Selectivity — Andrew F. Luo, Margaret M. Henderson, Michael J. Tarr, Leila Wehbe (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 人类, 脑模型, 多模态模型, 语言模型
- 核心想法: 不只给出体素“想看”的图，而是先写出一句话，再按这句话作画。
- 内容: BrainSCUBA 为每个体素写一句说明：把 fMRI 编码器的体素权重投影到 CLIP 嵌入空间，再用预训练语言模型描述预计最能驱动这个体素的图像。这些说明重现了高级视觉皮层中已知的类别偏好；把说明交给文生图模型，就能得到语义连贯、在模型中激活很高的新图像。作者顺着“人”相关说明的分布追查，在身体选择性区域内部发现了更细的语义选择性。
- 方法: 训练基于 CLIP 的体素级 fMRI 编码器，把权重投影到自然图像嵌入上，用语言模型生成说明，再做文本条件的图像合成。
- 注: 与 BrainDiVE 同一团队（luo-2023-braindive，已收录于 alignment › tuning）。发表于 ICLR 2024。
- 论文: https://arxiv.org/abs/2310.04420 (ICLR 2024)
- 页面: https://iclr.cc/virtual/2024/poster/17893

#### Most discriminative stimuli for functional cell type clustering — Max F. Burg, Thomas Zenkel, Michaela Vystrčilová, Jonathan Oesterle, … Alexander S. Ecker (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 小鼠, 猕猴, 其他动物, 脑模型
- 核心想法: 生成一张能把神经元分门别类的图：刺激就是指纹。
- 内容: 这个方法要找的不是让单个神经元最兴奋的图像，而是最能把不同神经元群区分开的图像。它在“数字孪生”模型上交替进行刺激优化和神经元聚类重分配，类似期望最大化，在小鼠视网膜、狨猴视网膜和猕猴 V4 中都找回了功能细胞类型。得到的“最具区分性刺激”（MDS）可解释，并且能在新实验中即时判定细胞类型，不必再放映大量自然图像。
- 方法: 在预测模型（数字孪生）上做基于梯度的刺激合成，并与聚类重分配交替，形成类期望最大化循环，在三个跨物种数据集上测试。
- 注: ICLR 2024 论文。基于已有的侵入式记录与钙成像数据，刺激合成在计算机中完成。
- 论文: https://arxiv.org/abs/2401.05342 (ICLR 2024)
- 页面: https://proceedings.iclr.cc/paper_files/paper/2024/hash/61370b118cd3dcf949f0803ae2d649e0-Abstract-Conference.html

#### Human brain responses are modulated when exposed to optimized natural images or synthetically generated images — Zijin Gu, Keith Jamison, Mert R. Sabuncu, Amy Kuceyeski (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 脑模型, 视觉模型
- 核心想法: 个性化的大脑模型能做出个性化的“超常刺激”：最懂你面孔区的，是你自己的模型。
- 内容: NeuroGen 团队把“为大脑优化”的图像重新放回扫描仪里检验。他们用基于 Natural Scenes Dataset 训练的编码模型挑选自然图像、生成合成图像，目标是驱动面孔和身体相关脑区，然后给六名新被试观看。预测为“最大激活”的图像确实比预测为“平均激活”的图像引起更强的响应，增益随编码模型精度提高而增大；用被试本人的个性化模型生成的图像，比用群体模型或他人模型生成的图像更能驱动其面孔区；前颞叶面孔区在两次实验中都更偏好合成图像。
- 方法: 两项前瞻性 fMRI 实验（6 名被试），刺激为由群体或个体编码模型挑选的自然图像与 NeuroGen 生成的合成图像。
- 注: 样本较小（6 人），效果最明显的是面孔相关脑区。
- 论文: https://doi.org/10.1038/s42003-023-05440-7 (Communications Biology) doi:10.1038/s42003-023-05440-7
- 页面: https://doi.org/10.1038/s42003-023-05440-7

#### Energy Guided Diffusion for Generating Neurally Exciting Images — Paweł A. Pierzchlewicz, Konstantin F. Willeke, Arne F. Nix, … Fabian H. Sinz (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 侵入式 · 系统: 猕猴, 脑模型, 视觉模型
- 核心想法: 让扩散模型负责“像自然图像”，让神经元模型负责说“再像这样一点”。
- 内容: 用普通梯度上升得到的“最兴奋输入”（MEI）容易过拟合高级视觉区的深度模型。EGG（能量引导）改用学到的猕猴 V4 神经元模型去引导预训练扩散模型；文中还提出了新的注意力读出层，在预测响应上胜过任务驱动的 ResNet。对 V4 模型而言，EGG 生成的单神经元 MEI 跨架构泛化更好，计算时间只需梯度上升的 1/4.7；同一框架还能生成“最兴奋的自然图像”和图像重建。
- 方法: 在 V4 记录上训练带注意力读出层的数据驱动 CNN，把其预测活动当作能量来引导预训练扩散模型采样，无需重新训练。
- 注: NeurIPS 2023 论文。模型基于猕猴 V4 的侵入式记录，图像本身在计算机中生成。承接 Walker 等人的 inception loops（walker-2019-inception-loops）。
- 论文: https://proceedings.neurips.cc/paper_files/paper/2023/hash/67226725b09ca9363637f63f85ed4bba-Abstract-Conference.html (NeurIPS 2023) doi:10.1101/2023.05.18.541176
- 页面: https://proceedings.neurips.cc/paper_files/paper/2023/hash/67226725b09ca9363637f63f85ed4bba-Abstract-Conference.html
- 代码: https://github.com/sinzlab/energy-guided-diffusion

#### NeuroGen: Activation optimized image synthesis for discovery neuroscience — Zijin Gu, Keith W. Jamison, Meenakshi Khosla, Emily J. Allen, … Amy Kuceyeski (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 人类, 脑模型, 视觉模型
- 核心想法: 把脑编码模型当评委、把 GAN 当画师：让大脑模型来点它想看的画。
- 内容: NeuroGen 把一个用 fMRI 训练的人类视觉皮层编码模型（deepnet-fwRF，基于 Natural Scenes Dataset 拟合）接到 BigGAN-deep 图像生成器上，在生成器中搜索预计能产生指定激活模式的图像，例如让梭状回面孔区的响应最大。只需少量合成图像，就能揭示并放大不同脑区之间、不同个体之间的差异，作者随后在数千张自然图像的实测响应中证实了这些差异。它还能生成某些区域响应组合，是最匹配的自然图像也达不到的。
- 方法: 用 NSD 的 fMRI 训练 deepnet-fwRF 编码模型，再与 BigGAN-deep 串联，优化生成器的输入，使预测的脑区响应达到目标。
- 注: 纯计算：响应是预测值而非实测；后续用新 fMRI 扫描验证的工作见 gu-2023-human-brain-responses-modulated。相关条目：luo-2023-braindive 与 bashivan-2019-neural-population-control（alignment › tuning）。
- 论文: https://doi.org/10.1016/j.neuroimage.2021.118812 (NeuroImage) doi:10.1016/j.neuroimage.2021.118812
- 页面: https://arxiv.org/abs/2105.07140

#### Brain-Computer Interface for Generating Personally Attractive Images — Michiel Spapé, Keith M. Davis, Lauri Kangassalo, Niklas Ravaja, … Tuukka Ruotsalo (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 美在观者的脑中：生成器从你的脑电里学会你的品味。
- 内容: GAN 生成了数百张虚拟肖像，逐一展示给 30 名志愿者，他们只需留意自己觉得有吸引力的面孔，同时记录 EEG，不用按任何按键。研究者用这些脑反应在 GAN 潜空间中找出每个人的偏好，再为其生成新面孔。据赫尔辛基大学的新闻稿，在与匹配对照的双盲测试中，新图像符合被试偏好的准确率超过 80%。
- 方法: 用对 GAN 人脸的 EEG 反应推断每个人在潜空间中的吸引力偏好，生成个性化面孔并双盲评估。
- 注: 被试人数和准确率来自大学新闻稿；IEEE 论文为开放获取（CC BY）。它以大脑引导生成个人品味，连接了本子领域与“品味”子领域。
- 论文: https://doi.org/10.1109/TAFFC.2021.3059043 (IEEE Transactions on Affective Computing) doi:10.1109/TAFFC.2021.3059043
- 视频: https://www.youtube.com/watch?v=5HHzLPPoFmE
- 页面: https://www.helsinki.fi/en/news/technology/beauty-brain-beholder-ai-generates-personally-attractive-images-reading-brain-data

#### Computational models of category-selective brain regions enable high-throughput tests of selectivity — N. Apurva Ratan Murty, Pouya Bashivan, Alex Abate, James J. DiCarlo, Nancy Kanwisher (2021)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型, 脑模型
- 核心想法: 能预测一个脑区，就能问它最喜欢什么：在几百万张图里问，也在图库之外问。
- 内容: 作者为梭状回面孔区、海马旁回位置区和纹外身体区建立了神经网络编码模型，数据来自 4 名被试、每人约 10 小时的 fMRI。模型对新图像的预测优于描述性模型，也优于人类专家（总体准确度 0.82，专家为 0.77）。随后用模型筛选约 350 万张图像，并借助 BigGAN 合成预计最能驱动各脑区的图像。所有预测响应最高的图像都毫无歧义地属于面孔、场景或身体类别，这是对“领域特异性”的一次强检验。
- 方法: 比较 60 个候选网络，建立映射到功能区响应的编码模型，用它筛选 ImageNet、Places2 和 VGGFace2，并引导 BigGAN 合成。
- 论文: https://doi.org/10.1038/s41467-021-25409-6 (Nature Communications) doi:10.1038/s41467-021-25409-6
- 页面: https://doi.org/10.1038/s41467-021-25409-6

#### XDream: Finding preferred stimuli for visual neurons using generative networks and gradient-free optimization — Will Xiao, Gabriel Kreiman (2020)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 视觉模型, 脑模型
- 核心想法: 不需要梯度，为一个神经元“进化”出一张图：同一个闭环既能用于芯片，也能用于皮层。
- 内容: XDream 把图像生成器与无梯度优化器（遗传算法）接成闭环，演化出目标神经元偏好的图像，也就是 Ponce 等人 2019 年在猕猴皮层上用过的方法。本文用卷积网络单元代替真实神经元做系统评估：它无需先验知识就能找到偏好特征，可跨层、跨架构、跨训练方式泛化，优于暴力搜索，常常也优于对 100 多万张图像的穷举采样。代码以 Python 开源发布。
- 方法: 用图像生成器加遗传算法，在不同层、架构、初始化和优化器设置下，对卷积网络单元进行评估。
- 注: 与已收录的猕猴实验 ponce-2019-xdream-evolving-images 互为补充。
- 论文: https://doi.org/10.1371/journal.pcbi.1007973 (PLOS Computational Biology) doi:10.1371/journal.pcbi.1007973
- 页面: https://doi.org/10.1371/journal.pcbi.1007973

#### Neuroadaptive modelling for generating images matching perceptual categories — Lauri Kangassalo, Michiel Spapé, Tuukka Ruotsalo (2020)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 大脑里一声无声的“就是它”，不用点击，就能带着生成器在它的空间里前行。
- 内容: 被试观看一连串由 GAN 生成的逼真人脸，同时专注于某个类别，比如年老或年轻、在笑或不笑。他们对每张脸的 EEG 反应被当作反馈，用来更新“他们在找什么”的模型，GAN 再根据这个模型生成新的人脸。在双盲的后续评估中，被试认为生成的图像符合他们心中的类别。
- 方法: 把被试对一连串 GAN 人脸的 EEG 反应作为相关性反馈，更新 GAN 潜空间中的意图模型，再生成新图像并双盲评估。
- 注: 以活生生的人脑（非侵入式 EEG）而不是编码模型作为目标，在生成器潜空间中做由大脑引导的搜索。
- 论文: https://doi.org/10.1038/s41598-020-71287-1 (Scientific Reports) doi:10.1038/s41598-020-71287-1
- 视频: https://www.youtube.com/watch?v=HK_MH4w9WvU
- 页面: https://www.helsinki.fi/en/news/artificial-intelligence/computer-predicts-your-thoughts-creating-images-based-them

### 机器的品味与审美判断

模型如何表征美、偏好与创造力，它们与人脑相比如何，以及这对文化意味着什么。

#### Visual Aesthetic Benchmark: Can Frontier Models Judge Beauty? — Yichen Feng, Yuetai Li, Chunjiang Liu, Yuanyuan Chen, … Zhangchen Xu (2026)
- 类型: 数据集 · 状态: 预印本 · 方式: 计算机内 · 系统: 多模态模型, 人类
- 核心想法: 不问“这张有多美”，而问“这几张里哪张最美”，模型与专家的差距便一览无余。
- 内容: 一次只给一张图打分，并不符合专家真正的判断方式：在 8 名专家标注者的研究中，由分数推出的排序与他们的直接比较几乎对不上。VAB 改为让模型从题材相同的一组图像中挑出最好和最差的一张，共 400 个任务、1195 张图像，涵盖美术、摄影和插画，每个任务由 10 位专家评审给出共识标签。在 20 个前沿多模态模型和 6 个奖励模型中，最强的系统在三种候选顺序下都同时选对最好与最差的比例仅为 26.5%，而人类专家为 68.9%。
- 方法: 基于图像组的比较式基准，专家共识标注；在候选顺序的不同排列下评估；并用 2000 条专家样本微调一个 35B 模型。
- 注: 用 2000 条专家样本微调 35B 模型后，其表现接近一个 397B 的开源权重模型。数据集托管于 Hugging Face（需申请，CC BY-NC 4.0）。
- 论文: https://arxiv.org/abs/2605.12684 (arXiv preprint)
- 页面: https://arxiv.org/abs/2605.12684
- 数据: https://huggingface.co/datasets/BakeLab/Visual-Aesthetic-Benchmark

#### Generative AI Produces and Transmits Beauty Bias — AJ Alvero, Deepak Varuvel Dennison, Alexandra Crespin, Heeyon Kim, … (2026)
- 类型: 论文 · 状态: 预印本 · 系统: 视觉模型, 人类
- 核心想法: 生成器自带一套“美的标准”，它抬高了真实的人被评判时的门槛。
- 内容: 作者审计了 2022 至 2026 年间发布的 27 个文生图模型，所用提示词从不提及“美”，并把 51300 张生成人脸与 160196 张真人照片对比。550 名人类评分者认为所有 23 个参与评分的生成器的人脸都比照片更有吸引力；以女性为提示生成的人脸中，37% 的得分超过职业时装模特的中位数；与较深肤色相关的群体得分较低。在一项预注册的招聘实验中（N = 570），先看过高吸引力的 AI 人脸，会降低对同一批真实候选人的可雇用度和可信度评价。
- 方法: 用三种自动吸引力指标加人类评分审计 27 个生成器，并做预注册的招聘模拟实验。
- 论文: https://arxiv.org/abs/2610.22553 (arXiv preprint)
- 页面: https://arxiv.org/abs/2610.22553

#### Whose Taste Is It Anyway? How Visual Preference Models Represent Individuals — Selin Dursun, Mian Irtiza Aftab, Safi Ullah, Dünya Baradari, Pattie Maes (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 人类, 多模态模型
- 核心想法: 个人品味是个微弱的信号：模型抓得住，但前提是证据组织得当。
- 内容: 视觉模型能否只凭少量判断学会某个人的品味？作者重新分析 PAMELA 审美评分和 TASTE 设计师排序，发现个人模型在两两预测上比按任务划分的群体参照高出 5.2 个百分点（PAMELA）和 2.3 个百分点（TASTE），收益因人而异。判断如何分组也很关键：把相同的记录重新组成更紧凑的比较集合，会同时降低可重复性和准确率；一项 58 人的探索性评估还发现，文字写成的品味画像中含有因人而异的预测信息。
- 方法: 对 PAMELA 与 TASTE 做二次分析，比较个人与群体偏好模型，测量可重复性，并评估文字形式的品味画像。
- 注: 2026 年 12 月刚发布的预印本，通讯作者为 Pattie Maes。
- 论文: https://arxiv.org/abs/2612.05377 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.05377

#### SPARK: From foundation-model representations to controllable feedback for creative ideation — Jung Han Shin, Sang Ah Lee, Soyeon Jun (2026)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型, 人类
- 核心想法: 读出模型对“原创”的感觉，再用它提示人还没想到的方向。
- 内容: SPARK 把语言模型对创意的内部判断变成反馈。它根据模型表征给人的想法打分，把分数映射到稀疏自编码器特征上，再检索与此人尚未用到的特征相关的示例提示。在“替代用途任务”中，它能预测人类评定的原创性；三项人类实验显示，实时打分提高了原创性，参与者随后的想法也立刻向所见提示靠拢。
- 方法: 把线性读出投影到冻结的 SAE 特征与共激活图上；做了三项人类实验，并扩展到词语联想与短篇写作。
- 注: 提示既帮助人，也在引导人：想法会向所展示的内容移动。论文采用 arXiv 默认许可，故不展示图片。
- 论文: https://arxiv.org/abs/2612.36348 (arXiv preprint)
- 页面: https://arxiv.org/abs/2612.36348

#### The perceptual primacy of feeling: Affectless visual machines explain a majority of variance in human visually evoked affect — Colin Conwell, Daniel Graham, Chelsea Boccagno, Edward A. Vessel (2025)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 人类, 视觉模型
- 核心想法: 我们看东西时的许多感受，包括觉得美不美，已经蕴含在一台毫无感受的机器的特征里。
- 内容: 作者选取 180 个只做过标准计算机视觉任务训练的深度网络，不使用任何情感数据，也不做额外训练，仅对其特征做线性解码，去预测人们对物体、面孔、风景和艺术图像的唤醒度、效价和美感评分，覆盖两个数据集。纯感知模型解释了这三项平均评分中大部分可解释方差。对不同层，以及随机初始化、类别监督和自监督模型的比较表明，关键在于从多样视觉经验中学到的丰富的“前概念”抽象。
- 方法: 像神经科学家解码神经记录那样，从 180 个预训练视觉模型的特征中线性解码人类情感评分。
- 论文: https://doi.org/10.1073/pnas.2306025121 (PNAS) doi:10.1073/pnas.2306025121
- 页面: https://doi.org/10.1073/pnas.2306025121

#### We're Different, We're the Same: Creative Homogeneity Across LLMs — Emily Wenger, Yoed Kenett (2025)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 语言模型, 人类
- 核心想法: 模型不同，想象力相同：同质化是大模型这个“物种”的共性。
- 内容: 创意产出变窄，是某个聊天机器人的怪癖，还是大模型的通病？Wenger 和 Kenett 让人类和一大批大模型回答标准化创造力测试，并比较群体层面的多样性。即便控制了回答结构等因素，不同大模型的回答之间仍远比不同人的回答之间更相似。这意味着换一个模型并不能找回多样性。
- 方法: 让人类与多款大模型完成标准化创造力测试，比较群体层面的回答多样性。
- 注: 未能从 arXiv 页面取得开放许可的图，卡片暂无图片。
- 论文: https://arxiv.org/abs/2501.19361 (arXiv preprint)
- 页面: https://arxiv.org/abs/2501.19361

#### The human-authorship halo: attribution bias in literary style evaluation by humans and AI — Wouter Haverals, Meredith Martin (2025)
- 类型: 论文 · 状态: 预印本 · 系统: 人类, 语言模型
- 核心想法: 机器评论家学会了我们对机器艺术的偏见，而且比我们更固执。
- 内容: 作者以 Raymond Queneau 的《Exercises in Style》为材料，让 556 名读者和 13 个 AI 模型在盲评、真实标签和互换标签三种条件下评价 Queneau 原文与 GPT-4 仿写。两者都偏向“人写的”，但 AI 的偏向强 2.5 倍（+34.3 个百分点，人类为 +13.7），一个 14×14 的 AI 评审者与创作者矩阵也确认了这一点（+25.8 个百分点）。标签甚至让评审者颠倒标准：同样的特征，归属不同作者就得到相反的评价。
- 方法: 两项受控实验，使用盲评、真实标签与反事实标签；评审包括人类读者和 13–14 个 AI 模型。
- 注: arXiv 早期版本题为《Everyone prefers human writers, including AI》。
- 论文: https://arxiv.org/abs/2510.08831 (arXiv preprint)
- 页面: https://arxiv.org/abs/2510.08831

#### Homogenization Effects of Large Language Models on Human Creative Ideation — Barrett R. Anderson, Jash Hemant Shah, Max Kreminski (2024)
- 类型: 论文 · 状态: 同行评审 · 系统: 人类, 语言模型
- 核心想法: 每个人的点子都更多了，每个人的点子也更像了。
- 内容: 在一项 36 人的对照研究中，参与者分别借助 ChatGPT 或另一种创意支持工具完成发散思维任务。使用 ChatGPT 时，不同用户提出的想法在语义上更加趋同，正如“同质化”假设所预言；尽管每个人想出的点子更多、也更详细。ChatGPT 用户还觉得自己对这些想法的责任更小。
- 方法: 在类 Torrance 任务上比较 ChatGPT 与非大模型创意工具，用用户间的嵌入相似度衡量同质化。
- 注: 据通讯作者主页，发表于 ACM Creativity & Cognition 2024 并获最佳论文；此处引用 arXiv 版本。
- 论文: https://arxiv.org/abs/2402.01536 (ACM Creativity & Cognition 2024)
- 页面: https://arxiv.org/abs/2402.01536

#### Integrative processing in artificial and biological vision predicts the perceived beauty of natural images — Sanjeev Nara, Daniel Kaiser (2024)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 当视觉系统能把局部折叠成一个整体时，图像就显得美。
- 内容: Nara 和 Kaiser 衡量深度网络对一张图像的“整合程度”：网络对整幅场景的响应，偏离其对各个局部响应平均值的程度。在一个为场景分类训练的 VGG16 中，这个整合分数在四项刺激和设计各不相同的研究中都能预测自然图像的美感评分。配套的 fMRI 研究发现，人脑场景选择区（PPA）中的整合加工同样能预测美感。
- 方法: 在场景训练的 VGG16 中计算整体与局部激活的偏离，与四项行为研究的美感评分关联，并在 fMRI 模式上做同样分析。
- 论文: https://doi.org/10.1126/sciadv.adi9294 (Science Advances) doi:10.1126/sciadv.adi9294
- 页面: https://doi.org/10.1126/sciadv.adi9294

#### Generative AI enhances individual creativity but reduces the collective diversity of novel content — Anil R. Doshi, Oliver P. Hauser (2024)
- 类型: 论文 · 状态: 同行评审 · 系统: 人类, 语言模型
- 核心想法: 机器的点子抬高了每个写作者的上限，却压低了整座图书馆的多样性。
- 内容: 在一项在线实验中，293 名写作者或独立写短篇故事，或可以获得 GPT-4 提供的 1 个或 5 个故事构思，再由 600 名评审打分。AI 构思让故事显得更有创意、写得更好、更有趣，对创造力较低的写作者帮助最大（使用 5 个构思时新颖性提高 8.1%）。但借助 AI 写出的故事彼此更相似：个人变好了，整体却变窄了，形成一种社会困境。
- 方法: 在线随机实验，三种条件（纯人工、1 个 GPT-4 构思、5 个 GPT-4 构思）；用评审打分和故事之间的嵌入相似度衡量。
- 论文: https://doi.org/10.1126/sciadv.adn5290 (Science Advances) doi:10.1126/sciadv.adn5290
- 页面: https://doi.org/10.1126/sciadv.adn5290

#### Using Multimodal Deep Neural Networks to Disentangle Language from Visual Aesthetics — Colin Conwell, Christopher Hamblin, Chelsea Boccagno, David Mayo, … Andrei Barbu (2024)
- 类型: 论文 · 状态: 预印本 · 方式: 计算机内 · 系统: 人类, 视觉模型, 多模态模型, 语言模型
- 核心想法: 美也许藏在语言之下：只看图的特征，预测美感几乎和加上语言一样好。
- 内容: 觉得一张图美，有多少来自说不出的感知，又有多少来自说得出的知识？作者分别从单模态视觉模型、与语言对齐的视觉模型以及语言模型中线性解码，预测人们对自然图像的美感评分。单模态视觉模型（如 SimCLR）解释了绝大部分可解释方差；与语言对齐的模型（如 SLIP）只带来小幅提升；再经 GPT-2 生成图像描述，则没有任何额外收益。
- 方法: 对 SimCLR、SLIP 和 CLIPCap/GPT-2 的特征做受控比较，用线性回归预测美感评分。
- 论文: https://arxiv.org/abs/2410.23603 (arXiv preprint)
- 页面: https://arxiv.org/abs/2410.23603

#### Neural mechanisms underlying the hierarchical construction of perceived aesthetic value — Kiyohito Iigaya, Sanghyun Yi, Iman A. Wahle, Sandy Tanwisuth, … John P. O'Doherty (2023)
- 类型: 论文 · 状态: 同行评审 · 方式: 非侵入式 · 系统: 人类, 视觉模型
- 核心想法: 大脑构建“我喜欢”的方式和深度网络很像：先有特征，后有价值。
- 内容: 六名被试在四天的 fMRI 扫描中各自为 1000 幅不同画作打分。结果显示审美价值是分层构建的：低层与高层特征分布在早期和晚期视觉皮层，并延伸到顶叶和外侧前额叶，再汇聚成内侧前额叶中的整体价值信号。这种全脑范围的计算，与一个改造后用于预测评分的深度卷积网络（VGG-16）的计算相似。
- 方法: 密集采样 fMRI（6 人 × 1000 幅画），用线性特征求和模型和 VGG-16 特征分析体素响应及功能耦合。
- 注: 图中画作为 Jean Metzinger 的《Portrait of Albert Gleizes》（公有领域，RISD Museum），论文中已注明。数据与代码见 github.com/kiigaya/Art。
- 论文: https://doi.org/10.1038/s41467-022-35654-y (Nature Communications) doi:10.1038/s41467-022-35654-y
- 页面: https://doi.org/10.1038/s41467-022-35654-y
- 数据: https://github.com/kiigaya/Art

#### ImageReward: Learning and Evaluating Human Preferences for Text-to-Image Generation — Jiazheng Xu, Xiao Liu, Yuchen Wu, Yuxuan Tong, … Yuxiao Dong (2023)
- 类型: 模型 · 状态: 预印本 · 方式: 计算机内 · 系统: 多模态模型, 人类
- 核心想法: 品味一旦成了可微分的分数，生成器就可以被训练着去攀爬它。
- 内容: ImageReward 是一个通用的文生图人类偏好奖励模型，训练数据为通过系统化“评分加排序”流程收集的 13.7 万条专家比较。在人工评估中，它优于现有的评分模型和指标。作者还提出了奖励反馈学习（ReFL），直接针对这个评分器来微调扩散模型。
- 方法: 在专家对生成图像的评分与排序上训练奖励模型；用 ReFL 针对该奖励微调潜扩散模型。
- 论文: https://arxiv.org/abs/2304.05977 (arXiv preprint)
- 页面: https://arxiv.org/abs/2304.05977
- 代码: https://github.com/THUDM/ImageReward

#### Pick-a-Pic: An Open Dataset of User Preferences for Text-to-Image Generation — Yuval Kirstain, Adam Polyak, Uriel Singer, Shahbuland Matiana, … Omer Levy (2023)
- 类型: 数据集 · 状态: 预印本 · 方式: 计算机内 · 系统: 多模态模型, 人类
- 核心想法: 在品味发生的地方收集它（用户的点击），再把它变成模型可以追逐的奖励。
- 内容: 图像生成的人类偏好数据过去基本掌握在公司手里。作者做了一个网页应用，让用户生成图像并挑出更喜欢的一张，由此建成大型开放数据集 Pick-a-Pic，包含提示词和真实用户的选择。在其上训练的 CLIP 评分模型 PickScore 预测人类偏好的效果优于其他自动指标，与人类对模型的排名也更一致，还能通过重新排序输出来改进现有生成器。
- 方法: 用网页应用记录用户对生成图像的两两偏好，再以偏好目标微调 CLIP 得到 PickScore。
- 论文: https://arxiv.org/abs/2305.01569 (arXiv preprint)
- 页面: https://arxiv.org/abs/2305.01569

#### LAION-Aesthetics — Christoph Schuhmann, Romain Beaumont (LAION) (2022)
- 类型: 模型 · 方式: 计算机内 · 系统: 多模态模型, 人类
- 核心想法: 一个只有一层的“美的评委”坐在 Stable Diffusion 上游，悄悄定下了一代模型的品味。
- 内容: LAION 审美预测器只是 CLIP ViT-L/14 图像嵌入上的一个线性模型，用来预测人们会给一张图打几分（1–10 分）。第二版训练数据包括 17.6 万条 SAC 评分、1.5 万张评过分的 LAION-Logos 和约 25 万张 AVA 照片，随后用它把 LAION-5B 过滤成多个子集：5 分以上 6 亿对、6 分以上 1200 万对、6.5 分以上 62.5 万对。5 分以上的子集被用来训练 Stable Diffusion V1，于是这个小模型的品味，塑造了一代图像生成器学到的东西。
- 方法: 在 CLIP ViT-L/14 嵌入上做线性回归，训练数据为 SAC、LAION-Logos 与 AVA 评分，再应用于 23.7 亿张英文标注的 LAION 图像。
- 注: 项目博客，非同行评审论文。其训练评分来自特定的在线社区（SAC）和摄影比赛网站（AVA），所以它所理解的“美”相当狭窄。
- 页面: https://laion.ai/blog/laion-aesthetics/
- 代码: https://github.com/christophschuhmann/improved-aesthetic-predictor

#### CLIP knows image aesthetics — Simon Hentschel, Konstantin Kobs, Andreas Hotho (2022)
- 类型: 论文 · 状态: 同行评审 · 方式: 计算机内 · 系统: 多模态模型, 人类
- 核心想法: 语言监督教会了 CLIP 风格而不只是内容，所以它天生带着几分审美。
- 内容: 图像美学评估通常基于 ImageNet 分类模型微调，但内容分类任务可能丢掉了构图、光线和风格等与美学相关的信息。作者证明，以自然语言监督训练的 CLIP 是更好的起点：仅靠提示词，CLIP 无需训练就能判断美感；在 AVA 数据集上，基于 CLIP 特征的线性回归优于基于 ImageNet 特征的回归；微调 CLIP 只需少量训练轮次即可收敛，并超过微调后的 ImageNet 模型。
- 方法: 在 AVA 上分三步：把提示词判断转换为连续分数、在 CLIP 图像特征上做线性探针、完整微调，每一步都与 ImageNet ViT 对比。
- 注: 解释了为什么 LAION 审美预测器（laion-2022-aesthetics-predictor）这类基于 CLIP 的审美评分器行之有效。
- 论文: https://doi.org/10.3389/frai.2022.976235 (Frontiers in Artificial Intelligence) doi:10.3389/frai.2022.976235
- 页面: https://doi.org/10.3389/frai.2022.976235

#### Aesthetic preference for art can be predicted from a mixture of low- and high-level visual features — Kiyohito Iigaya, Sanghyun Yi, Iman A. Wahle, Koranis Tanwisuth, John P. O'Doherty (2021)
- 类型: 论文 · 状态: 同行评审 · 系统: 人类, 视觉模型
- 核心想法: 对艺术的品味，看起来像是对视觉网络早已具备的特征做加权求和。
- 内容: 喜不喜欢一幅画，能否从画面本身预测？Iigaya 等人发现，人们对画作的评分可以用一组共同的、可解释的特征加权组合来解释，既有低层视觉特征，也有高层视觉特征，在个体内部和个体之间都成立。而这些特征会在一个只为物体识别而训练的深度卷积网络中逐层自然浮现。
- 方法: 收集在线画作评分，建立线性特征求和模型，并在只训练过物体识别的深度卷积网络各层中检验同样的特征。
- 注: 后续的 fMRI 研究见 iigaya-2023-hierarchical-aesthetic-value。同期配有 News & Views 评论《Beauty is in the eye of the machine》（Zhang & Kreiman 2021）。
- 论文: https://doi.org/10.1038/s41562-021-01124-6 (Nature Human Behaviour) doi:10.1038/s41562-021-01124-6
- 页面: https://neuroscience.caltech.edu/news/computers-predict-peoples-tastes-in-art

## 研究团队与人物

### 研究者

- **Jean-Rémi King (Meta FAIR Brain & AI / ENS–CNRS)** (巴黎，法国) — 主持 Meta 的 Brain & AI 研究：从 MEG/EEG/fMRI 解码语音、图像与打字内容，并用脑编码模型比较深度网络与人脑。 策展人注: Amber 列出的五条最该追的线之一（Kamitani、Horikawa、Huth、Jean-Rémi King、Phillip Isola）。先读 Défossez 等 2023 年 Nature Machine Intelligence 的非侵入语音解码，再读 TRIBE（Algonauts 2025 冠军）看他转向脑基础模型。他的工作大多先发 arXiv。 https://kingjr.github.io/
- **Nikhil Singh (Dartmouth College; formerly MIT Media Lab)** (汉诺威，美国) — 研究人机交互、音乐与音频以及多模态机器学习；与 Manuel Cherep、Pattie Maes 合作的 Music Discovery 论文（在 MusicGen 中用稀疏自编码器发现概念）的第一作者。 策展人注: 先读 singh-2025-music-discovery 并打开它的仪表板；代码发布在 Papaya Research 的 GitHub 组织下。 https://www.media.mit.edu/people/nsingh1/overview/
- **Phillip Isola (MIT CSAIL)** (剑桥（马萨诸塞），美国) — 研究表征学习与视觉；柏拉图表征假说的作者之一，该假说认为在不同数据和模态上训练的模型正趋向对现实的同一种表征。 策展人注: Amber 列出的五条最该追的线之一（Kamitani、Horikawa、Huth、Jean-Rémi King、Phillip Isola）。先读《The Platonic Representation Hypothesis》（Huh、Cheung、Wang 与 Isola，ICML 2024；arXiv 2405.07987）；本站「趋同」领域的大部分工作都在回应它。 https://web.mit.edu/phillipi/
- **Tomoyasu Horikawa (NTT Communication Science Laboratories)** (神奈川，日本) — 研究看到和回忆的内容在大脑中如何表征，并借助语言模型把 fMRI 活动转写成描述性文字（Mind Captioning）。 策展人注: Amber 列出的五条最该追的线之一（Kamitani、Horikawa、Huth、Jean-Rémi King、Phillip Isola）。先读 2025 年 Science Advances 的 Mind captioning（单作者），它解码的是结构化描述而不是类别标签；再读他与 Kamitani 合作、由他领衔的 2013 年梦境解码。 https://www.kecl.ntt.co.jp/people/tomoyasu.horikawa.hp/
- **Haggai Maron (Technion / NVIDIA Research)** (海法与特拉维夫，以色列) — 以色列理工学院助理教授、NVIDIA Research 高级研究科学家，研究面向具有对称结构对象的深度学习：集合、图、点云与权重空间。获得 ERC 启动基金项目“面向神经制品的几何深度学习”（2026）。 策展人注: 权重空间学习中关于对称性的一支：DWSNets（ICML 2023）与 Graph Metanetworks（ICLR 2024）。 https://haggaim.github.io/
- **Kenneth O. Stanley** — 研究者，与 Joel Lehman 一起提出了新颖性搜索，并合著了《Why Greatness Cannot Be Planned》一书。 策展人注: 这个子领域的思想源头：不再为目标优化，而是去寻找有趣之物。他也是 ELM、OMNI、QDAIF 与 ASAL 的合著者。 https://www.kenstanley.net/
- **Marcello Ienca (Technical University of Munich)** (慕尼黑，德国) — 慕尼黑工业大学 AI 与神经科学伦理教授，领导 AI 与神经科学伦理实验室，并任医学与技术伦理研究所副所长；自 2026 年起任国际神经伦理学会主席。 策展人注: 他与 Roberto Andorno 在 2017 年提出了神经技术时代的新人权；还撰写了欧洲委员会 2021 年的神经技术报告，以及从 GDPR 角度分析“心理数据”的论文。 https://get.med.tum.de/en/people/marcello-ienca
- **Neel Nanda (Google DeepMind)** (伦敦，英国) — 领导 Google DeepMind 的机制可解释性团队；以逆向解析 grokking、TransformerLens 库、Gemma Scope 稀疏自编码器以及大量入门教学材料著称。 策展人注: 入门的最佳路径：先看他博客上的入门指南，再读《Progress measures for grokking via mechanistic interpretability》（ICLR 2023）。Gemma Scope 的开放 SAE 可在 Neuronpedia 上浏览。 https://www.neelnanda.io/
- **Nita Farahany (Duke University)** (达勒姆，美国) — 法学教授与伦理学者，在消费级神经技术和职场脑监测日益普及的背景下，主张确立「认知自由」权。 策展人注: 读她的书《The Battle for Your Brain》（2023），这是面向用神经数据做设计的人、讲清法律利害的最易读的一本。 https://law.duke.edu/fac/farahany
- **Rafael Yuste (Columbia NeuroTechnology Center)** (纽约，美国) — 用光学方法研究皮层回路的神经生物学家，参与推动美国 BRAIN 计划，并倡导保护心理隐私与身份的「神经权利」。 策展人注: 读《Four ethical priorities for neurotechnologies and AI》（Nature 2017），再关注他担任主席的 Neurorights Foundation。 https://ntc.columbia.edu/
- **Tuukka Ruotsalo (LUT University; earlier University of Helsinki and University of Copenhagen)** (拉赫蒂，芬兰) — 主持一系列脑机接口研究：把 EEG 作为反馈来引导生成模型，从生成符合某个感知类别的图像，到生成符合个人品味的人脸。 策展人注: 先看 kangassalo-2020-neuroadaptive-generative-modelling 和 spape-2021-personally-attractive-images 两个条目中的实验室视频。 https://www.lut.fi/en/profiles/tuukka-ruotsalo

### 实验室与研究组

- **Bonner Lab (Johns Hopkins) · Michael Bonner** (巴尔的摩，美国) — 认知神经科学与深度学习交叉：研究许多神经网络共有哪些视觉表征维度，以及这些普遍维度是否正是能预测视觉皮层的那些。 策展人注: 读 Chen 与 Bonner 的《Universal dimensions of visual representation》（arXiv 2024）：网络之间共享的维度正是与大脑对齐的维度，可视为柏拉图表征假说的实证对应。 https://www.bonnerlab.org/
- **Bridging AI and Neuroscience group (MPI-SWS) · Mariya Toneva** (萨尔布吕肯，德国) — 用人在阅读和听语言时的脑记录来解释语言模型，并用脑数据微调模型（brain-tuning），让模型更像大脑、语义理解更好。 策展人注: 先读 Toneva 与 Wehbe（NeurIPS 2019），了解用大脑来解释 NLP 模型的思路；再读 brain-tuning 论文（Moussa、Klakow 与 Toneva，arXiv 2410.09230）。 https://mtoneva.com/
- **Chang Lab (UCSF) · Edward Chang** (旧金山，美国) — 用高密度皮层脑电（ECoG）研究言语的神经编码，并开发语音神经假体，把尝试说话转成文字、合成语音和会说话的数字化身。 策展人注: 侵入式（皮层表面 ECoG）。先读 Moses 等 2021 年 NEJM（首次为构音障碍患者解码出词语），再读 Metzger 等 2023 年 Nature（文字、语音和化身）。 https://changlab.ucsf.edu/
- **Courtine Lab (EPFL) / .NeuroRestore** (洛桑，瑞士) — 靶向硬膜外脊髓刺激，以及无线脑–脊接口，让脊髓损伤者重新站立和行走；.NeuroRestore 是 EPFL、CHUV 与 UNIL 联合的临床转化中心。 策展人注: 侵入式（皮层植入加脊髓刺激器）。读 Lorach 等 2023 年 Nature 的脑–脊接口：从皮层读出意图，再写回脊髓。 https://www.neurorestore.swiss/
- **Cyborg Psychology (MIT Media Lab) · Pat Pataranutaporn** (剑桥（马萨诸塞），美国) — 研究人与 AI 如何相互塑造心智；在本领域，他们做的是把聊天机器人的内部激活（人格特质向量）展示给用户、帮助用户预判其行为的界面。 策展人注: Amber 问 Pat 组在这个方向做得怎样。坦白说：他们研究的是人工神经网络的表征，而不是大脑。Neural Transparency（IUI 2026，80 人实验）用对比系统提示之间的激活差得到人格特质向量，在模型回复前展示给用户；后续预印本（arXiv 2605.15455，246 名参与者）追踪多轮对话中的漂移；《Neural Representations as New Modes of Interactivity》（arXiv 2611.17058，2026 年 11 月）是他们把激活当作交互材料的立场文章。整体还处在早期、小规模的 HCI 阶段，方法基于常见的 steering vector，但它是本站内容与 HCI 最直接的桥梁。做类似工作的组：Harvard Insight + Interaction Lab（TalkTuner）、Transluce、Bau 实验室 / NDIF、Goodfire 和 Neuronpedia。 https://www.media.mit.edu/groups/cyborg-psychology/overview/
- **Fluid Interfaces (MIT Media Lab) · Pattie Maes & Adam Haar Horowitz** (剑桥（马萨诸塞），美国) — 设计增强认知的可穿戴与 AI 系统；Adam Haar Horowitz 的 Dormio 用传感手套和定时语音提示干预入睡期的梦（定向梦境孵化）。 策展人注: 与 Amber 从 HCI 角度看梦最接近。读《Dormio: A targeted dream incubation device》（Consciousness and Cognition 2020）。非侵入、技术门槛低；它影响的是梦的内容，并不解码脑信号。 https://www.media.mit.edu/groups/fluid-interfaces/overview/
- **Hasson Lab (Princeton) with Ariel Goldstein (Hebrew University)** (普林斯顿，美国 / 耶路撒冷，以色列) — 用颅内（ECoG）记录研究自然对话和听故事中的语言加工，并把大脑的加工与大语言模型的上下文嵌入作比较。 策展人注: 数据来自癫痫患者的颅内记录。读 Goldstein 等 2022 年 Nature Neuroscience：大脑像 GPT-2 一样预测下一个词并对意外作出反应。 https://hassonlab.princeton.edu/
- **Huth Lab (UC Berkeley; UT Austin until 2025)** (伯克利，美国) — 让每位被试听数小时故事、采集大量 fMRI，建模大脑如何表征自然语言的意义，并从非侵入记录中解码连续语言。 策展人注: Amber 列出的五条最该追的线之一（Kamitani、Horikawa、Huth、Jean-Rémi King、Phillip Isola）。先读 Tang 等 2023 年 Nature Neuroscience 的语义解码器（能恢复听到和想象的故事大意），再读 2016 年的语义地图。Huth 于 2025 年把实验室从 UT Austin 搬到了 UC Berkeley。 https://huthlab.github.io/
- **Kamitani Lab (Kyoto University / ATR)** (京都，日本) — 用 fMRI 解码人看到、想象和梦到的内容，并借助深度网络特征从脑活动重建图像。 策展人注: Amber 列出的五条最该追的线之一（Kamitani、Horikawa、Huth、Jean-Rémi King、Phillip Isola）。Kamitani 组奠定了现代视觉解码的基本做法：先读 2013 年 Science 的梦境解码，再读 2019 年 PLOS Comp Bio 的 Deep image reconstruction。 https://kamitani-lab.ist.i.kyoto-u.ac.jp/
- **Neural Prosthetics Translational Laboratory (Stanford) · Frank Willett** (斯坦福，美国) — 为瘫痪者开发皮层内脑机接口（BrainGate 临床试验的一部分）：从运动皮层微电极阵列解码手写、尝试说话以及内心言语。 策展人注: 侵入式，参与者人数很少。按顺序读：手写（Nature 2021）、语音神经假体（Nature 2023）、内心言语（Cell 2025），后者还测试了防止解码用户不想说出的念头的保护机制。 https://nptl.stanford.edu/
- **Nishimoto Lab (Osaka University / NICT CiNet) with Yu Takagi** (大阪，日本) — 用 fMRI 为自然视觉与认知建立编码和解码模型；与 Yu Takagi 合作，用潜在扩散模型重建被试看到的图像。 策展人注: Takagi 与 Nishimoto 的扩散模型重建（bioRxiv 2022，CVPR 2023）掀起了基于 Stable Diffusion 的解码潮；Nishimoto 2011 年在 Gallant 实验室做的电影重建是经典前作。 https://nishimotolab.org/
- **UC Davis Neuroprosthetics Lab · Sergey Stavisky & David Brandman** (萨克拉门托，美国) — 在一名渐冻症（ALS）BrainGate2 参与者身上用皮层内电极做语音神经假体：快速校准、可日常使用的语音转文字，以及即时语音合成。 策展人注: 侵入式，结果来自单个参与者。先读 Card 等 2024 年 NEJM（长期日常使用），再读 Wairagkar 等 2025 年 Nature（实时合成语音）。 https://neuroprosthetics.science/
- **ACIDS (IRCAM)** (巴黎，法国) — IRCAM RepMus 团队中的人工创造智能与数据科学（ACIDS）小组，用深度生成模型研究音乐创造力。开源工具包括 RAVE、FlowSynth 和 Neurorack。 策展人注: RAVE 让潜空间可以在 Max/MSP 与 Pure Data 中被演奏，本栏许多 NIME 潜空间乐器都建立在它之上。 https://acids-ircam.github.io/
- **Adaptive & Intelligent Robotics Lab (Imperial College London)** (伦敦，英国) — Antoine Cully 的实验室研究质量多样性算法（包括无监督的行为描述子），并把它们用于机器人、人工生命和生成模型。 策展人注: 推荐阅读 faldor-2024-leniabreeder，以及在扩散模型激活空间中运行 QD 的 janmohamed-2026-spectral-qd-diffusion。 https://www.imperial.ac.uk/adaptive-intelligent-robotics/
- **AIML Lab, University of St. Gallen · Damian Borth** (圣加仑，瑞士) — 圣加仑大学计算机科学研究所的人工智能与机器学习教席，研究表征学习、遥感，以及大约自 2019 年起的“从已训练网络群体中学习”（权重空间学习）。 策展人注: Weight Space Labs 背后这条权重空间研究脉络的学术根据地。先读 Hyper-Representations、Model Zoos 数据集，再读 SANE。 https://hsg-aiml.github.io/
- **ATR Brain Information Communication Research Laboratory · Mitsuo Kawato** (京都，日本) — 计算神经科学实验室，提出解码神经反馈（DecNef）：用 fMRI 解码器给出奖励反馈，让人在不知道目标内容的情况下学会产生特定脑活动模式。 策展人注: 这是向表征「写入」最清楚的非侵入例子。读 Shibata 等 2011 年 Science：在从未呈现刺激的情况下产生知觉学习。 https://bicr.atr.jp/
- **Bau Lab (Northeastern University) · David Bau** (波士顿，美国) — 在神经网络内部定位并编辑知识，并主持美国国家深度推理设施 NDIF，让研究者远程访问大型开放权重模型的内部。 策展人注: 先读 ROME《Locating and Editing Factual Associations in GPT》（NeurIPS 2022）；如果想在没有自己 GPU 的情况下对大模型做实验，再读 NNsight/NDIF 论文。 https://baulab.info/
- **Critical Matter Group (MIT Media Lab, Behnaz Farahi)** (剑桥（马萨诸塞州），美国) — MIT Media Lab 的研究组，由 Behnaz Farahi 领导，创作由身体与大脑驱动的响应式材料与装置。 https://www.media.mit.edu/groups/critical-matter/overview/
- **DiCarlo Lab (MIT) · James DiCarlo** (剑桥（马萨诸塞），美国) — 逆向工程灵长类的物体识别：记录猴子腹侧视觉皮层，检验深度网络能否作为其模型，并用模型合成能驱动指定神经元的图像。 策展人注: 先读 Yamins 等 2014 年 PNAS（任务优化的网络能预测 IT 皮层反应），再读 Bashivan、Kar 与 DiCarlo 2019 年 Science（用合成图像控制神经元）。该实验室参与创建了 Brain-Score。 https://dicarlolab.mit.edu/
- **E11 Bio** (阿拉米达，美国) — 非营利的聚焦型研究机构，借助蛋白质条形码、膨胀显微和机器学习（PRISM），目标是把全脑连接组学的成本降到足以做整只小鼠脑。 策展人注: 读 PRISM 技术页和 2025 年预印本：用光学显微镜而不是电镜来追踪神经元。2024 年的路线图对小鼠全脑连接组的成本给出了冷静的估算。 https://e11.bio/
- **Eleos AI Research** (美国（非营利）) — 一家非营利机构，致力于理解并应对 AI 系统可能具有的道德地位：研究 AI 意识与福利，评估前沿模型，并为 AI 公司和政策制定者提供建议。 策展人注: 这一领域中关于模型福利的一面。先读本站收录的《Taking AI Welfare Seriously》（Long 等，2024）和《Consciousness in Artificial Intelligence》（Butlin 等，2023）。 https://eleosai.org/
- **EvLab (MIT) · Evelina Fedorenko** (剑桥（马萨诸塞），美国) — 用 fMRI 和颅内数据研究人类语言网络，并检验哪些语言模型最能预测它的反应。 策展人注: 读 Schrimpf 等 2021 年 PNAS：以预测下一个词为目标的模型最能预测语言网络的反应，是 LLM 与大脑对齐研究的奠基结果之一。 https://evlab.mit.edu/
- **Flowers Lab (Inria)** (波尔多，法国) — Inria 的研究团队，研究好奇心驱动的学习与内在动机目标探索，并将其用于在 Lenia 等自组织系统中自动发现图案与智能体。 策展人注: 率先用学习到的表征去搜索 Lenia。推荐阅读 reinke-2019-imgep-lenia、etcheverry-2020-holmes 和 hamon-2024-sensorimotor-lenia。 https://flowers.inria.fr/
- **Gallant Lab (UC Berkeley) · Jack Gallant** (伯克利，美国) — 开创了基于 fMRI 的自然视觉与语言体素级编码模型，并首次从脑活动重建电影画面。 策展人注: 本页许多团队都出自这里（Nishimoto、Huth）。读 Nishimoto 等 2011 年 Current Biology 和 Huth 等 2016 年 Nature。 https://gallantlab.org/
- **GEM Lab (Generative Modeling Lab, Virginia Tech) · Pinar Yanardag** (布莱克斯堡，美国) — 研究图像生成模型如何表征概念，以及如何在无需提示词或标注的情况下找到并利用其潜在方向。 策展人注: 先读 NoiseCLR（CVPR 2024）了解无监督方向发现，再读 ConceptAttention（ICML 2025）看概念在扩散 Transformer 中的位置。 https://gemlab-vt.github.io/
- **GLADIA (Sapienza University of Rome) · Emanuele Rodolà** (罗马，意大利) — 研究模型之间的潜空间通信：相对表征、潜空间翻译、模型拼接与合并。 策展人注: 「表征之间迁移」最主要的学术阵地。读《Relative representations enable zero-shot latent space communication》（ICLR 2023）。也是 UniReps 的组织方之一。 https://gladia.di.uniroma1.it/
- **Hebart Lab (Justus Liebig University Giessen / MPI CBS) · Martin Hebart** (吉森 / 莱比锡，德国) — 大规模研究物体在心智和大脑中的表征，主持 THINGS 计划：一套共享的物体概念与图像，配有 fMRI、MEG 和数以百万计的行为判断。 策展人注: 读 THINGS-data（eLife 2023）。许多脑与模型比较的论文都用同一套刺激，因此结果可以互相对照。 https://hebartlab.com/
- **Iigaya Lab (Columbia University) · Kiyohito Iigaya** (纽约，美国) — 计算精神病学实验室，用特征模型、深度网络和 fMRI 研究人如何构建价值，包括对艺术的审美价值。 策展人注: 先读 Iigaya 等 2021（Nature Human Behaviour），再读与 Caltech 的 John O'Doherty 合作的 fMRI 后续研究 Iigaya 等 2023（Nature Communications）。 https://www.iigayalab.com/
- **Insight + Interaction Lab (Harvard) · Fernanda Viégas & Martin Wattenberg** (剑桥（马萨诸塞），美国) — 面向 AI 内部机制的可视化与 HCI：在序列模型中探测世界模型（Othello-GPT），以及一个展示并让用户调节聊天机器人「对用户的内部画像」的仪表盘（TalkTuner）。 策展人注: 是 Pat 组 Neural Transparency 最直接的前作。读《Designing a Dashboard for Transparency and Control of Conversational AI》（arXiv 2406.07882）。实验室网站现注明已不再活跃，作为档案保留。 https://insight.seas.harvard.edu/
- **Intelligent Biomedical Systems Lab (Indiana University) · Feng Guo** (布卢明顿，美国) — 生物工程实验室，打造了 Brainoware：把多电极阵列上的脑类器官当作自适应储备池计算机，用于语音识别和时间序列预测。 策展人注: 读 Cai 等 2023 年 Nature Electronics（在 Amber 的清单上）。任务规模很小，类器官充当的是储备池，并不像网络那样被训练。 https://luddy.iu.edu/people/guo-feng.html
- **Intelligent Instruments Lab (University of Iceland)** (雷克雅未克，冰岛) — 冰岛大学一个由欧洲研究理事会（ERC）资助的实验室，设计内嵌创造性 AI 的乐器，并研究人们如何演奏它们。 策展人注: NIME 上基于 RAVE 的乐器的重要据点（Stacco 2024、TECHNO-UTOPIA 2026）。 https://iil.is/
- **Interdisciplinary Centre for Computer Music Research (ICCMR), University of Plymouth** (英国普利茅斯) — Eduardo Miranda 领导的计算机音乐研究中心，为重度残障者开发脑机音乐接口（BCMI），并由此组建 Paramusical Ensemble。 策展人注: 先读 2011 年 Music and Medicine 的论文，再看 Activating Memory 的演出片段；Miranda 编的 Guide to Brain-Computer Music Interfacing（2014）是这个领域的手册。 https://www.plymouth.ac.uk/research/iccmr
- **Jeff Clune's Lab (University of British Columbia)** (温哥华，加拿大) — Jeff Clune 的研究组研究开放性、质量多样性与“能生成 AI 的算法”，包括把基础模型当作“什么有趣”的评判者。 策展人注: 从 Innovation Engine（2015/2016）到 QDHF、OMNI 和 OMNI-EPIC，这条线都出自该组。先读 nguyen-2016-innovation-engines，再读 zhang-2023-omni。 https://www.jeffclune.com/
- **Kanwisher Lab (MIT) · Nancy Kanwisher** (剑桥（马萨诸塞），美国) — 用 fMRI 绘制人脑的功能组织，从梭状回面孔区（FFA）开始；如今借助深度网络追问大脑为何会形成专门化脑区。 策展人注: 经典是 1997 年 J Neurosci 的 FFA 论文；近期工作用面孔和物体训练网络，看专门化是否会自发出现。 https://web.mit.edu/bcs/nklab/
- **Kübler group, Interventionspsychologie, University of Würzburg** (德国维尔茨堡) — Andrea Kübler 的教席，为 ALS 与闭锁综合征患者开发脑机接口，其中包括被 ALS 艺术家在家使用的 P300 脑绘画。 https://www.psychologie.uni-wuerzburg.de/int/projekte/brain-painting/
- **Lichtman Lab (Harvard) · Jeff Lichtman** (剑桥（马萨诸塞），美国) — 电镜连接组学；与 Google 合作，在突触分辨率下重建了一立方毫米的人类颞叶皮层（H01，约 1.4 PB）。 策展人注: 读 Shapson-Coe 等 2024 年 Science《A petavoxel fragment of human cerebral cortex reconstructed at nanoscale resolution》。实验室网站屏蔽脚本访问，因此链接指向他在哈佛 MCB 的主页。 https://www.mcb.harvard.edu/directory/jeff-lichtman/
- **MedARC · Paul Scotti** (线上开放协作) — 开放的社区研究组，做出了 MindEye 和 MindEye2：用对比学习和扩散先验从 fMRI 重建看到的图像；MindEye2 对新被试只需约 1 小时数据。 策展人注: 读 MindEye2（arXiv 2403.11207；ICML 2024）。研究在 Discord 上公开进行，是外部人员参与脑解码的一个范例。 https://www.medarc.ai/
- **NerDS Lab (University of Pennsylvania) · Eva Dyer** (费城，美国) — 面向神经数据的机器学习；打造了 POYO：把单个放电事件当作 token 的 Transformer，使同一个模型能跨动物、跨记录批次和跨设备训练。 策展人注: 读《A Unified, Scalable Framework for Neural Population Decoding》（NeurIPS 2023），这是放电层面基础模型的奠基论文之一。 https://nerdslab.github.io/
- **Neural Dynamics of Visual Cognition (Freie Universität Berlin) · Radoslaw Cichy** (柏林，德国) — 用 fMRI、EEG 和深度网络编码模型研究视觉皮层如何表征世界，并用计算机内实验挑选能控制脑响应的图像。 策展人注: 先读 gifford-2025-relational-neural-control（Nature Human Behaviour 2025）。Cichy 也是 Algonauts Project（algonauts）的共同发起人。 https://www.ewi-psy.fu-berlin.de/psychologie/arbeitsbereiche/neural_dyn_of_vis_cog/index.html
- **NEUROLIVE** (伦敦，英国) — 欧洲研究理事会资助的项目（Goldsmiths、UCL、马普经验美学研究所、Siobhan Davies Studios），在现场舞蹈演出中记录观众的大脑与身体。 https://neurolive.info/
- **Organoid Intelligence group (Johns Hopkins) · Thomas Hartung & Lena Smirnova** (巴尔的摩，美国) — 提出「类器官智能」（OI）概念，为用脑类器官做生物计算制定了研究纲领，并从一开始就让伦理学者和公众参与（《巴尔的摩宣言》）。 策展人注: 读 Frontiers in Science 的主文章（2023）。Hartung 本人估计，达到小鼠水平的 OI 系统可能还需要几十年。 https://www.frontiersin.org/journals/science/article-hubs/organoid-intelligence-a-new-biocomputing-frontier
- **Pașca Lab (Stanford) · Sergiu Pașca** (斯坦福，美国) — 构建人脑类器官与组装体（assembloid）研究发育和疾病，并把人类皮层类器官移植进大鼠脑中，使其融入神经回路。 策展人注: 读 Revah 等 2022 年 Nature（类器官移植），这是移植方向及相关伦理讨论的参照点。 https://med.stanford.edu/pascalab.html
- **RITMO Centre for Interdisciplinary Studies in Rhythm, Time and Motion (University of Oslo)** (奥斯陆，挪威) — 奥斯陆大学的研究中心，Kyrre Glette 的团队在这里把质量多样性与新颖性搜索用于声音合成和神经音频模型。 策展人注: 在声音领域做开放式搜索的主要团队。先读 jonsson-2026-sound-innovation-engines。 https://www.uio.no/ritmo/english/
- **Sinz Lab (University of Göttingen) · Fabian Sinz** (哥廷根，德国) — 构建视觉神经元的预测性“数字孪生”模型，并用它们合成“最兴奋输入”，近来也借助扩散模型。 策展人注: 先读 pierzchlewicz-2023-energy-guided-diffusion；该实验室的工作源于与 Andreas Tolias 合作的 inception loops（walker-2019-inception-loops）。 https://sinzlab.org/
- **Stanford NeuroAI Lab · Daniel Yamins** (斯坦福，美国) — 构建任务优化和自监督的神经网络，作为感觉皮层以及儿童和动物学习方式的模型。 策展人注: 「目标驱动」建模思路由此开始：先读 Yamins 等 2014 年 PNAS，再读 Zhuang 等 2021 年 PNAS——自监督模型与腹侧视觉通路的匹配度与监督模型相当。 https://neuroailab.stanford.edu/
- **Steve M. Potter Lab (Georgia Tech)** (亚特兰大，美国) — 神经工程实验室，在多电极阵列上培养神经元，并把它们接入“animat”和机器人；MEART 与 Silent Barrage 的活体“大脑”就养在这里。 https://potterlab.org/
- **SymbioticA (University of Western Australia)** (珀斯，澳大利亚) — 西澳大学的艺术实验室，致力于生命科学的研究、学习和动手实践；MEART、cellF 和 Revivification 都出自这里。 https://www.symbiotica.uwa.edu.au/
- **Tarr Lab (Carnegie Mellon University) · Michael Tarr** (匹兹堡，美国) — 视觉认知实验室，与 Leila Wehbe 合作提出了 BrainDiVE 和 BrainSCUBA：用扩散模型和语言模型为视觉皮层各区域的偏好生成图像与文字说明。 策展人注: 先读 luo-2023-braindive，再读 luo-2024-brainscuba。 https://sites.google.com/andrew.cmu.edu/tarrlab/
- **Tolias Lab (Stanford) · Andreas Tolias** (斯坦福，美国) — 大规模记录小鼠视觉皮层，并构建神经活动的「数字孪生」基础模型；是 MICrONS 和 Enigma 计划的核心团队之一。 策展人注: 读 Wang 等 2025 年 Nature：一个能泛化到新刺激类型的小鼠视觉皮层基础模型；再关注 Enigma 计划的规模化版本。实验室已从 Baylor 搬到斯坦福。 https://toliaslab.org/
- **Transluce** (旧金山，美国) — 非营利研究机构，开发理解 AI 系统的开放工具，包括为大语言模型每个神经元自动生成描述，以及用于探查模型内部的观测界面 Monitor。 策展人注: 除 Pat 组之外，另一个把可解释性当作界面问题来做的团队。先试用 Monitor 界面，再读《Scaling Automatic Neuron Description》。 https://transluce.org/
- **Tsao Lab (UC Berkeley) · Doris Tsao** (伯克利，美国) — 研究灵长类大脑如何表征面孔、物体和三维场景；发现面孔细胞编码低维面孔空间的坐标轴，因此可以从约 200 个神经元重建面孔。 策展人注: 读 Chang 与 Tsao 2017 年 Cell《The Code for Facial Identity in the Primate Brain》，是神经编码看起来像深度网络潜空间的清晰例子。 https://tsaolab.berkeley.edu/
- **van Dijk Lab (Yale) · David van Dijk** (纽黑文，美国) — 面向生物与医学的 AI；打造了 BrainLM：用掩码预测在大量 fMRI 记录上预训练的基础模型。 策展人注: 读《BrainLM: A foundation model for brain activity recordings》（bioRxiv 2023），是 fMRI 基础模型的参照点。 https://www.vandijklab.org/
- **Visual Inference Lab (Columbia) · Nikolaus Kriegeskorte** (纽约，美国) — 构建视觉的神经网络模型，并用人和灵长类的脑活动来检验；提出了表征相似性分析（RSA），这是比较大脑与模型的标准工具。 策展人注: 做任何脑与模型比较之前，先读 2008 年的 RSA 论文；再读 Khaligh-Razavi 与 Kriegeskorte 2014 年 PLOS Comp Bio，较早展示了深度监督网络可以解释 IT 皮层。实验室网站屏蔽脚本访问，因此链接指向他在哥伦比亚大学的主页。 https://www.vagelos.columbia.edu/profile/nikolaus-kriegeskorte-phd
- **Visual Neuroaesthetics Lab (VisNA, City College of New York) · Edward Vessel** (纽约，美国) — 研究审美体验的神经与计算基础，包括机器视觉特征能在多大程度上解释人类的美感。 策展人注: 先读 conwell-2025-perceptual-primacy-of-feeling（PNAS 2025）：180 个没有任何情感训练的视觉模型，解释了美感评分中大部分可解释方差。 https://visnalab.ccny.cuny.edu/

### 企业实验室与公司

- **Weight Space Labs (St. Gallen)** (圣加仑，瑞士) — 一家位于圣加仑的公司（Weight Space Labs AG），正在构建“神经网络的基础模型”：不在文本、图像或代码上训练，而是在其他网络的权重上训练。2026 年 12 月发布了 Theta，在 5 万个精选的 Hugging Face 模型上训练。 策展人注: 这就是 Amber 所说的 “whole weight lab”（她已确认是 weightspacelabs.ai）。它的研究脉络来自 Borth 在圣加仑的团队：超表征（NeurIPS 2021）、模型动物园（NeurIPS 2022）、SANE（ICML 2024）、NiNo（ICLR 2025）、GeoSANE（CVPR 2026）、WeightCLIP（ICML 2026），然后是 Theta。创始人还组织或指导了这里列出的三个权重空间研讨会。所列人员为 Theta 论文中署名 Weight Space Labs 的作者；据公司法律声明，Borth 为董事会主席。 https://weightspacelabs.ai/
- **Anthropic Interpretability team** (旧金山，美国) — 研究 Claude 模型的机制可解释性：用稀疏自编码器做字典学习、提取数百万个特征，并用归因图追踪模型回答背后的电路。 策展人注: 按顺序读：Towards Monosemanticity（2023）、Scaling Monosemanticity（2024）、On the Biology of a Large Language Model（2025）。最后一篇读起来像一篇研究模型的神经科学论文，这正是它出现在本站的原因。 https://www.anthropic.com/research
- **Blackrock Neurotech** (盐湖城，美国) — Utah 电极阵列和 NeuroPort 记录系统的制造商；包括 BrainGate 在内，大多数学术界皮层内脑机接口研究都用它的硬件。 策展人注: 侵入式。它的重要性在于基础设施：读 Willett、Stavisky 或 Hochberg 的论文时，电极通常都是 Utah 阵列。 https://blackrockneurotech.com/
- **Cortical Labs** (墨尔本，澳大利亚) — 在多电极阵列上培养人类神经元，并推出生物计算机 CL1；他们的 DishBrain 神经元在闭环中学会了玩 Pong。 策展人注: 读 Kagan 等 2022 年 Neuron。标题里的「sentience」一词招致强烈批评，建议与伦理类条目对照阅读。 https://corticallabs.com/
- **Eon Systems** (旧金山，美国) — 以全脑仿真为目标的公益公司；2026 年 3 月展示了基于 FlyWire 的果蝇脑模型驱动物理仿真果蝇身体、表现出多种行为。 策展人注: 来自公司自述，未经同行评审；其中的脑模型本身就是 Shiu 等 2024 年 Nature，身体耦合部分在发布时尚未公开。可作为最受关注的全脑仿真创业公司来关注，但需谨慎。 https://eon.systems/
- **FinalSpark** (沃韦，瑞士) — 运营 Neuroplatform：一个可远程访问的实验平台，研究者可通过互联网刺激并记录人类脑类器官。 策展人注: 读《Open and remotely accessible Neuroplatform for research in wetware computing》（Frontiers in AI 2024）。作为基础设施很有意思，计算方面的成果仍然有限。 https://finalspark.com/
- **Goodfire** (旧金山，美国) — 可解释性公司，开发理解和操控神经网络的工具，包括特征级交互界面，以及对科学模型（如 Arc Institute 的 Evo 2）的解释。 策展人注: 与 Amber 的 HCI 视角相关，因为它把特征做成产品界面；与科学相关，因为它把可解释性用到生物基础模型上。读《Interpreting Evo 2》。 https://www.goodfire.com/
- **Google Research Connectomics · Viren Jain** (山景城，美国) — Google 团队，为电镜连接组学开发机器学习分割方法（flood-filling networks），参与完成果蝇半脑、H01 人类皮层片段和 FlyWire。 策展人注: 连接组学中 AI 的一侧。从「Neural mapping」网站和 H01 论文（Science 2024）读起。 https://sites.research.google/gr/neural-mapping/
- **Kernel** (洛杉矶，美国) — 可穿戴脑测量：Kernel Flow 是一种头盔式时域 fNIRS 系统，通道数高，并可结合 EEG。 策展人注: 非侵入，是这里对 HCI 最友好的硬件，但 fNIRS 速度慢、只能测浅层。读 Kernel Flow 系统论文（J Biomedical Optics 2022）。 https://www.kernel.com/
- **Magenta (Google)** (山景城，美国) — Google 关于音乐与艺术机器学习的研究项目。做出了 NSynth、NSynth Super、MusicVAE、GANSynth，并与 Google DeepMind 的 Lyria 团队一起发布了开放权重的 Magenta RealTime。 策展人注: 潜空间音乐工具最集中的来源，从 2017 年的插值演示到 2025 年的现场音乐模型。先看 NSynth、MusicVAE 与 Magenta RealTime。 https://magenta.withgoogle.com/
- **Meta FAIR Brain & AI** (巴黎，法国) — Meta 基础研究团队中研究大脑与 AI 的小组：非侵入地解码语音、图像和打字内容，以及脑编码基础模型 TRIBE；TRIBE v2（2026）用 700 多名志愿者的 fMRI 训练。 策展人注: 以工业级的数据和算力做脑建模，成果大多以 arXiv 论文和非商业许可的开源代码发布。读 TRIBE（Algonauts 2025 冠军）和 TRIBE v2 的发布文章。 https://ai.meta.com/blog/tribe-v2-brain-predictive-foundation-model/
- **Neuralink** (弗里蒙特，美国) — 开发全植入式无线脑机接口（N1 植入体，由手术机器人植入），用于控制光标和设备；另有刺激视觉皮层的 Blindsight。 策展人注: 侵入式。大部分结果来自公司自述（博客、直播），而非同行评审论文；可对照 BrainGate 的文献来看其说法。 https://neuralink.com/
- **Paradromics** (奥斯汀，美国) — 开发 Connexus：高通道数的皮层内脑机接口，目标是恢复言语与交流。 策展人注: 侵入式。可作为 Neuralink 在高带宽方向上的主要竞争者来关注；目前公开结果多为公司自述。 https://www.paradromics.com/
- **Precision Neuroscience** (纽约，美国) — 薄膜皮层表面电极阵列（Layer 7，1024 个电极），经颅骨上的细缝滑入；该阵列于 2025 年获得 FDA 510(k) 许可，可植入最长 30 天。 策展人注: 微创的皮层表面记录。获批的是电极阵列本身（如术中脑功能定位），而非完整的无线脑机接口；公司表示后者仍在开发中。 https://precisionneuro.io/
- **Qosmo** (东京，日本) — 东京的“AI 创造力与音乐实验室”，由徳井直生（Nao Tokui）于 2009 年创立，制作 AI 音乐演出、工具与装置；Neutone AI 音频插件平台由它发起。 策展人注: 徳井直生的 AI DJ Project（以 Emergent Rhythm 为代表）是“在模型潜空间中移动来现场演出”最清晰的案例之一。 https://qosmo.jp/en
- **Sakana AI** (东京，日本) — 东京的 AI 公司，研究包括进化式模型合并，以及根据文字生成 LoRA 适配器的超网络。 策展人注: 读《Evolutionary Optimization of Model Merging Recipes》（Nature Machine Intelligence 2025）和 Text-to-LoRA（ICML 2025）。所列人员为这两篇论文的作者。 https://sakana.ai/
- **Synchron** (纽约，美国) — 血管内脑机接口：Stentrode 经血管送到运动皮层旁，无需开颅，让瘫痪者控制数字设备。 策展人注: 微创（无需开颅），但带宽低于皮层内电极阵列。读首例人体报告（Oxley 等，J NeuroInterventional Surgery 2021）。 https://synchron.com/

### 研究所与联盟

- **MICrONS Consortium (Allen Institute, Baylor/Stanford, Princeton)** (西雅图 / 休斯敦 / 普林斯顿，美国) — 由 IARPA 资助：先记录小鼠视觉皮层一立方毫米内数万个神经元的活动，再用电镜重建同一块组织，把功能和连接对应起来。 策展人注: Amber 的清单写的是「Michal Maimon、MICrONS 相关计算团队」；在 MICrONS 论文和其他来源中都找不到这个名字的研究者，所以这里以联盟本身作为条目。先读 2025 年 4 月 Nature 专辑中的《Functional connectomics spanning multiple areas of mouse visual cortex》，再到 MICrONS Explorer 里浏览数据。 https://www.microns-explorer.org/
- **Allen Institute (Allen Institute for Brain Science)** (西雅图，美国) — 非营利研究所，开放发布标准化的脑图谱、细胞类型普查、Allen Brain Observatory，并与合作方完成 MICrONS 功能连接组。 策展人注: 它更多是开放数据的来源，而不是单篇论文。可读全小鼠脑细胞类型图谱（Yao 等，Nature 2023），并使用 MICrONS 数据。 https://alleninstitute.org/
- **BrainGate consortium** (普罗维登斯 / 波士顿 / 斯坦福，美国) — 多中心临床试验（Brown、麻省总医院、斯坦福、UC Davis 等），自 2000 年代起在瘫痪者身上测试皮层内脑机接口。 策展人注: 侵入式。这个领域的学术骨干：Hochberg 等 2012 年 Nature（机械臂伸手抓握），以及后来斯坦福和 UC Davis 的语音成果，都来自 BrainGate 参与者。 https://www.braingate.org/
- **FlyWire Consortium (Princeton) · Mala Murthy & Sebastian Seung** (普林斯顿，美国) — 社区协作校对出第一张完整的成年果蝇全脑连接图（约 14 万个神经元），并提供开放的浏览工具；是果蝇全脑仿真的基础。 策展人注: 先读 Dorkenwald 等 2024 年 Nature，再读 Shiu 等 2024 年 Nature（把整个连接组当作漏积分放电网络来仿真）；Eon Systems 的果蝇仿真就建立在这个模型上。 https://flywire.ai/
- **HHMI Janelia Research Campus (FlyEM)** (阿什本，美国) — HHMI 研究园区，其 FlyEM 团队完成了果蝇半脑和雄性腹神经索连接组；这些连接组支撑了受连接组约束的果蝇视觉系统模型。 策展人注: 先读半脑连接组论文（eLife 2020），再读 Lappalainen 等 2024 年 Nature——仅凭连接组就能预测神经活动。 https://www.janelia.org/project-team/flyem
- **International Brain Laboratory (IBL)** (国际合作) — 多国神经科学实验室的合作：在小鼠上运行同一个决策任务，按统一标准用 Neuropixels 记录全脑活动。 策展人注: 读《A brain-wide map of neural activity during complex behaviour》（Nature 2025）。这批标准化数据是放电层面基础模型常用的训练集。 https://www.internationalbrainlab.com/
- **International Neuroethics Society** (国际) — 一个由对神经伦理感兴趣的学生、学者和从业者组成的学会，每年举办年会（Neuroethics 2027 将于 2027 年 4 月 7–9 日在马德里举行）。 策展人注: 这一领域的主要学会；Marcello Ienca 自 2026 年起任主席。 https://www.neuroethicssociety.org/
- **Kavli Institute for Systems Neuroscience (NTNU) · May-Britt & Edvard Moser** (特隆赫姆，挪威) — 在内嗅皮层发现了网格细胞，并用大规模记录研究大脑的空间与时间地图。 策展人注: 网格细胞是神经编码同样在训练网络中自发出现的教科书案例。读 Hafting 等 2005 年 Nature。 https://www.ntnu.edu/kavli
- **Neurorights Foundation** (纽约，美国) — 倡导组织，推动针对神经技术与神经数据滥用的人权保护，并审查消费级神经技术的隐私政策。 策展人注: 关注它可以了解政策层面：它参与了智利宪法中的神经权利修正，以及美国各州的神经数据立法。 https://neurorightsfoundation.org/
- **The Enigma Project (Stanford)** (斯坦福，美国) — 斯坦福的计划：以目前可行的最高覆盖与分辨率记录并解码大脑，构建脑基础模型；IMEC 在记录硬件上合作。 策展人注: 值得关注，因为它明确借用机制可解释性的工具去读脑基础模型。网站列出了《OmniMouse: Scaling properties of multi-modal brain models》（2026）和《Neurons to Tokens》（NeurIPS 2026 口头报告）。 https://enigmaproject.com/
- **UNESCO Ethics of Neurotechnology** (巴黎，法国) — UNESCO 的神经技术伦理项目；其成员国于 2025 年 11 月通过《神经技术伦理建议书》，这是该领域首个全球性规范文书。 策展人注: 不具法律约束力，但已成为各国神经数据立法的共同参照。读建议书原文。 https://www.unesco.org/en/ethics-neurotech

### 数据集与资源

- **Brain-Score** (剑桥（马萨诸塞），美国 / 洛桑，瑞士) — 开放基准平台，按 AI 模型预测视觉与语言实验中神经和行为数据的能力为其打分。 策展人注: 看排行榜是了解当前哪些模型最「像大脑」的最快方式；读 2018 年 bioRxiv 论文了解分数的含义及局限。 https://www.brain-score.org/
- **DANDI Archive** (美国) — BRAIN 计划的神经生理数据发布与共享平台（电生理、光学生理、行为），采用 Neurodata Without Borders 格式。 策展人注: 用来训练神经基础模型的开放放电和钙成像数据集，大多存放在这里。 https://dandiarchive.org/
- **Natural Scenes Dataset (NSD)** (明尼阿波利斯，美国) — 8 名被试在一年中各自观看数千张自然图像的 7T fMRI 数据，是近年大多数图像重建和脑–模型对齐论文所用的数据集。 策展人注: 读 Allen 等 2022 年 Nature Neuroscience。如果一篇解码论文报告「被试 1、2、5、7」的结果，用的就是 NSD。 https://naturalscenesdataset.org/
- **NDIF (National Deep Inference Fabric) and NNsight** (波士顿，美国) — 由 NSF 资助的基础设施，加上开源库 NNsight，可远程读取并干预大型开放权重模型的激活。 策展人注: 如果想在大模型上尝试激活层面的界面（像 Pat 组那样），这是现成的工具。读 NNsight 与 NDIF 论文（arXiv 2407.14561）。 https://ndif.us/
- **Neuronpedia** (线上) — 开放平台，用于探索开放权重模型中的特征与电路：浏览稀疏自编码器特征、操控模型、分享电路图。 策展人注: 对设计师来说最容易上手的机制可解释性入口：打开一个特征，看它最强的激活样本，再用它来操控模型。托管了 Gemma Scope。 https://www.neuronpedia.org/
- **Neuropixels** (国际合作) — 开放标准的硅探针，可同时记录跨脑区的数百到数千个神经元；IBL 全脑图谱和大多数大型放电数据集都依赖它。 策展人注: 读 Jun 等 2017 年 Nature 和 Steinmetz 等 2021 年 Science（Neuropixels 2.0）。放电层面的基础模型很大程度上因为这种探针才成为可能。 https://www.neuropixels.org/
- **OpenNeuro** (斯坦福，美国) — 免费开放的平台，共享 BIDS 格式的 MRI、MEG、EEG、iEEG 和 PET 数据集。 策展人注: EEG/fMRI 基础模型所用公开人类神经影像数据的主要来源。读 Markiewicz 等 2021 年 eLife。 https://openneuro.org/
- **The Algonauts Project** (国际合作) — 开放挑战赛：参赛队伍构建能预测大脑对图像、视频和电影反应的模型；近几届使用 NSD 和自然电影 fMRI。 策展人注: 读 2023 年挑战赛论文（arXiv 2301.03198）。Meta 的 TRIBE 赢得了 2025 届。 https://algonautsproject.com/
- **THINGS initiative** (国际合作) — 一套共享的 1854 个物体概念及其图像，并在同一批刺激上采集了 fMRI、MEG、EEG、猴子电生理和行为相似性判断。 策展人注: 想在不同物种、方法和模型之间使用同一套刺激时就用它。读 THINGS-data（eLife 2023）。 https://things-initiative.org/

### 艺术家与工作室

- **Adi Hösle** (德国) — 艺术家，曾为重症监护护士（1959 年生），从为闭锁患者开发的脑机接口软件出发共同发展出脑绘画，并于 2012 年在 Ars Electronica 展出。 https://ars.electronica.art/mediaservice/en/2012/04/03/exhibition-opening-pingo-ergo-sum/
- **Alexander Mordvintsev** — Google 研究者，2015 年 5 月创造了 DeepDream，并合著了 Distill 上关于特征可视化与可微图像参数化的文章；他的个人网站目前以人工生命研究为主。 https://znah.net/
- **Alvin Lucier** (美国) — 美国作曲家，1965 年的 Music for Solo Performer 是第一部用放大脑电波演奏的作品；他后来的许多作品探讨声音的物理行为。 策展人注: 先看 Music for Solo Performer，它是整条“脑波音乐”脉络的起点。 https://brahms.ircam.fr/en/composer/alvin-lucier
- **Ani Liu** (纽约，美国) — 以研究为基础的艺术家，游走于艺术、科学与性别议题之间；多件作品使用 EEG，包括《Mind in the Machine》（2017）。 https://ani-liu.com/
- **Anna Ridler** — 自建数据集并在其上训练 GAN 的艺术家；在《Mosaic Virus》（2018–2019）中，比特币价格操控着 GAN 生成的郁金香。 策展人注: 《Mosaic Virus》宜与其背后手工标注的数据集作品《Myriad (Tulips)》一起看。 https://annaridler.com/
- **Audrey Crews (NeuraArt Studio)** (美国) — Neuralink 试验参与者，用植入物控制光标创作抽象数字艺术，并通过自己的 NeuraArt Studio 出售版画。 https://neuraartstudio.com/
- **Collective Act (Dreamachine)** (伦敦，英国) — 由 Jennifer Crook 领导的制作机构，与 Assemble、Jon Hopkins 及萨塞克斯大学的意识科学家共同创作了 Dreamachine。 https://dreamachine.world/
- **Daito Manabe (Rhizomatiks / Studio Daito Manabe)** (东京，日本) — 1976 年生于东京的艺术家、程序员和 DJ，2006 年创立 Rhizomatiks；自 2014 年起与 Kamitani 合作研究脑解码，自 2022 年起与软银和东京大学合作研究大脑类器官。 策展人注: 同时跨越解码图像（dissonant imaginary）与活体组织（Brain Processing Unit）两条线。 https://www.daito.ws
- **David Rosenboom** (美国) — 作曲家、演奏家，自 1970 年代初起创作脑波音乐，从 Portable Gold and Philosophers' Stones、On Being Invisible 到 2014 年的四人超扫描作品 Ringing Minds；编有 Biofeedback and the Arts 一书。 策展人注: 持续时间最长、最成体系的 EEG 音乐创作；可以先听 2019 年 Black Truffle 再版的 Brainwave Music。 https://davidrosenboom.com
- **Dikker + Oostrik (Suzanne Dikker & Matthias Oostrik)** (纽约，美国 / 阿姆斯特丹，荷兰) — 认知神经科学家 Suzanne Dikker 与互动媒体艺术家 Matthias Oostrik 合作的装置与表演聚焦脑与脑之间的同步，同时也是众包式 EEG 实验。 策展人注: 先看与 Marina Abramović 合作的 Measuring the Magic of Mutual Gaze（2011），再看 Mutual Wave Machine；Dikker 的课堂超扫描论文收在解码领域。 https://www.suzannedikker.net/
- **Gene Kogan** — 艺术家兼工程师，通过 ml4a 让艺术家接触机器学习，并制作了早期的特征合成影片与逐层观察网络的应用。 https://genekogan.com/
- **Greg Dunn (Greg A. Dunn Design)** (费城，美国 / 索非亚，保加利亚) — 由神经科学家转为艺术家，其水墨画、金箔作品以及与物理学家 Brian Edwards 共同发明的反射微蚀刻，以科学上准确的方式描绘神经元与脑回路。 https://www.gregadunn.com
- **Guy Ben-Ary** (珀斯，澳大利亚) — 常驻珀斯的艺术家与研究者，任职于西澳大学 SymbioticA；二十多年来用培养神经元和类器官创作半活体艺术，从 MEART 到 Revivification。 策展人注: “作为艺术家的活体神经元”这条线的核心人物；他的网站为每个项目都提供了视频记录。 https://guybenary.com
- **Jake Elwes** — 早期作品对分类器做反向工程、在潜空间中穿行的艺术家；后来以 Zizi 项目闻名。 https://www.jakeelwes.com/
- **Joel Simon** — 使用进化算法与生成模型创作的艺术家与工具制作者：2018 年创建了 Ganbreeder（后来发展为 Artbreeder），也是 Lluminate 的作者——一个用语言模型做新颖性搜索的开源方案。 策展人注: 把 Picbreeder 式的交互演化与 GAN 潜空间连接起来；Latent Lineages（2025）可视化了 Artbreeder 人群的发现。 https://www.joelsimon.net/
- **Laura Jade** (悉尼，澳大利亚) — 澳大利亚灯光艺术家，其 Brainlight 系列雕塑把实时 EEG 转化为光。 https://laurajade.com.au/
- **Lia Chavez** (纽约，美国) — 以光、冥想与 EEG 创作的艺术家，作品有《The Octave of Visible Light: A Meditation Nightclub》（2015）。 https://www.liachavez.com/
- **Lisa Park** (美国) — 用生物反馈传感器（EEG、心率）把自己和参与者的内在状态转化为声音、水与光的艺术家。 https://www.thelisapark.com
- **Mario Klingemann (Quasimondo)** — 从 DeepDream 时代起就用神经网络创作的艺术家，以修改训练好网络的权重（Neural Glitch）和自主运行的 GAN 装置著称。 https://quasimondo.com/
- **Masaki Batoh** (日本) — 日本迷幻乐队 Ghost 的主创；自制 BPM（Brain Pulse Music）机器，并用于 2012 年专辑 Brain Pulse Music。 https://www.dragcity.com/artists/masaki-batoh
- **Maurice Benayoun** (巴黎，法国 / 香港) — 新媒体艺术家与理论家；其 Brain Factory 系列把观众的 EEG 变成 3D 打印的物件。 https://benayoun.com/
- **Memo Akten** — 以机器学习、感知与意义为主题的艺术家与研究者；作品从 2015 年 GCHQ 的 DeepDream 版画，到实时的《Learning to See》与潜空间影片。 https://memo.tv/
- **Nathan Copeland** (美国) — 匹兹堡大学皮层内脑机接口研究的长期参与者（2014 年植入），用植入物画画，出售过用脑机接口画的 NFT，并参加了 2023 年的 BCI 艺术展。 https://blackrockneurotech.com/insights/nathan-copeland-bci-pioneer/
- **Nina Sobell** (纽约，美国) — 录像与网络艺术家，1973 年开始创作基于 EEG 的《BrainWave Drawings》，是最早的双人互动脑波艺术之一。 http://www.ninasobell.com/
- **Obvious** (巴黎，法国) — 使用 AI 创作的法国艺术团体，因 2018 年在佳士得拍出 AI 生成作品而知名；其《IMAGINE》系列（2024）用 Mind-to-Image 模型从 fMRI 重建成员想象中的画作。 https://www.obvious-art.com
- **Pierre Huyghe** (巴黎 / 纽约) — 艺术家，营造由生命与非生命主体共同演化的、开放而不确定的环境；自《UUmwelt》（2018）起，与 Kamitani Lab 合作，使用基于 fMRI 的心像深度图像重建。 策展人注: 先看《UUmwelt》（Serpentine 2018），再看《Of Ideal》以及《Liminal》（2024）中的《Annlee – UUmwelt》。 https://www.estherschipper.com/artists/41-pierre-huyghe/
- **Refik Anadol Studio** — 把大型数据集与生成模型潜空间转化为沉浸式装置的媒体艺术工作室。 https://refikanadol.com/
- **Richard Teitelbaum** (美国) — 作曲家、合成器演奏家（1939–2020），罗马 Musica Elettronica Viva 的创始成员之一，自 1960 年代末起把表演者的脑电波、心跳和呼吸接入 Moog 合成器。 策展人注: 代表性的脑波作品是 In Tune（1968），电路图收在 Rosenboom 编的 Biofeedback and the Arts 中。 https://brahms.ircam.fr/en/composer/richard-teitelbaum
- **socius labs (Nick Oh, Alex Park)** — 一个“实验智能”实验室，其 artefact(s) 系列把历史上的神经网络重建为实体物件。 https://socius.org/
- **Sofia Crespo** (里斯本，葡萄牙) — 阿根廷艺术家，用神经网络想象推测性的生命形态；也以二人组合 Entangled Others 的身份创作。 https://sofiacrespo.com/
- **Thomas Deuel (DXARTS Art + Brain Lab)** (美国西雅图) — 华盛顿大学 DXARTS 与 Swedish Neuroscience Institute 的神经科医生、神经科学家兼声音艺术家，开发了为运动障碍者设计的 EEG 乐器 Encephalophone。 https://dxarts.washington.edu/people/thomas-deuel
- **Tom White (dribnet)** — 让图像分类器自己“画”抽象版画的艺术家，这些画会被机器认成特定物体。 https://drib.net/
- **Trevor Paglen** — 研究监控与机器视觉的艺术家，关注训练集如何塑造网络“看见”的东西。 https://paglen.studio/
- **Varvara & Mar (Varvara Guljajeva & Mar Canet)** (塔林，爱沙尼亚 / 巴塞罗那，西班牙) — 艺术家二人组，用机器、数据与纺织品创作，代表作有开源编织机 Knitic 与 EEG 驱动的 NeuroKnitting。 https://var-mar.info/

### 发表在哪里

- **arXiv (cs.LG, q-bio.NC)** (预印本服务器) — AI 方向的工作首先出现的预印本服务器；q-bio.NC（神经元与认知）和 cs.LG 承载了大部分 NeuroAI、脑解码和表征论文。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。未经同行评审。许多 arXiv 论文采用 CC BY 许可，本站因此可以展示其图片。 https://arxiv.org/
- **BCI Society and the International BCI Meeting** (国际) — 脑机接口研究的专业学会；举办 International BCI Meeting，学术和产业界的 BCI 团队在此交流。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。脑机接口研究者、临床医生和企业共同参加的社区会议。 https://bcisociety.org/
- **bioRxiv** (预印本服务器) — 由冷泉港实验室运营的生物学预印本服务器；大多数神经科学成果（包括 BrainLM 和 Takagi & Nishimoto）都首先发在这里。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。未经同行评审；请查看之后是否有期刊版本。 https://www.biorxiv.org/
- **CCN (Cognitive Computational Neuroscience)** (每年) — 专为大脑、AI 与认知交叉而设的会议，有经同行评审的短论文、教程以及「生成式对抗合作」（GAC）形式。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。对 NeuroAI 研究者来说最合适的单一会议；论文篇幅短，完整版通常之后发在期刊或 NeurIPS。 https://www.ccneuro.org/
- **Cosyne (Computational and Systems Neuroscience)** (每年 3 月) — 计算与系统神经科学的主要会议，以摘要形式投稿做海报和报告；神经群体模型和放电基础模型常在这里首次亮相。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。这里是摘要而不是全文：可以借此提前一年看到即将发表的工作。 https://www.cosyne.org/
- **eLife** (持续出版) — 开放获取、公开评审的生命科学期刊；发表 THINGS-data、OpenNeuro 和果蝇半脑等数据集与方法论文。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。图片采用 CC BY 许可，注明出处即可复用。 https://elifesciences.org/
- **Gray Area Foundation for the Arts** (旧金山，美国) — 旧金山的艺术与科技非营利机构，2016 年与 Research at Google 合作举办了第一场 DeepDream 展览与拍卖。 https://grayarea.org/
- **ICLR (International Conference on Learning Representations)** (每年春季) — 以表征学习为核心、评审公开的机器学习会议；表征相似性、潜空间迁移和可解释性论文常发在这里，Re-Align 研讨会也在此举办。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。评审意见在 OpenReview 上公开，便于判断一篇论文的反响。 https://iclr.cc/
- **ICLR 2025 Workshop on Weight Space Learning** (新加坡，2025 年 4 月 27 日) — 第一个把神经网络权重当作一种新数据模态的研讨会：权重空间对称性、模型动物园、从权重推断模型属性、生成权重、合并与剪枝。 策展人注: Weight Space Labs 的创始人参与组织。第二届即 NeurIPS 2026 的 Neural Artifacts 研讨会。 https://weight-space-learning.github.io/
- **ICML (International Conference on Machine Learning)** (每年夏季) — 三大机器学习会议之一；发表过《柏拉图表征假说》这类立场论文，以及 MindEye2 等 fMRI 到图像的工作。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。同行评审；对 AI 方向的贡献而言与 NeurIPS 同级。 https://icml.cc/
- **ICML 2026 Workshop on Weight-Space Symmetries: from Foundations to Practical Applications** (首尔，2026 年 7 月 10 日) — 关于权重空间几何的研讨会：由架构对称性（神经元置换、注意力中的旋转、缩放、多头与专家）塑造的结构，及其在损失地形、模型分析、模型合并和从权重学习中的作用。 策展人注: Weight Space Labs 将其列为自己组织或指导的研讨会之一。 https://weightsymmetry.com/
- **Journal of Neural Engineering** (双月刊) — IOP 出版的神经工程期刊：脑机接口方法、电极、刺激与解码算法。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。脑机接口的工程细节（而非头条成果）多发在这里。 https://iopscience.iop.org/journal/1741-2552
- **Nature** (伦敦，英国（周刊）) — 综合性周刊，本领域最受关注的成果常发在这里：语音神经假体、FlyWire 与 MICrONS 连接组、脑–脊接口。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。大部分论文不是开放获取，本站无法复用其图片；请找 arXiv/bioRxiv 版本或实验室自己的页面。 https://www.nature.com/nature/
- **Nature Human Behaviour** (月刊) — 跨学科的人类认知与行为期刊；刊发大脑与语言模型的比较，以及人与机器表征的对照研究。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。关注在行为层面比较人与模型表征的工作时，来这里找。 https://www.nature.com/nathumbehav/
- **Nature Machine Intelligence** (月刊) — Nature 旗下的 AI 期刊；刊发基于深度学习的脑解码和 NeuroAI 观点文章。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。Défossez 等 2023（非侵入语音解码）是典型例子。 https://www.nature.com/natmachintell/
- **Nature Neuroscience** (月刊) — 神经科学领域的顶级期刊；发表重要的非侵入解码和脑–模型研究。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。Tang 等 2023（语义解码器）、Goldstein 等 2022（LLM 与大脑）以及 NSD 论文都发在这里。 https://www.nature.com/neuro/
- **NeurIPS (Conference on Neural Information Processing Systems)** (每年 12 月) — 规模最大的机器学习会议，最初就诞生于神经科学与 AI 的交汇处；脑编码、神经数据基础模型和可解释性论文会出现在主会和数据集赛道。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。通过 OpenReview 同行评审；对 AI 方向的工作而言属于顶级发表。许多脑–AI 研讨会（如 UniReps）与它同期举办。 https://neurips.cc/
- **NeurIPS 2026 Workshop on Neural Network Artifacts as a New Data Modality** (巴黎，2026 年 12 月 13 日) — 权重空间研讨会的第二届，范围从权重扩大到所有“神经制品”（梯度、中间表征、优化轨迹），以及数据集、基准、模型谱系与 AI 供应链。 策展人注: 在本次更新前四天举行。Weight Oracles 是本届的焦点报告之一。 https://artifactsasdata.org/
- **Neuron (Cell Press)** (半月刊) — Cell Press 的神经科学期刊；刊发 NeuroAI 观点文章、回路研究以及 DishBrain 这类工作。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。默认非开放获取，网站屏蔽脚本访问，因此本条目没有配图。 https://www.cell.com/neuron/home
- **PLOS Computational Biology** (月刊（在线）) — 开放获取的计算生物学与神经科学期刊；Deep image reconstruction 和早期深度网络与 IT 皮层的比较都发在这里。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。CC BY 许可，图片可复用。 https://journals.plos.org/ploscompbiol/
- **Re-Align workshop (Representational Alignment)** (ICLR 年度研讨会) — 关于大脑、模型与行为之间表征对齐的研讨会，设有共同挑战赛道；源自立场论文《Getting aligned on representational alignment》。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。读立场论文（Sucholutsky 等，arXiv 2310.13018）以统一术语。 https://representational-alignment.github.io/
- **Science Advances** (周刊（在线）) — AAAS（Science 系列）旗下的开放获取期刊；刊发 Horikawa 的 Mind captioning 等解码工作。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。开放获取，读者可直接阅读全文；网站屏蔽脚本访问，因此本条目没有配图。 https://www.science.org/journal/sciadv
- **SfN Annual Meeting (Society for Neuroscience)** (每年秋季) — 规模最大的神经科学会议，涵盖神经科学全领域的海量海报，包括脑机接口、连接组学和类器官研究。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。只有摘要；适合发现团队，不适合引用结果。 https://www.sfn.org/meetings
- **Transformer Circuits Thread · Chris Olah** (线上) — Anthropic 的长篇在线可解释性出版物，延续 Chris Olah 在 Distill 上开创的 Circuits 系列；许多关键的机制可解释性成果首先发在这里，而不是期刊。 策展人注: 回答了 Amber「一般发在哪里」的一部分：在可解释性领域，主阵地不是期刊。从《Zoom In: An Introduction to Circuits》（Distill 2020）读起，它主张像解剖大脑一样研究网络。 https://transformer-circuits.pub/
- **UniReps workshop (Unifying Representations in Neural Models)** (年度研讨会) — 研讨会与社区，关注不同神经模型（人工与生物）何时、为何学到相似表征，以及如何复用（拼接、合并、对齐）。 策展人注: 回应 Amber 的问题「这个领域一般发在哪里」。本站「趋同」与「迁移」领域最对口的发表场合。 https://unireps.org/
