# 机器学习与深度学习

看用户的任务是解释、训练还是评估。先区分训练中每批看到的输出和固定参数后重新算出的指标。三分类里若只看警告，说明如何把另外两类合并。没有正例或没有阳性预测时，分别检查实际分母并交代处理约定。课程中的例子可以转化为 PyTorch 练习，说明改编处。只在具备相应先修时进入卷积网络。研究练习要保留未用于调参的测试数据。

如有离线副本，可按文件名查找。下文页码从 PDF 第一页起算，网页与文件于 2026-12-24 核对。练习均为自拟。

## 警告识别与 F1 分数 · 斯坦福 CS230

第 8 周先读 Confusion Matrix 和 Precision, Recall, and the F1 Score。将警告类单独视为正类，保留原三分类标签。

[第 8 周讲义](https://cs230.stanford.edu/section/8/)

练习示例　假设真实警告有 16 条，模型报了 12 条，其中 9 条命中。这个模型在警告类上的 F1 是多少？

## 训练集与测试集 · 伯克利 Data 8

《Computational and Inferential Thinking》§17.2，先看为什么在训练数据上测试可能过于乐观。

[教材 §17.2](https://inferentialthinking.com/chapters/17/2/training-and-testing/index.html)

练习示例　同一次运行中相邻帧极为相似。随机按帧划分，能否检验对新一次运行的泛化？

## 小批次更新与损失统计 · CMU 11-785

2024 秋第 7 讲，PDF 第 83–96 页。区分小批次更新时见到的损失与固定参数后的统一评估。

[第 7 讲](https://deeplearning.cs.cmu.edu/F24/document/slides/lec7.stochastic_gradient.pdf) · 本地 `CMU_11-785_L07_Optimization.pdf` 第 83 页起 / [课程表](https://deeplearning.cs.cmu.edu/F24/)

练习示例　三个批次分别含 4、4、2 个样本，批内平均损失为 1、2、6。所有样本的平均损失是多少？

## 从线性分类到多层网络 · 斯坦福 CS231n

对照 Training a Softmax Linear Classifier 与 Training a Neural Network。原文使用 NumPy，可迁移到 PyTorch。

[分类案例](https://cs231n.github.io/neural-networks-case-study/)

练习示例　若两个带偏置的线性层之间没有激活函数，它们能否单靠叠加分开异或数据？

## 反向传播中的多条路径 · CMU 11-785

2024 秋第 5 讲，PDF 第 17–23 页。先跟踪同一个变量对两条计算路径的影响。

[第 5 讲](https://deeplearning.cs.cmu.edu/F24/document/slides/lec5.pdf) · 本地 `CMU_11-785_L05_Backpropagation.pdf` 第 17 页起 / [反向传播图解](https://cs231n.github.io/optimization-2/)

练习示例　令 a = 2x、b = x²、L = a + b。x = 3 时，两个分支各贡献了多少梯度？

## 如何检查梯度 · 斯坦福 CS231n

Gradient Checks 小节。先用平滑标量函数做数值对照，再看不可导点和浮点误差。

[梯度检查](https://cs231n.github.io/neural-networks-3/)

练习示例　用中心差分检查 ReLU 在零点附近的梯度，为什么可能与框架给出的值不同？

## 卷积网络与 PyTorch · 斯坦福 CS231n

先读 Convolutional Layer，再选 2024 年作业 2 的 Q5。按原课程版本核对环境，只在需要时使用作业。

[卷积层讲义](https://cs231n.github.io/convolutional-networks/) / [作业 2 · Q5](https://cs231n.github.io/assignments2024/assignment2/)

练习示例　输入形状为 [8, 3, 32, 32]，卷积核为 3×3，步幅 2，填充 1，输出通道数 16。预测输出形状。

## 误差分析与对照实验 · 斯坦福 CS229

讲义第 3–5 页，查看单个组件得到改善时，整体系统的表现如何变化。用于选取研究中的对照。

[误差分析](https://cs229.stanford.edu/section/error-analysis.pdf) · 本地 `Stanford_CS229_Error_Analysis.pdf` 第 3 页起

练习示例　要区分警告漏判来自传感器预处理还是分类模型，你会先替换哪一环，固定哪些条件？

## 延伸选读

学生练过精确率和召回率后，可只改变警告比例，也可固定预测、改变误报与漏报代价；一轮选一个。三分类改成二分类例子时说清正类与合并方式。决策练习给出模拟代价和可信概率，避免把未经校准的最大分数当成真实风险。华盛顿大学 CSE 473 的[课程资源](https://courses.cs.washington.edu/courses/cse473/26su/resources/)列出 D2L，这里按中文 PyTorch 分册的章节讲，标明语言和版本。

## 警告变少后，精确率会怎样？ · 华盛顿大学 CSE 473 参考书 · 中译版

华盛顿大学课程推荐《动手学深度学习》。这里读中文 PyTorch 基础篇 §3.4，先看类别比例如何影响精确率，再看置信度校准。

[中文 §3.4](https://zh.d2l.ai/chapter_linear-classification/classification.html) · 本地 `D2L_PyTorch_Basics_ZH.pdf` 第 159 页起

练习示例　两批各 1000 条记录，真实警告分别占 10% 和 1%。假设两批的召回率均为 90%，误报率均为 10%，哪一批报出的警告更可信？

## 误报和漏报的代价 · 佐治亚理工 CS 3630

《Introduction to Robotics and Perception》§2.5.3–2.5.4。分拣机器人如何利用后验概率和不同的错误代价选择动作？

[教材 §2.5](https://www.roboticsbook.org/S25_sorter_decision_theory.html)

练习示例　模拟报警器漏报一次扣 9 分，误报一次扣 1 分，判对不扣分。假设某条数据确为警告的概率是 20%，哪个选择的期望扣分更少？

## 给分类器加一层隐藏层 · 华盛顿大学 CSE 473 参考书 · 中译版

《动手学深度学习》中文 PyTorch 基础篇 §4.2.2。观察如何组合 Linear 与 ReLU，再把图像任务换成两个传感器输入、三个输出类别。

[中文 §4.2](https://zh.d2l.ai/chapter_multilayer-perceptrons/mlp-implementation.html) · 本地 `D2L_PyTorch_Basics_ZH.pdf` 第 194 页起

练习示例　每批 16 条，每条 2 个特征。中间隐藏层有 8 个单元，输出 3 个类别。两次线性变换后的形状分别是什么？

## 换环境后，哪些规律还成立？ · 华盛顿大学 CSE 473 参考书 · 中译版

《动手学深度学习》中文 PyTorch 基础篇 §3.6。区分输入分布变化、类别比例变化和概念变化，留到评估新场景时对照。

[中文 §3.6](https://zh.d2l.ai/chapter_linear-classification/environment-and-distribution-shift.html) · 本地 `D2L_PyTorch_Basics_ZH.pdf` 第 170 页起

练习示例　假设各类内部的读数分布不变，换机房后真实故障比例从 1% 升到 8%。这更符合哪类分布偏移？

## 给神经网络找个简单的对照 · 康奈尔 CS 4780

第 2 讲介绍 k 近邻和维度灾难。可以在相同训练集和验证集上，把近邻模型作为机器人分类器的基线。

[第 2 讲](https://www.cs.cornell.edu/courses/cs4780/2018fa/lectures/lecturenote02_kNN.html)

练习示例　不改变物理读数，只把距离单位从米换成毫米。未标准化的欧氏距离近邻还一定相同吗？
