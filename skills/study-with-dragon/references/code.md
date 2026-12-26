# 计算机与英语

从当前实现和它承诺的行为出发。遇到 Stanford 教学库、旧版 C++ 或非标准头文件，明确指出依赖，默认给出适合学生编译环境的标准库做法。英语只按用户的英语学习目标选读。原仓库两本学生用书均为项目作者提供的候选版本，不能当作高校出版的教材。

如有离线副本，可按文件名查找。下文页码从 PDF 第一页起算，网页与文件于 2026-12-24 核对。练习均为自拟。

## Python 列表与共享状态 · 伯克利 CS 61A

《Composing Programs》§2.4.2，关注对象身份、修改和重新绑定。

[教材 §2.4](https://composingprograms.com/pages/24-mutable-data.html)

练习示例　令 a = [[0], [1]]，b = a[:]，再执行 b[0].append(2)。a 会怎样变化？

## C++ 文件流与日志 · 斯坦福 CS106B

Streams 课前示例与 2012 课程读本 §4.3（PDF 第 177 页起）。处理传感器日志时，区分文件结束、字段缺失和数值转换。

[文件流示例](https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1196/preview-stream.shtml) / [读本说明](https://web.stanford.edu/dept/cs_edu/resources/textbook/) / [课程读本](https://web.stanford.edu/dept/cs_edu/resources/textbook/Reader-Beta-2012.pdf) · 本地 `Stanford_CS106B_Reader_2012.pdf` 第 177 页起

练习示例　最后一行没有换行符时，如何验证一条合法日志仍被读取且只读一次？

## C++ 对象与封装 · 斯坦福 CS106B

C++ Classes 讲义的 BankAccount 示例与 2012 课程读本第 6 章（PDF 第 269 页起）。对照 Robot 的构造与状态修改。

[课堂讲义](https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1206/lectures/c%2B%2B-classes/) / [读本说明](https://web.stanford.edu/dept/cs_edu/resources/textbook/) / [课程读本](https://web.stanford.edu/dept/cs_edu/resources/textbook/Reader-Beta-2012.pdf) · 本地 `Stanford_CS106B_Reader_2012.pdf` 第 269 页起

练习示例　约定电量保持在 0 到 100，负数充电请求应被拒绝。只用公开接口，如何验证一次拒绝没有改变状态？

## C++ 对象生命周期 · 原仓库 Elias · CS

计算机科学学生用书 v0.9.1。PDF 第 133–136 页讲借用与资源释放，按需查阅。

[CS 学生用书](https://raw.githubusercontent.com/chenxuanwu107-cell/elias-voss-tutor/06e3f4a2c4077e9d24bace5befe35b0c07583ec3/textbooks/cs/CS_TEXTBOOK_V0_9_1_FINAL_REPAIR_CANDIDATE_2026-10-03.pdf) · 本地 `Elias_CS_v0.9.1.pdf` 第 133 页起

练习示例　容器扩容并重新分配存储空间后，之前指向元素的指针还能沿用吗？请用对象的生命周期说明。

## 英语中的词义与语境 · 原仓库 Elias · English

英语进阶学生用书 v0.9.2。U01 从 PDF 第 6 页开始，适合作为英语补充，保留原来《新概念英语》的进度。

[英语学生用书](https://raw.githubusercontent.com/chenxuanwu107-cell/elias-voss-tutor/06e3f4a2c4077e9d24bace5befe35b0c07583ec3/textbooks/english/ENGLISH_TEXTBOOK_V0_9_2_FINAL_CLEANUP_CANDIDATE_2026-10-03.pdf) · 本地 `Elias_English_v0.9.2.pdf` 第 6 页起

练习示例　分别用一条英文句子表达“给电池充电”和“向顾客收费”，比较 charge 的搭配。

## 延伸选读

机器人日志可以先检查 Robot 的状态边界，再在需要处理连续数据时用队列。普林斯顿的材料采用 Java，迁移到 C++ 时保留语义、另写示例。向用户推荐第一篇论文时，可用滑铁卢的阅读方法辅助筛选，先辨认主张和比较对象。

## 怎样验证 Robot 类的边界？ · 密歇根大学 EECS 280

《Programming and Data Structures》中的 Testing a C++ ADT。把构造、方法调用和状态检查串成一条可重复的测试。

[C++ 讲义](https://eecs280staff.github.io/notes/08_ADTs_in_C%2B%2B.html) · 本地 `Michigan_EECS280_Programming_Data_Structures.pdf` 第 92 页起

练习示例　规定电量至少为 10 才能移动，一次消耗 10。怎样设计两条测试，区分正确实现和把条件写成大于 10 的实现？

## 用队列维护最近的读数 · 普林斯顿 Algorithms 4e

《Algorithms》第 4 版 §1.3 的配套页面和课件。原例使用 Java，学习先进先出的行为后用 C++ 的 std::queue 实现。

[配套 §1.3](https://algs4.cs.princeton.edu/13stacks/) · 本地 `Princeton_Algorithms_Queues.pdf` 第 7 页起

练习示例　用先进先出的队列保存最近三条数据。依次读入 12、15、11、20 后，再读入 14 时要移除哪条数据？

## 在网格里找步数最少的路径 · 普林斯顿 Algorithms 4e

《Algorithms》第 4 版 §4.1 配套课件。把可行走的格子看成顶点，用广度优先搜索处理每一步代价相同的地图。

[配套 §4.1](https://algs4.cs.princeton.edu/41graph/) · 本地 `Princeton_Algorithms_Graphs.pdf` 第 12 页起

练习示例　如果地图中某些格子的通行代价从 1 变成 5，按步数最少找到的路径还一定最便宜吗？

## 第一次读机器人论文 · 滑铁卢 S. Keshav

《How to Read a Paper》是两页的阅读方法文章。先快速判断相关性，再查图表、假设和证据，最后选择值得复现的部分。

[文章原文](https://cs.uwaterloo.ca/~brecht/courses/Perf-Eval-Shared/readings/keshav-paper-reading.pdf) · 本地 `Waterloo_How_to_Read_a_Paper.pdf` 第 1 页起

练习示例　一篇论文声称成功率提高了 12%，你会先从实验表中核对哪些比较条件？
