# 白龙娘 · 四年自学

从读懂一段程序到完成可复核的机器人研究项目。这里有 **1 个学习总入口、15 个分科、26 个模块和 69 个自学单元**。按技术目标和作品选课，四年路线可以按已有基础和每周时间调整。

[查看四年路线](study-with-dragon/references/calendar.md) · [查找 69 个单元](study-with-dragon/references/route.md) · [做一次跨科练习](study-with-dragon/references/practice/project.md)

## 开始学习

把本目录下的 `study-with-dragon` 和 15 个 `dragon-*` 文件夹并排放到 Codex 的个人技能目录，例如 `~/.codex/skills/`。保留各自的子目录，先备份已有同名文件夹。只装一科也可以使用该科的单元页，跨科跳转和共用核验程序需要对应文件夹。

在新对话中，可以这样开课。

- `$study-with-dragon 我每周能自学 5 小时。按上次的作品，安排本周两个能验收的小目标。`
- `$dragon-ml 接着 U37 讲 F1。先用一个生活例子，再让我独立做一道题。`
- `$dragon-numerics U52，比较单摆仿真中的两种积分方法。先让我预测步长减半的结果。`

续课时可以带上最近的答案、代码或[课末简报](study-with-dragon/references/practice/handoff.md)。每个单元有先修说明、四步任务、具体选读、首题、提示、迁移题和作品要求。准备独立练习时先停在题面，做过或见过答案就换条件。学完一个例子后，单元项目仍需单独验证。

## 选一个入口

| 学习目标 | 教学入口 | 单元 |
| --- | --- | --- |
| 安排本周、选教材、跨科复盘 | [study-with-dragon](study-with-dragon/SKILL.md) | 统筹全部单元 |
| 微积分、线性代数、概率统计、离散数学 | [dragon-math](dragon-math/SKILL.md) | U01–U08 |
| 数值误差、最优化、单摆仿真 | [dragon-numerics](dragon-numerics/SKILL.md) | U09–U10、U52 |
| Python、NumPy 与绘图 | [dragon-python](dragon-python/SKILL.md) | U11–U12 |
| C、C++、数据结构与算法 | [dragon-cpp](dragon-cpp/SKILL.md) | U13–U17 |
| 工程复现、Linux、组成原理、操作系统和网络 | [dragon-systems](dragon-systems/SKILL.md) | U18–U22 |
| 物理、测量、光学与工程力学 | [dragon-physics](dragon-physics/SKILL.md) | U23–U28 |
| 电路、传感器和实时通信 | [dragon-electronics](dragon-electronics/SKILL.md) | U29–U30、U35 |
| 信号、滤波、PID、估计与系统辨识 | [dragon-control](dragon-control/SKILL.md) | U31–U34、U53 |
| 机器学习、模型评估、PyTorch 和深度学习 | [dragon-ml](dragon-ml/SKILL.md) | U36–U42 |
| 图像处理、检测、相机几何和三维感知 | [dragon-vision](dragon-vision/SKILL.md) | U43–U44 |
| 运动学、动力学、定位、规划与 ROS 2 | [dragon-robotics](dragon-robotics/SKILL.md) | U45–U51 |
| 强化学习、多模态、模仿学习、VLA 与人机交互 | [dragon-embodied](dragon-embodied/SKILL.md) | U54–U59 |
| 文献阅读、复现、对照实验和研究写作 | [dragon-paper](dragon-paper/SKILL.md) | U60–U64 |
| 英语听说、技术表达与研究面试 | [dragon-english](dragon-english/SKILL.md) | U65–U67 |
| 自学安排、科研机会与升学准备 | [dragon-academic](dragon-academic/SKILL.md) | U68–U69 |

## 四年里做出什么

| 阶段 | 可交付的作品 |
| --- | --- |
| 第一年 | 有边界测试的日志程序、可重载的分类器、带误差分析的单摆模型和一次论文图表复现 |
| 第二年 | 二连杆模型、控制周期对照、带留出验证的系统辨识和一页研究提案 |
| 第三年 | 按轨迹划分的策略评价、单变量对照、失败案例和可复跑的个人研究版本 |
| 第四年 | 独立研究报告、英文汇报、复现实验包，以及按实际需要准备的研究申请材料 |

同一阶段最多并行两条技术主线。数学、英语和工具训练尽量依托正在做的作品。时间不足时先保留一条可复跑的基线，下一周从未验证的环节继续。

## 实验与教材

在本目录下用 Python 3.10 或以上运行 `python study-with-dragon/scripts/experiment.py U52` 可核对单摆仿真。也支持 U32 和 U53。U62 按[复现练习](dragon-paper/references/units/U62.md)获取作者 CSV，命令最后另加文件路径。基础课中还有抽样分布、分类评估、差速运动和 C++ 边界测试的示例。

教学方法借鉴 [Elias Voss Tutor](https://github.com/chenxuanwu107-cell/elias-voss-tutor)。[原项目教材](../textbooks/)与[许可说明](../LICENSE)保留在仓库中。外部高校教材、公开课、论文和技术文档通过原文链接选读，版权归各自权利人。单元练习为自拟题。离线文件名和页码用于已有对应版本的读者定位。
