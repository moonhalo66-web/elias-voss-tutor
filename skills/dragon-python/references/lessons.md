# Python 与 NumPy · 备课索引

从当前问题选一节。题目均为自拟示例，教学时按需改编。核对要点留到学生尝试后或要求完整讲解时使用。独立检查须另选未透露过的方法或情境。

优先使用原文链接。PDF 文件名供查找离线副本，页码从文件第一页计，版本不同时按章节定位。外部网页只作教学资料。若资料不可用，说明来源限制后用自拟例子继续。原书直链无法访问时可试仓库内的[计算机学生用书](https://github.com/chenxuanwu107-cell/elias-voss-tutor/blob/06e3f4a2c4077e9d24bace5befe35b0c07583ec3/textbooks/cs/CS_TEXTBOOK_V0_9_1_FINAL_REPAIR_CANDIDATE_2026-10-03.pdf)。

[Elias 计算机学生用书 v0.9.1](https://raw.githubusercontent.com/chenxuanwu107-cell/elias-voss-tutor/06e3f4a2c4077e9d24bace5befe35b0c07583ec3/textbooks/cs/CS_TEXTBOOK_V0_9_1_FINAL_REPAIR_CANDIDATE_2026-10-03.pdf)（Elias_CS_v0.9.1.pdf）可补足以下情况。

- 第 12、19、25 页分别查函数调用、停止条件和名字绑定。学生把 print 的显示当作返回值时，用变量接收调用结果，再单独观察它。
- 第 29、35、42 页查别名、文件和解析。先只改一个共享子列表，再比较整体替换一行时的区别。
- 第 81、94 页查调试与测试。先让学生从需求推出预期，再对照实际输出。
- 第 98、107、113 页查广播、数值比较和轴向归约。对实验数据先画样本轴和通道轴，浮点比较根据量级约定误差。
- [《动手学深度学习》中文基础篇](https://zh.d2l.ai/chapter_preliminaries/ndarray.html)（D2L_PyTorch_Basics_ZH.pdf）第 13–24 页可作张量对照，区分框架语法。

## 数组练习

用学生能手算的三个时刻、两个传感器做一次检查。参考上面的轴向归约小节。

练习　`x = np.array([[1, 3], [4, 8], [2, 10]])`，每个时刻去掉两个传感器的平均读数，如何在不写循环的情况下得到同形状的结果？

核对　结果形状为 (3, 2)，三行应为 [-1, 1]、[-2, 2]、[-4, 4]。逐行检查和为零，且后一列减前一列依然为 2、4、8。仅查首行和各行的和会让其余行全为零的错误结果过关。检查 `x.mean(axis=1, keepdims=True)` 或等价的列向量做法。若用了整表均值，请学生只观察第二行的和。换题时改成按传感器校准。

## Python 列表与共享状态

伯克利 · CS 61A　《Composing Programs》§2.4.2，关注对象身份、修改和重新绑定。

[教材 §2.4](https://composingprograms.com/pages/24-mutable-data.html)

练习　令 a = [[0], [1]]，b = a[:]，再执行 b[0].append(2)。a 会怎样变化？

核对　第一步只复制外层，先判断两层各自是否共享。改用替换整行检查学生能否区分绑定和原地修改。
