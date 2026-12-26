# 信号、控制与机器人

按问题选择入口。读传感器时间序列时看采样和反馈，处理机械臂先约定单位、坐标系和关节定义。MIT 6.003 离线版为 Mahajan 与 Freeman 的补充讲义，指定教材另见官网。接触策略学习前先分清监督学习与闭环评估。用纸面推演、简单仿真或用户实际提供的数据检查，不能把它们写成真机验证。旧课作业用作实验思路，先核对环境再运行。

如有离线副本，可按文件名查找。下文页码从 PDF 第一页起算，网页与文件于 2026-12-24 核对。练习均为自拟。

## 离散时间信号与反馈控制 · MIT 6.003

《Discrete-time Signals and Systems》补充讲义。第 1 章讲差分方程，第 7、8 章讲控制与比例微分控制（PDF 第 93、105 页）。

[控制讲义](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/7b3f66736bb503468103ce8a55fe16e0_MIT6_003F11_notes.pdf) · 本地 `MIT_6.003_Discrete-Time_Notes.pdf` 第 93 页起 / [课程书目](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/readings/)

练习示例　在仿真里固定目标值和位置，只改变运动速度，比例项和微分项会怎样变化？

## 平面机械臂与可达范围 · CMU 16-311

Arm Lab 2020 第 1 部分，PDF 第 5–7 页。先画连杆和坐标系，再用仿真核对。

[仿真实验](https://www.cs.cmu.edu/~16311/current/labs/armLabSimulation/armLabSimulation.pdf) · 本地 `CMU_16-311_Arm_Lab.pdf` 第 5 页起

练习示例　两根连杆分别长 3 和 2，两个关节均可自由转动且无障碍。末端能到达距基座 0.5 的点吗？

## 坐标系与抓取 · MIT Robotic Manipulation

在线教材第 3 章 Basic Pick and Place，先读空间变换及抓取位姿，区分点、向量与刚体位姿。

[教材第 3 章](https://manipulation.mit.edu/pick.html)

练习示例　仅知道物体在相机坐标系中的位置，怎样描述还缺少的变换，才能得到它在机器人基座系的位置？

## 深度观测与位姿估计 · MIT Robotic Manipulation

在线教材第 4 章 Geometric Pose Estimation，先看相机、深度传感器及仿真。

[教材第 4 章](https://manipulation.mit.edu/pose.html)

练习示例　一个完全对称且无纹理的球体，仅凭深度点云能否唯一确定它的旋转？

## 从监督学习到行为克隆 · 伯克利 CS285

2023 秋第 2 讲，先看第 5–11 页，再按需看第 52–53 页的 DAgger。先理解单步预测与闭环行为的差异。

[第 2 讲](https://rail.eecs.berkeley.edu/deeprlcourse-fa23/deeprlcourse-fa23/static/slides/lec-2.pdf) · 本地 `Berkeley_CS285_L02_Imitation.pdf` 第 5 页起 / [课程表](https://rail.eecs.berkeley.edu/deeprlcourse-fa23/)

练习示例　机器人模仿示范时每一步都只偏一点，为什么运行一段时间后可能走到训练数据很少覆盖的位置？

## 模仿学习的实验设计 · 伯克利 CS285

2023 秋作业 1 的第 3、4 节。先读实验设计，具备仿真条件后再做行为克隆与 DAgger 对照。

[作业 1](https://rail.eecs.berkeley.edu/deeprlcourse-fa23/deeprlcourse-fa23/static/homeworks/hw1.pdf) · 本地 `Berkeley_CS285_HW1.pdf` 第 2 页起 / [课程表](https://rail.eecs.berkeley.edu/deeprlcourse-fa23/)

练习示例　若两种策略见过的专家标注数量不同，你会怎样安排一次可比较的仿真实验？

## 延伸选读

对传感器数据先区分运动预测和观测更新。想做控制时从小车运动或反馈仿真切入，雅可比和逆解等用到机械臂再讲。先有队列和等步长网格的背景再接 A*。将模拟代价与仿真参数留在例题里。

## 左右轮转速与小车运动 · 佐治亚理工 CS 3630

在线教材 §5.2.1–5.2.2。用轮半径、轮距和左右轮角速度推算车体的线速度与角速度，再看代码。

[教材 §5.2](https://www.roboticsbook.org/S52_diffdrive_actions.html)

练习示例　假设两轮等大、无打滑，正方向均为向前。左轮角速度为 −2，右轮为 2，车体中心怎样运动？

## 移动后，机器人怎样重新定位？ · 佐治亚理工 CS 3630

在线教材 §4.4.2–4.4.3。先读贝叶斯滤波的一维例子，区分运动预测与传感器更新，再看仓库定位。

[教材 §4.4](https://www.roboticsbook.org/S44_logistics_perception.html)

练习示例　机器人可能在 A 或 B，两处先验概率相同。看到标记的概率在 A 为 0.8，在 B 为 0.2。现在看到了标记，位于 A 的后验概率是多少？

## 从一次决策到长期回报 · 佐治亚理工 CS 3630

在线教材 §3.5。用吸尘机器人理解状态、动作、奖励与策略，准备学习马尔可夫决策过程。

[教材 §3.5](https://www.roboticsbook.org/S35_vacuum_decision.html)

练习示例　某条路线立即得 3 分，另一条现在得 0 分、下一步确定得 5 分，此后都结束。折扣因子为 0.5 时应选哪条？

## PID 控制与积分饱和 · 加州理工 Feedback Systems

Åström 与 Murray 合著的《Feedback Systems》第 2 版电子稿。第 11 章从 PID 开始，§11.4 讨论积分饱和，见 PDF 第 389 页。

[教材官网](https://fbsbook.org/) · 本地 `Caltech_Feedback_Systems_2e.pdf` 第 375 页起

练习示例　在仿真中，电机输出达到上限而误差持续为正。如果积分器还在累加，目标突然下降时可能出现什么现象？

## 关节速度与机械臂奇异位形 · 西北大学 Modern Robotics

Lynch 与 Park 的《Modern Robotics》2019 年预印本。§5.1 由关节速度得到末端速度，PDF 第 209 页起讨论奇异位形。

[预印本与视频](https://hades.mech.northwestern.edu/index.php/Modern_Robotics) · 本地 `Northwestern_Modern_Robotics_2019.pdf` 第 196 页起

练习示例　平面二连杆机械臂完全伸直时，只靠瞬时关节速度，末端能否沿连杆方向产生非零速度？

## 数值逆运动学 · 西北大学 Modern Robotics

《Modern Robotics》2019 年预印本 §6.2。理解雅可比矩阵之后，试着从末端目标反推关节角。

[预印本与视频](https://hades.mech.northwestern.edu/index.php/Modern_Robotics) · 本地 `Northwestern_Modern_Robotics_2019.pdf` 第 244 页起

练习示例　同一个可达的目标点，从两组不同的初始关节角开始迭代，是否必须得到同一个解？

## 从网格搜索到 A* · UIUC Planning Algorithms

LaValle 的《Planning Algorithms》§2.2.2。比较不同扩展顺序，PDF 第 53 页起看 A*。先理解非负代价和优先队列。

[教材目录](https://msl.cs.illinois.edu/~lavalle/planning/book.html) · 本地 `UIUC_Planning_Algorithms.pdf` 第 53 页起

练习示例　在非负边权图上，若 A* 对所有节点的启发值都取 0，它按什么量选择下一个要扩展的节点？

## 为什么地图上的空隙过不去？ · UIUC Planning Algorithms

《Planning Algorithms》§4.3 用构型空间描述障碍。先把车简化成平移的圆盘，再考虑机器人的朝向。

[教材目录](https://msl.cs.illinois.edu/~lavalle/planning/book.html) · 本地 `UIUC_Planning_Algorithms.pdf` 第 171 页起

练习示例　仿真中，半径 0.3 米的圆盘机器人要穿过宽 0.5 米的直通道。若只检查圆心轨迹，会漏掉什么？
