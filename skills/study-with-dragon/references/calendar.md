# 四年自学路线 · 从编程基础到独立研究

按每周可用于自学的实际时间，最多并行两条技术线。大一至大四是建议阶段，可以按起点和作品进度平移。主线内部按先修排队，基础内容在项目需要时补齐，按需单元只在项目卡住时选用，贯穿任务附在现有作品上。阶段栏列的是候选单元，过了建议窗口也可回用方法。每个阶段按起步、验证、交付推进，进度不足就用缩减方案。大二、大三寒假只作缓冲与复核，不额外加线。

普通周示例，每周有 5 小时自主学习时，两次 60 分钟给第一线，两次 45 分钟给第二线，三次 15 分钟练英语，余下 45 分钟复盘、记录和机动。只有 2 小时时，保留一线 60 分钟、复核 30 分钟、两次 15 分钟英语或复盘。忙碌周暂停新项目。按可用时间重算，欠项不自动翻倍补。

先确认本人最近记录。只有“继续”且已有证据时从那个未决动作往前走。某一单元未达标时定位一个缺口，用最小练习补足，再回到作品。无明确依赖的其他任务可继续。

## 大一上

C++ 日志与测试　[U14 C++ 与现代程序设计](../../dragon-cpp/references/units/U14.md)、[U18 工程测试、版本管理与复现](../../dragon-systems/references/units/U18.md)

PyTorch 回归、分类和 MNIST　[U36 回归与监督学习](../../dragon-ml/references/units/U36.md)、[U37 分类评估与分布变化](../../dragon-ml/references/units/U37.md)、[U39 神经网络与手写反传](../../dragon-ml/references/units/U39.md)、[U40 PyTorch 训练与模型恢复](../../dragon-ml/references/units/U40.md)

1. 把日志的格式约定写成一行，找一个有效样本和一个缺字段样本。
2. 用小批量跟踪一次前向和评估。验证集上解释 F1 与代价选择，测试集继续封存。
3. 由一份新日志和一个固定模型独立说明失败原因。

- 交付　用陌生 CSV 演示三类异常。模型能保存重载、画曲线、解释一次失败。
- 配合　先把一个可运行的版本保存下来。英语按进度复述，争取向团队确认实际分工。
- 减量　压缩到一项能独立复跑的小程序和一次基线对照。

本期可开始的其他单元，仅按自学目标和项目需要选取。[U01 一元微积分](../../dragon-math/references/units/U01.md)、[U02 多元微积分与矩阵求导](../../dragon-math/references/units/U02.md)、[U03 线性代数](../../dragon-math/references/units/U03.md)、[U04 概率论](../../dragon-math/references/units/U04.md)、[U10 最优化方法](../../dragon-numerics/references/units/U10.md)、[U11 Python 程序设计](../../dragon-python/references/units/U11.md)、[U12 NumPy 与科学绘图](../../dragon-python/references/units/U12.md)、[U23 大学物理·力学与振动](../../dragon-physics/references/units/U23.md)、[U24 大学物理实验与测量](../../dragon-physics/references/units/U24.md)、[U60 工程测试、风险与科研伦理](../../dragon-paper/references/units/U60.md)、[U61 文献检索与批判阅读](../../dragon-paper/references/units/U61.md)、[U65 英语基础与口头复述](../../dragon-english/references/units/U65.md)、[U68 自学规划与科研机会](../../dragon-academic/references/units/U68.md)

## 大一寒假

MLP 与 CNN，图像基础　[U39 神经网络与手写反传](../../dragon-ml/references/units/U39.md)、[U41 CNN 与训练稳定性](../../dragon-ml/references/units/U41.md)、[U43 计算机视觉基础](../../dragon-vision/references/units/U43.md)

力学、单摆与误差　[U23 大学物理·力学与振动](../../dragon-physics/references/units/U23.md)、[U52 单摆数值仿真与误差分析](../../dragon-numerics/references/units/U52.md)、[U09 数值分析与科学计算](../../dragon-numerics/references/units/U09.md)

1. 固定一份小图像划分和一个线性基线。
2. 同划分训练小型 MLP 和 CNN。仿真线轮换到单摆，先做线性解析对照。
3. 交两条模型曲线和一张步长误差图，注明硬件与实际训练预算。

- 交付　同一数据切分比较两类模型。固定物理参数画步长与误差图。
- 配合　核对上阶段未完成的项目，复测手写梯度，技术资料只选一段。
- 减量　先验证已有项目。视觉与仿真先后轮换。

本期可开始的其他单元，仅按自学目标和项目需要选取。[U06 常微分方程](../../dragon-math/references/units/U06.md)、[U26 波动与几何光学](../../dragon-physics/references/units/U26.md)

## 大一下

论文图表小复现　[U61 文献检索与批判阅读](../../dragon-paper/references/units/U61.md)、[U62 小型复现与完整复现](../../dragon-paper/references/units/U62.md)

科学计算与工程基础　[U11 Python 程序设计](../../dragon-python/references/units/U11.md)、[U12 NumPy 与科学绘图](../../dragon-python/references/units/U12.md)、[U18 工程测试、版本管理与复现](../../dragon-systems/references/units/U18.md)

1. 用公开论文选一张图或表，先写明统计单位。
2. 核对数据版本和缺失处理，保存一次清洗前后数量对照。
3. 仅凭说明重算一行，分开写原值、复算值和差异解释。

- 交付　重现一图或一表，把版本、数据、偏差和不一致写清楚。
- 配合　每周精读一段技术文档和一个论文重点章节，争取团队小任务。
- 减量　算力或权限不足时选择数据开放的小任务，记录缩小的范围。

本期可开始的其他单元，仅按自学目标和项目需要选取。[U07 离散数学与组合计数](../../dragon-math/references/units/U07.md)、[U13 C 语言与内存基础](../../dragon-cpp/references/units/U13.md)、[U15 数据结构](../../dragon-cpp/references/units/U15.md)、[U25 大学物理·电磁学](../../dragon-physics/references/units/U25.md)、[U27 理论力学与动力学建模](../../dragon-physics/references/units/U27.md)、[U29 电路分析基础](../../dragon-electronics/references/units/U29.md)、[U38 传统模型、无监督与降维](../../dragon-ml/references/units/U38.md)、[U66 技术英语、摘要与沟通](../../dragon-english/references/units/U66.md)

## 大一暑假

基础论文复现　[U62 小型复现与完整复现](../../dragon-paper/references/units/U62.md)

按复现暴露的缺口补工具　[U19 Linux 与命令行工具](../../dragon-systems/references/units/U19.md)、[U18 工程测试、版本管理与复现](../../dragon-systems/references/units/U18.md)

1. 在空工作目录列最少依赖和输入。
2. 用原始数据从头复跑一个核心结果，未能复跑也保留错误。
3. 找同伴按文档复核，若未获得反馈就记为本人自查。

- 交付　从干净环境重跑核心结果，给他人一份可操作说明和贡献记录。
- 配合　请老师或同学核对一次。能手验梯度、解释物理模拟误差。
- 减量　缩成单图复现，明确未复现部分。进入下阶段仍保留待补项。

## 大二上

二连杆建模与仿真　[U45 平面机械臂与正逆运动学](../../dragon-robotics/references/units/U45.md)、[U46 空间变换、雅可比与数值逆解](../../dragon-robotics/references/units/U46.md)、[U47 机器人动力学与关节力矩](../../dragon-robotics/references/units/U47.md)

控制入门，穿插小型强化学习　[U31 信号与系统](../../dragon-control/references/units/U31.md)、[U33 反馈控制与数字 PID](../../dragon-control/references/units/U33.md)

1. 用两条等长杆先做一组已知正解，确认相对角。
2. 拿边界、不可达点和两种初值验逆解。用数值差分逐列检验雅可比。
3. 将重力补偿和反馈分开讲，先做平面仿真。U54 只能替换一条副线。

- 交付　用正解回代检验逆解，用差分验证雅可比，解释不可达点和奇异位形。
- 配合　开始英文摘要，争取稳定科研指导。
- 减量　先做二维模型，推迟三维和硬件，强化学习先用小网格。

本期可开始的其他单元，仅按自学目标和项目需要选取。[U05 数理统计与实验推断](../../dragon-math/references/units/U05.md)、[U08 信息论基础](../../dragon-math/references/units/U08.md)、[U16 算法设计与分析](../../dragon-cpp/references/units/U16.md)、[U17 图算法与路径搜索](../../dragon-cpp/references/units/U17.md)、[U20 计算机组成原理](../../dragon-systems/references/units/U20.md)、[U28 机械结构、传动与材料力学](../../dragon-physics/references/units/U28.md)、[U30 电子技术、传感器与机电接口](../../dragon-electronics/references/units/U30.md)、[U32 数字信号处理与传感器滤波](../../dragon-control/references/units/U32.md)、[U35 嵌入式与实时通信](../../dragon-electronics/references/units/U35.md)、[U42 注意力与 Transformer](../../dragon-ml/references/units/U42.md)、[U44 相机几何与三维感知](../../dragon-vision/references/units/U44.md)、[U48 移动机器人运动与定位](../../dragon-robotics/references/units/U48.md)、[U54 强化学习基础](../../dragon-embodied/references/units/U54.md)、[U63 对照实验与研究提案](../../dragon-paper/references/units/U63.md)

## 大二下

单关节采样与反馈　[U33 反馈控制与数字 PID](../../dragon-control/references/units/U33.md)、[U53 刚体仿真与系统辨识](../../dragon-control/references/units/U53.md)

复现项目单变量改进　[U63 对照实验与研究提案](../../dragon-paper/references/units/U63.md)、[U34 状态空间与状态估计](../../dragon-control/references/units/U34.md)

1. 冻结模型、基线和评价脚本。辨识前划定估计段和独立轨迹。
2. 固定积分步长，只改变控制周期。估计器作为另一次独立对照。
3. 按同一口径报误差、超调和一次失败。以结果缩小后续研究问题。

- 交付　固定模型、初态和控制参数，只改采样周期，对照误差、超调和失败条件。
- 配合　保存导师反馈和修改记录。机器人系统确实需要时再加 ROS 2。
- 减量　先还原一条基线，无法还原就不声称改进。

本期可开始的其他单元，仅按自学目标和项目需要选取。[U21 操作系统](../../dragon-systems/references/units/U21.md)、[U22 计算机网络与通信](../../dragon-systems/references/units/U22.md)、[U49 路径规划、轨迹与导航](../../dragon-robotics/references/units/U49.md)、[U50 ROS 2 通信与数据回放](../../dragon-robotics/references/units/U50.md)、[U56 语言模型与多模态系统](../../dragon-embodied/references/units/U56.md)、[U67 学术英语考试与研究面试](../../dragon-english/references/units/U67.md)

## 大二暑假

研究提案和预实验　[U63 对照实验与研究提案](../../dragon-paper/references/units/U63.md)

补一个必要先修　[U57 机器人模仿学习与闭环评价](../../dragon-embodied/references/units/U57.md)

1. 写出会推翻假设的一种结果，先查数据权利和计算成本。
2. 选最简单的轨迹或可重置仿真，跑一次能暴露问题的小实验。
3. 给出继续、缩小或停止的依据，未通过时保留基线和负结果。

- 交付　提交一页假设、数据权限、基线、指标、可推翻条件和可行性验证。
- 配合　争取暑研，整理研究摘要和一次反馈。
- 减量　数据不可得则切换公开数据或仿真，先完成问题定义。

本期可开始的其他单元，仅按自学目标和项目需要选取。[U51 机器人系统集成与调试](../../dragon-robotics/references/units/U51.md)、[U55 深度强化学习与连续控制](../../dragon-embodied/references/units/U55.md)

## 大三上

模仿学习与策略评估　[U57 机器人模仿学习与闭环评价](../../dragon-embodied/references/units/U57.md)、[U64 独立研究与论文写作](../../dragon-paper/references/units/U64.md)

视觉、控制或多模态择一　[U44 相机几何与三维感知](../../dragon-vision/references/units/U44.md)、[U53 刚体仿真与系统辨识](../../dragon-control/references/units/U53.md)、[U56 语言模型与多模态系统](../../dragon-embodied/references/units/U56.md)、[U58 视觉语言动作与操作策略](../../dragon-embodied/references/units/U58.md)

1. 按未见轨迹和初态设计评价。第二线只从列出的方向中选一个，必要时回补早期单元。
2. 同预算比较简单策略和学习策略。可选视觉、辨识、多模态或 VLA 的一个改动。
3. 分开汇报离线误差、闭环成功和首次失败原因，不把演示成功当泛化。

- 交付　按轨迹划分，比较简单基线和策略，报告未见初态的多次试验和失败类型。
- 配合　用英文解释任务与结果。记录是谁决定了什么。
- 减量　没有示教数据则先做可重置仿真的传统基线，保留未测项。

本期可开始的其他单元，仅按自学目标和项目需要选取。[U59 人机交互与可控记忆](../../dragon-embodied/references/units/U59.md)、[U69 科研申请、资助与备选路径](../../dragon-academic/references/units/U69.md)

## 大三下

个人贡献与消融　[U64 独立研究与论文写作](../../dragon-paper/references/units/U64.md)

误差分析与研究报告　[U63 对照实验与研究提案](../../dragon-paper/references/units/U63.md)、[U66 技术英语、摘要与沟通](../../dragon-english/references/units/U66.md)、[U67 学术英语考试与研究面试](../../dragon-english/references/units/U67.md)

1. 围绕一项本人改动写预测、反证和对照。
2. 固定划分和主指标，补跨种子或跨场景的不确定性与失败案例。
3. 用一页图表和五分钟讲述接受追问。U63 仅回用方法。

- 交付　围绕一项改动写清假设、对照、结果、不确定性和个人贡献。
- 配合　一页报告、五分钟英文讲解与追问。是否投稿与导师据实讨论。
- 减量　效应不稳定就保留负结果，缩小主张，补最关键的对照。

## 大三暑假

冻结可复核研究版本　[U64 独立研究与论文写作](../../dragon-paper/references/units/U64.md)

准备课题组匹配材料　[U68 自学规划与科研机会](../../dragon-academic/references/units/U68.md)、[U69 科研申请、资助与备选路径](../../dragon-academic/references/units/U69.md)

1. 冻结一个有版本的研究包，逐条核实贡献归属与可公开范围。
2. 请他人复核一项结果。逐组读近期工作，标一处真实契合和证据缺口。
3. 输出可复跑说明、个人贡献表及项目来源清单，未知标待核。

- 交付　归档代码、实验记录与个人决策，列出证据缺口。
- 配合　确认推荐意愿，核对语言、预算与各项目要求。
- 减量　优先补时限最紧的材料，保留有资助硕士和国内路径。

## 大四上

整理研究证据和方法　[U64 独立研究与论文写作](../../dragon-paper/references/units/U64.md)

申请与面试演练　[U69 科研申请、资助与备选路径](../../dragon-academic/references/units/U69.md)、[U67 学术英语考试与研究面试](../../dragon-english/references/units/U67.md)

1. 按研究里程碑排试验，按项目当年官网倒排申请时间，两项分别跟踪。
2. 按项目核对学位、语言有效期、推荐状态与时区。用原始图表做追问练习。
3. 研究计划需明确问题、方法和验证条件，提交状态只认回执，资助条件只认书面说明。

- 交付　维护逐项目要求表、日期和时区，保存提交回执与研究计划版本。
- 配合　按当年官方要求核材料，练习陈述个人贡献和限制。
- 减量　压缩学校清单，优先匹配度和材料完整性，避免新开无关项目。

## 大四下

研究论文与答辩　[U64 独立研究与论文写作](../../dragon-paper/references/units/U64.md)

复现归档与去向比较　[U69 科研申请、资助与备选路径](../../dragon-academic/references/units/U69.md)、[U68 自学规划与科研机会](../../dragon-academic/references/units/U68.md)

1. 冻结论文主张与可公开范围，列出答辩最难核对的三项。
2. 从干净环境复跑主要结论，演练一次答辩并处理质疑。
3. 核对归档与交接，逐条比较书面录取或备选方案，无通知仍保留待确认。

- 交付　完成论文、答辩、可复跑材料及交接。用书面条款比较各路径。
- 配合　核对作品可复现性和书面资助条件，准备入学或备选衔接。
- 减量　先归档能独立复核的研究结果，未确认的机会和资助保持待核实。
