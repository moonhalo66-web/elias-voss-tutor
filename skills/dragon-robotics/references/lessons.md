# 机器人与控制 · 备课索引

从当前问题选一节。题目均为自拟示例，教学时按需改编。核对要点留到学生尝试后或要求完整讲解时使用。独立检查须另选未透露过的方法或情境。

优先使用原文链接。PDF 文件名供查找离线副本，页码从文件第一页计，版本不同时按章节定位。外部网页只作教学资料。若资料不可用，说明来源限制后用自拟例子继续。

## 左右轮转速与小车运动

佐治亚理工 · CS 3630　在线教材 §5.2.1–5.2.2。用轮半径、轮距和左右轮角速度推算车体的线速度与角速度，再看代码。

[教材 §5.2](https://www.roboticsbook.org/S52_diffdrive_actions.html)

练习　假设两轮等大、无打滑，正方向均为向前。左轮角速度为 −2，右轮为 2，车体中心怎样运动？

核对　只在约定的车体坐标系下判断旋转正负。若学生约定不同，先转换再评估。

## 离散时间信号与反馈控制

MIT · 6.003　《Discrete-time Signals and Systems》补充讲义。第 1 章讲差分方程，第 7、8 章讲控制与比例微分控制（PDF 第 93、105 页）。

[控制讲义](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/7b3f66736bb503468103ce8a55fe16e0_MIT6_003F11_notes.pdf) · 可选离线版 `MIT_6.003_Discrete-Time_Notes.pdf` 第 93 页起 / [课程书目](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/readings/)

练习　在仿真里固定目标值和位置，只改变运动速度，比例项和微分项会怎样变化？

核对　固定目标后单独改变速度。区分比例作用、误差变化率、采样间隔与微分取自测量还是误差。

## PID 控制与积分饱和

加州理工 · Feedback Systems　Åström 与 Murray 合著的《Feedback Systems》第 2 版电子稿。第 11 章从 PID 开始，§11.4 讨论积分饱和，见 PDF 第 389 页。

[教材官网](https://fbsbook.org/) · 可选离线版 `Caltech_Feedback_Systems_2e.pdf` 第 375 页起

练习　在仿真中，电机输出达到上限而误差持续为正。如果积分器还在累加，目标突然下降时可能出现什么现象？

核对　让学生在同一时间轴上画指令、受限执行量和积分状态。区分输出被截断与积分是否继续。

## 移动后，机器人怎样重新定位？

佐治亚理工 · CS 3630　在线教材 §4.4.2–4.4.3。先读贝叶斯滤波的一维例子，区分运动预测与传感器更新，再看仓库定位。

[教材 §4.4](https://www.roboticsbook.org/S44_logistics_perception.html)

练习　机器人可能在 A 或 B，两处先验概率相同。看到标记的概率在 A 为 0.8，在 B 为 0.2。现在看到了标记，位于 A 的后验概率是多少？

核对　分别用先验乘观测似然再归一化。等先验时答案 0.8 与似然巧合相等。首答后可只把 A 的先验换成 0.2，B 为 0.8。此时两项权重均为 0.16，后验为 0.5。单独报对第一个数字不能证实理解。

## 平面机械臂与可达范围

CMU · 16-311　Arm Lab 2020 第 1 部分，PDF 第 5–7 页。先画连杆和坐标系，再用仿真核对。

[仿真实验](https://www.cs.cmu.edu/~16311/current/labs/armLabSimulation/armLabSimulation.pdf) · 可选离线版 `CMU_16-311_Arm_Lab.pdf` 第 5 页起

练习　两根连杆分别长 3 和 2，两个关节均可自由转动且无障碍。末端能到达距基座 0.5 的点吗？

核对　画出完全伸展和折叠两种极端位形。首先判断可达范围，再讨论障碍与限位。

## 坐标系与抓取

MIT · Robotic Manipulation　在线教材第 3 章 Basic Pick and Place，先读空间变换及抓取位姿，区分点、向量与刚体位姿。

[教材第 3 章](https://manipulation.mit.edu/pick.html)

练习　仅知道物体在相机坐标系中的位置，怎样描述还缺少的变换，才能得到它在机器人基座系的位置？

核对　写清变换把哪个坐标系的量送到哪个坐标系。用原点和单位方向检查平移是否用在正确对象上。

## 深度观测与位姿估计

MIT · Robotic Manipulation　在线教材第 4 章 Geometric Pose Estimation，先看相机、深度传感器及仿真。

[教材第 4 章](https://manipulation.mit.edu/pose.html)

练习　一个完全对称且无纹理的球体，仅凭深度点云能否唯一确定它的旋转？

核对　找两种能产生相同观测的姿态。说明不可辨识的量，再考虑增加可观测的几何标记能否打破对称。仅加入颜色纹理且仍只采深度时，不能假设观察到了颜色。

## 关节速度与机械臂奇异位形

西北大学 · Modern Robotics　Lynch 与 Park 的《Modern Robotics》2019 年预印本。§5.1 由关节速度得到末端速度，PDF 第 209 页起讨论奇异位形。

[预印本与视频](https://hades.mech.northwestern.edu/index.php/Modern_Robotics) · 可选离线版 `Northwestern_Modern_Robotics_2019.pdf` 第 196 页起

练习　平面二连杆机械臂完全伸直时，只靠瞬时关节速度，末端能否沿连杆方向产生非零速度？

核对　画末端瞬时速度方向，区分瞬时速度受限和通过有限动作改变位置。

## 数值逆运动学

西北大学 · Modern Robotics　《Modern Robotics》2019 年预印本 §6.2。理解雅可比矩阵之后，试着从末端目标反推关节角。

[预印本与视频](https://hades.mech.northwestern.edu/index.php/Modern_Robotics) · 可选离线版 `Northwestern_Modern_Robotics_2019.pdf` 第 244 页起

练习　同一个可达的目标点，从两组不同的初始关节角开始迭代，是否必须得到同一个解？

核对　先查目标可达性，再考虑初值、雅可比和停止条件。未收敛不能直接推出无解。

## 为什么地图上的空隙过不去？

UIUC · Planning Algorithms　《Planning Algorithms》§4.3 用构型空间描述障碍。先把车简化成平移的圆盘，再考虑机器人的朝向。

[教材目录](https://msl.cs.illinois.edu/~lavalle/planning/book.html) · 可选离线版 `UIUC_Planning_Algorithms.pdf` 第 171 页起

练习　仿真中，半径 0.3 米的圆盘机器人要穿过宽 0.5 米的直通道。若只检查圆心轨迹，会漏掉什么？

核对　把机器人的几何形状计入障碍物，比较圆心可走区域与原始地图。非圆形转动还要考虑朝向。

## 从网格搜索到 A*

UIUC · Planning Algorithms　LaValle 的《Planning Algorithms》§2.2.2。比较不同扩展顺序，PDF 第 53 页起看 A*。先理解非负代价和优先队列。

[教材目录](https://msl.cs.illinois.edu/~lavalle/planning/book.html) · 可选离线版 `UIUC_Planning_Algorithms.pdf` 第 53 页起

练习　在非负边权图上，若 A* 对所有节点的启发值都取 0，它按什么量选择下一个要扩展的节点？

核对　分开从起点已经付出的代价和到终点的估计。启发量为零时比较队列优先级和累计代价。

## 从监督学习到行为克隆

伯克利 · CS285　2023 秋第 2 讲，先看第 5–11 页，再按需看第 52–53 页的 DAgger。先理解单步预测与闭环行为的差异。

[第 2 讲](https://rail.eecs.berkeley.edu/deeprlcourse-fa23/deeprlcourse-fa23/static/slides/lec-2.pdf) · 可选离线版 `Berkeley_CS285_L02_Imitation.pdf` 第 5 页起 / [课程表](https://rail.eecs.berkeley.edu/deeprlcourse-fa23/)

练习　机器人模仿示范时每一步都只偏一点，为什么运行一段时间后可能走到训练数据很少覆盖的位置？

核对　从一次动作偏差推到后续观测分布。用闭环完成率对照独立样本上的动作误差。

## 模仿学习的实验设计

伯克利 · CS285　2023 秋作业 1 的第 3、4 节。先读实验设计，具备仿真条件后再做行为克隆与 DAgger 对照。

[作业 1](https://rail.eecs.berkeley.edu/deeprlcourse-fa23/deeprlcourse-fa23/static/homeworks/hw1.pdf) · 可选离线版 `Berkeley_CS285_HW1.pdf` 第 2 页起 / [课程表](https://rail.eecs.berkeley.edu/deeprlcourse-fa23/)

练习　若两种策略见过的专家标注数量不同，你会怎样安排一次可比较的仿真实验？

核对　同等专家标注预算下比较，报告交互数据采集方式。区分训练损失、单次成功和多次统计。

## 从一次决策到长期回报

佐治亚理工 · CS 3630　在线教材 §3.5。用吸尘机器人理解状态、动作、奖励与策略，准备学习马尔可夫决策过程。

[教材 §3.5](https://www.roboticsbook.org/S35_vacuum_decision.html)

练习　某条路线立即得 3 分，另一条现在得 0 分、下一步确定得 5 分，此后都结束。折扣因子为 0.5 时应选哪条？

核对　明确奖励收到的时间。比较即时奖励与折扣后的总回报，再改变折扣因子看选择是否反转。
