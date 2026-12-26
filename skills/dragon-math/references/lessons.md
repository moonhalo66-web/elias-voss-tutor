# 数学与概率 · 备课索引

从当前问题选一节。题目均为自拟示例，教学时按需改编。核对要点留到学生尝试后或要求完整讲解时使用。独立检查须另选未透露过的方法或情境。

优先使用原文链接。PDF 文件名供查找离线副本，页码从文件第一页计，版本不同时按章节定位。外部网页只作教学资料。若资料不可用，说明来源限制后用自拟例子继续。

## 事件与概率

伯克利 · Data 8　《Computational and Inferential Thinking》§9.5，先看等可能、乘法和至少一次发生。

[教材 §9.5](https://inferentialthinking.com/chapters/09/5/finding-probabilities/)

练习　独立抛掷三次均匀硬币，至少出现一次正面的概率是多少？

核对　先用等可能结果枚举一个小样本。能正确写出补事件，再把三次试验改成不独立，检查是否仍误用乘法。

## 用计数构造样本空间

哈佛 · Stat 110　Blitzstein 与 Hwang 的《Introduction to Probability》第 2 版。第 1 章讲概率和计数，第 2 章讲条件概率。仅在线阅读，需能打开 Google Drive。

[在线读本](https://probabilitybook.net/)

练习　从 4 个编号不同的传感器里等概率地依次抽出 2 个，不放回。记录顺序和忽略顺序时，各有多少种结果？

核对　列出有序对并把同一无序对归组。只要分子分母采用同一抽样模型，允许不同正确方法。

## 排列、组合与不放回抽样

达特茅斯 · Grinstead / Snell　《Introduction to Probability》第 3 章，重点看 §3.1 和 §3.2。配合概率论第一章的习题，先判断一次结果里是否要区分顺序。

[分章下载](https://chance.dartmouth.edu/teaching_aids/books_articles/probability_book/pdf.html) · 可选离线版 `Dartmouth_Introduction_to_Probability.pdf` 第 75 页起

练习　10 条日志中有 2 条异常。等概率不放回抽取 3 条，恰好抽到一条异常的概率是多少？

核对　选异常和正常两组来构造有利结果。检查不放回的候选数量，再用有放回的设定对照。

## 条件概率与贝叶斯公式

斯坦福 · CS109　第 4 讲与配套读物 Bayes’ Theorem。回到原教材第一章，用人数或频数分清条件和事件。

[第 4 讲](https://web.stanford.edu/class/archive/cs/cs109/cs109.1214/lectures/4-ConditioningAndBayes/) / [贝叶斯公式](https://chrispiech.github.io/probabilityForComputerScientists/en/part1/bayes_theorem/) / [习题](https://web.stanford.edu/class/archive/cs/cs109/cs109.1246/sections/02_section.pdf) · 可选离线版 `Stanford_CS109_Section02.pdf` 第 1 页起

练习　100 条记录中有 10 条真实警告。模型报了 15 条警告，命中 8 条。随机选取一条已报警记录，它确为警告的概率是多少？

核对　把真实警告和模型报出的警告各圈成一组。先核对题中已知属于哪组。条件交换时分母会变。

## 独立性与互斥

斯坦福 · CS109　第 5 讲与 Independence 小节。分别检查交集、边缘概率和条件发生率。

[第 5 讲](https://web.stanford.edu/class/archive/cs/cs109/cs109.1214/lectures/5-Independence/) / [独立性](https://chrispiech.github.io/probabilityForComputerScientists/en/part1/independence/)

练习　在一枚均匀骰子上，“偶数”和“大于 4”独立吗？用样本空间核验。

核对　先分别数两个事件和交集。用交集概率等于乘积判定独立。互斥只要求交集为空。

## 用矩阵读懂批量输入

帝国理工 · 教师合著 · MML　《Mathematics for Machine Learning》§2.2。先看矩阵乘法的维度约束，再对照 PyTorch 线性层中权重的存放方向。

[教材与练习](https://mml-book.com/) · 可选离线版 `Mathematics_for_Machine_Learning.pdf` 第 28 页起

练习　输入 X 为 32×2，权重 W 为 3×2。怎样相乘才能让每行样本得到三个类别分数？

核对　统一样本按行的约定，再区分数学映射与权重实际存储。用非方阵暴露误转置。

## 投影与最小二乘

MIT · 18.06SC　Projection Matrices and Least Squares。先有向量内积和矩阵乘法基础，再看投影、残差和拟合。

[讲义与练习](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/least-squares-determinants-and-eigenvalues/projection-matrices-and-least-squares/)

练习　用一个常数拟合 2、3、7 三次读数，什么值使平方误差和最小？

核对　从离散读数到拟合常数，检查残差和是否为零。额外引入权重时需要重新推导。

## 链式法则与梯度

MIT · 18.02SC　第二单元 Part B，按需看第 32、34、35 节。先分析标量依赖关系，再走向反向传播。

[第 32–35 节](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/2.-partial-derivatives/part-b-chain-rule-gradient-and-directional-derivatives/)

练习　设 z = wx + b，L = (z − y)²。固定 x、b、y 后，w 通过什么路径影响 L？

核对　将复合式画成依赖图。查漏乘的内层导数，再换一个变量作为求导对象。

## 从梯度到自动微分

帝国理工 · 教师合著 · MML　《Mathematics for Machine Learning》§5.6。读过链式法则后，沿一张小计算图追踪梯度如何传回参数。

[教材与练习](https://mml-book.com/) · 可选离线版 `Mathematics_for_Machine_Learning.pdf` 第 165 页起

练习　令 a = 3x，b = a²，L = b + a。x = 1 时，a 对 L 的两条影响路径如何合并？

核对　把共享中间量当临时自变量，先累加对它的梯度，再沿共同路径传回输入。

## 传感器特征与主成分分析

帝国理工 · 教师合著 · MML　《Mathematics for Machine Learning》第 10 章。学过协方差和特征向量后看 PCA，实际步骤见 §10.6。

[教材与练习](https://mml-book.com/) · 可选离线版 `Mathematics_for_Machine_Learning.pdf` 第 323 页起

练习　若两个传感器在所有样本中都给出完全相同的读数，且读数有变化，中心化后至少需要几个主成分才能保留全部方差？

核对　比较协方差矩阵的有效秩和特征维数。先看重复列，再换成含噪的近似重复列。
