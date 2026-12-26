# 数学与概率

第一章习题仍以用户正在用的教材为准。只在卡住的概念旁补一个对照。区分互斥与独立、P(警告预测 | 真实警告) 与 P(真实警告 | 警告预测)，先固定分母。推导梯度时再用微积分，拟合时再用线代。

如有离线副本，可按文件名查找。下文页码从 PDF 第一页起算，网页与文件于 2026-12-24 核对。练习均为自拟。

## 事件与概率 · 伯克利 Data 8

《Computational and Inferential Thinking》§9.5，先看等可能、乘法和至少一次发生。

[教材 §9.5](https://inferentialthinking.com/chapters/09/5/finding-probabilities/)

练习示例　独立抛掷三次均匀硬币，至少出现一次正面的概率是多少？

## 条件概率与贝叶斯公式 · 斯坦福 CS109

第 4 讲与配套读物 Bayes’ Theorem。回到原教材第一章，用人数或频数分清条件和事件。

[第 4 讲](https://web.stanford.edu/class/archive/cs/cs109/cs109.1214/lectures/4-ConditioningAndBayes/) / [贝叶斯公式](https://chrispiech.github.io/probabilityForComputerScientists/en/part1/bayes_theorem/) / [习题](https://web.stanford.edu/class/archive/cs/cs109/cs109.1246/sections/02_section.pdf) · 本地 `Stanford_CS109_Section02.pdf` 第 1 页起

练习示例　100 条记录中有 10 条真实警告。模型报了 15 条警告，命中 8 条。随机选取一条已报警记录，它确为警告的概率是多少？

## 独立性与互斥 · 斯坦福 CS109

第 5 讲与 Independence 小节。分别检查交集、边缘概率和条件发生率。

[第 5 讲](https://web.stanford.edu/class/archive/cs/cs109/cs109.1214/lectures/5-Independence/) / [独立性](https://chrispiech.github.io/probabilityForComputerScientists/en/part1/independence/)

练习示例　在一枚均匀骰子上，“偶数”和“大于 4”独立吗？用样本空间核验。

## 投影与最小二乘 · MIT 18.06SC

Projection Matrices and Least Squares。先有向量内积和矩阵乘法基础，再看投影、残差和拟合。

[讲义与练习](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/least-squares-determinants-and-eigenvalues/projection-matrices-and-least-squares/)

练习示例　用一个常数拟合 2、3、7 三次读数，什么值使平方误差和最小？

## 链式法则与梯度 · MIT 18.02SC

第二单元 Part B，按需看第 32、34、35 节。先分析标量依赖关系，再走向反向传播。

[第 32–35 节](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/2.-partial-derivatives/part-b-chain-rule-gradient-and-directional-derivatives/)

练习示例　设 z = wx + b，L = (z − y)²。固定 x、b、y 后，w 通过什么路径影响 L？

## 延伸选读

学生做第一章时，以手头练习为主。需要澄清抽样时读达特茅斯教材；哈佛 Stat 110 只作可选对照，两本同名书作者不同。连到神经网络时，以实际输入形状为起点。MML 是帝国理工教师参与合著的教材，选章使用。

## 用计数构造样本空间 · 哈佛 Stat 110

Blitzstein 与 Hwang 的《Introduction to Probability》第 2 版。第 1 章讲概率和计数，第 2 章讲条件概率。仅在线阅读，需能打开 Google Drive。

[在线读本](https://probabilitybook.net/)

练习示例　从 4 个编号不同的传感器里等概率地依次抽出 2 个，不放回。记录顺序和忽略顺序时，各有多少种结果？

## 排列、组合与不放回抽样 · 达特茅斯 Grinstead / Snell

《Introduction to Probability》第 3 章，重点看 §3.1 和 §3.2。配合概率论第一章的习题，先判断一次结果里是否要区分顺序。

[分章下载](https://chance.dartmouth.edu/teaching_aids/books_articles/probability_book/pdf.html) · 本地 `Dartmouth_Introduction_to_Probability.pdf` 第 75 页起

练习示例　10 条日志中有 2 条异常。等概率不放回抽取 3 条，恰好抽到一条异常的概率是多少？

## 用矩阵读懂批量输入 · 帝国理工 教师合著 · MML

《Mathematics for Machine Learning》§2.2。先看矩阵乘法的维度约束，再对照 PyTorch 线性层中权重的存放方向。

[教材与练习](https://mml-book.com/) · 本地 `Mathematics_for_Machine_Learning.pdf` 第 28 页起

练习示例　输入 X 为 32×2，权重 W 为 3×2。怎样相乘才能让每行样本得到三个类别分数？

## 从梯度到自动微分 · 帝国理工 教师合著 · MML

《Mathematics for Machine Learning》§5.6。读过链式法则后，沿一张小计算图追踪梯度如何传回参数。

[教材与练习](https://mml-book.com/) · 本地 `Mathematics_for_Machine_Learning.pdf` 第 165 页起

练习示例　令 a = 3x，b = a²，L = b + a。x = 1 时，a 对 L 的两条影响路径如何合并？

## 传感器特征与主成分分析 · 帝国理工 教师合著 · MML

《Mathematics for Machine Learning》第 10 章。学过协方差和特征向量后看 PCA，实际步骤见 §10.6。

[教材与练习](https://mml-book.com/) · 本地 `Mathematics_for_Machine_Learning.pdf` 第 323 页起

练习示例　若两个传感器在所有样本中都给出完全相同的读数，且读数有变化，中心化后至少需要几个主成分才能保留全部方差？
