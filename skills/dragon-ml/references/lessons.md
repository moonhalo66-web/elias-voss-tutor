# 机器学习与 PyTorch · 备课索引

从当前问题选一节。题目均为自拟示例，教学时按需改编。核对要点留到学生尝试后或要求完整讲解时使用。独立检查须另选未透露过的方法或情境。

优先使用原文链接。PDF 文件名供查找离线副本，页码从文件第一页计，版本不同时按章节定位。外部网页只作教学资料。若资料不可用，说明来源限制后用自拟例子继续。

## 警告识别与 F1 分数

斯坦福 · CS230　第 8 周先读 Confusion Matrix 和 Precision, Recall, and the F1 Score。将警告类单独视为正类，保留原三分类标签。

[第 8 周讲义](https://cs230.stanford.edu/section/8/)

练习　假设真实警告有 16 条，模型报了 12 条，其中 9 条命中。这个模型在警告类上的 F1 是多少？

核对　先核对 TP、FP、FN 及其对应分母。用 F1 = 2TP/(2TP+FP+FN) 对照，三项全零时先说明约定。

## 警告变少后，精确率会怎样？

华盛顿大学 · CSE 473 参考书 · 中译版　华盛顿大学课程推荐《动手学深度学习》。这里读中文 PyTorch 基础篇 §3.4，先看类别比例如何影响精确率，再看置信度校准。

[中文 §3.4](https://zh.d2l.ai/chapter_linear-classification/classification.html) · 可选离线版 `D2L_PyTorch_Basics_ZH.pdf` 第 159 页起

练习　两批各 1000 条记录，真实警告分别占 10% 和 1%。假设两批的召回率均为 90%，误报率均为 10%，哪一批报出的警告更可信？

核对　用两组相同总量的整数表分别标注正例与负例，误报率乘真实负例数。注意误报率与一减精确率不同。

## 误报和漏报的代价

佐治亚理工 · CS 3630　《Introduction to Robotics and Perception》§2.5.3–2.5.4。分拣机器人如何利用后验概率和不同的错误代价选择动作？

[教材 §2.5](https://www.roboticsbook.org/S25_sorter_decision_theory.html)

练习　模拟报警器漏报一次扣 9 分，误报一次扣 1 分，判对不扣分。假设某条数据确为警告的概率是 20%，哪个选择的期望扣分更少？

核对　列动作和真值的代价表，按条件概率求各动作的平均代价。题目给定的概率与未经校准的分数分开。

## 训练集与测试集

伯克利 · Data 8　《Computational and Inferential Thinking》§17.2，先看为什么在训练数据上测试可能过于乐观。

[教材 §17.2](https://inferentialthinking.com/chapters/17/2/training-and-testing/index.html)

练习　同一次运行中相邻帧极为相似。随机按帧划分，能否检验对新一次运行的泛化？

核对　以运行批次或设备为划分单位，观察相邻帧是否横跨训练与测试。监督信息没有直接泄露也可能高估泛化。

## 小批次更新与损失统计

CMU · 11-785　2024 秋第 7 讲，PDF 第 83–96 页。区分小批次更新时见到的损失与固定参数后的统一评估。

[第 7 讲](https://deeplearning.cs.cmu.edu/F24/document/slides/lec7.stochastic_gradient.pdf) · 可选离线版 `CMU_11-785_L07_Optimization.pdf` 第 83 页起 / [课程表](https://deeplearning.cs.cmu.edu/F24/)

练习　三个批次分别含 4、4、2 个样本，批内平均损失为 1、2、6。所有样本的平均损失是多少？

核对　区分按样本和按批平均。只有普通逐样本均值才直接乘批大小，使用类别权重或忽略标签时检查实际归一化分母。

## 从线性分类到多层网络

斯坦福 · CS231n　对照 Training a Softmax Linear Classifier 与 Training a Neural Network。原文使用 NumPy，可迁移到 PyTorch。

[分类案例](https://cs231n.github.io/neural-networks-case-study/)

练习　若两个带偏置的线性层之间没有激活函数，它们能否单靠叠加分开异或数据？

核对　让学生合并两次仿射映射，追踪偏置。再换成有激活函数的模型，请学生指出哪一步不再成立。

## 给分类器加一层隐藏层

华盛顿大学 · CSE 473 参考书 · 中译版　《动手学深度学习》中文 PyTorch 基础篇 §4.2.2。观察如何组合 Linear 与 ReLU，再把图像任务换成两个传感器输入、三个输出类别。

[中文 §4.2](https://zh.d2l.ai/chapter_multilayer-perceptrons/mlp-implementation.html) · 可选离线版 `D2L_PyTorch_Basics_ZH.pdf` 第 194 页起

练习　每批 16 条，每条 2 个特征。中间隐藏层有 8 个单元，输出 3 个类别。两次线性变换后的形状分别是什么？

核对　先保留批量维，沿两层分别追踪输入和输出通道。普通交叉熵训练用原始得分。

## 反向传播中的多条路径

CMU · 11-785　2024 秋第 5 讲，PDF 第 17–23 页。先跟踪同一个变量对两条计算路径的影响。

[第 5 讲](https://deeplearning.cs.cmu.edu/F24/document/slides/lec5.pdf) · 可选离线版 `CMU_11-785_L05_Backpropagation.pdf` 第 17 页起 / [反向传播图解](https://cs231n.github.io/optimization-2/)

练习　令 a = 2x、b = x²、L = a + b。x = 3 时，两个分支各贡献了多少梯度？

核对　给同一输入画两条路径，先各算局部贡献，再在汇合处累加。不要把两条平行路径上的导数相乘。

## 如何检查梯度

斯坦福 · CS231n　Gradient Checks 小节。先用平滑标量函数做数值对照，再看不可导点和浮点误差。

[梯度检查](https://cs231n.github.io/neural-networks-3/)

练习　用中心差分检查 ReLU 在零点附近的梯度，为什么可能与框架给出的值不同？

核对　固定参数和随机性，先在平滑区域检查。跨越折点或数值步长过小时，差异本身不足以证明实现错误。

## 卷积网络与 PyTorch

斯坦福 · CS231n　先读 Convolutional Layer，再选 2024 年作业 2 的 Q5。按原课程版本核对环境，只在需要时使用作业。

[卷积层讲义](https://cs231n.github.io/convolutional-networks/) / [作业 2 · Q5](https://cs231n.github.io/assignments2024/assignment2/)

练习　输入形状为 [8, 3, 32, 32]，卷积核为 3×3，步幅 2，填充 1，输出通道数 16。预测输出形状。

核对　先独立核对一个空间方向，再看输出通道。不要把批量和卷积核数量混为一谈。

## 换环境后，哪些规律还成立？

华盛顿大学 · CSE 473 参考书 · 中译版　《动手学深度学习》中文 PyTorch 基础篇 §3.6。区分输入分布变化、类别比例变化和概念变化，留到评估新场景时对照。

[中文 §3.6](https://zh.d2l.ai/chapter_linear-classification/environment-and-distribution-shift.html) · 可选离线版 `D2L_PyTorch_Basics_ZH.pdf` 第 170 页起

练习　假设各类内部的读数分布不变，换机房后真实故障比例从 1% 升到 8%。这更符合哪类分布偏移？

核对　分别考察类别先验、类内输入分布与决策关系。仅凭准确率下降不能唯一定位偏移类型。

## 给神经网络找个简单的对照

康奈尔 · CS 4780　第 2 讲介绍 k 近邻和维度灾难。可以在相同训练集和验证集上，把近邻模型作为机器人分类器的基线。

[第 2 讲](https://www.cs.cornell.edu/courses/cs4780/2018fa/lectures/lecturenote02_kNN.html)

练习　不改变物理读数，只把距离单位从米换成毫米。未标准化的欧氏距离近邻还一定相同吗？

核对　先问有哪些特征。所有轴同时等比例缩放时，近邻次序不变。若还有温度等未缩放的轴，可构造次序改变的例子。拟合标准化参数时只用训练数据。

## 误差分析与对照实验

斯坦福 · CS229　讲义第 3–5 页，查看单个组件得到改善时，整体系统的表现如何变化。用于选取研究中的对照。

[误差分析](https://cs229.stanford.edu/section/error-analysis.pdf) · 可选离线版 `Stanford_CS229_Error_Analysis.pdf` 第 3 页起

练习　要区分警告漏判来自传感器预处理还是分类模型，你会先替换哪一环，固定哪些条件？

核对　固定评价集和其余环节，观察替换一个组件后的变化。区分诊断性理想替换与可以实际部署的改进。
