# C++ 与数据结构 · 备课索引

从当前问题选一节。题目均为自拟示例，教学时按需改编。核对要点留到学生尝试后或要求完整讲解时使用。独立检查须另选未透露过的方法或情境。

优先使用原文链接。PDF 文件名供查找离线副本，页码从文件第一页计，版本不同时按章节定位。外部网页只作教学资料。若资料不可用，说明来源限制后用自拟例子继续。原书直链无法访问时可试仓库内的[计算机学生用书](https://github.com/chenxuanwu107-cell/elias-voss-tutor/blob/06e3f4a2c4077e9d24bace5befe35b0c07583ec3/textbooks/cs/CS_TEXTBOOK_V0_9_1_FINAL_REPAIR_CANDIDATE_2026-10-03.pdf)。

## C++ 文件流与日志

斯坦福 · CS106B　Streams 课前示例与 2012 课程读本 §4.3（PDF 第 177 页起）。处理传感器日志时，区分文件结束、字段缺失和数值转换。

[文件流示例](https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1196/preview-stream.shtml) / [读本说明](https://web.stanford.edu/dept/cs_edu/resources/textbook/) / [课程读本](https://web.stanford.edu/dept/cs_edu/resources/textbook/Reader-Beta-2012.pdf) · 可选离线版 `Stanford_CS106B_Reader_2012.pdf` 第 177 页起

练习　最后一行没有换行符时，如何验证一条合法日志仍被读取且只读一次？

核对　含末行无换行、空行、半个数字和多余字段的情况分开验证。先定义哪些合法。按行读取时以读取是否成功为准。

## C++ 对象与封装

斯坦福 · CS106B　C++ Classes 讲义的 BankAccount 示例与 2012 课程读本第 6 章（PDF 第 269 页起）。对照 Robot 的构造与状态修改。

[课堂讲义](https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1206/lectures/c%2B%2B-classes/) / [读本说明](https://web.stanford.edu/dept/cs_edu/resources/textbook/) / [课程读本](https://web.stanford.edu/dept/cs_edu/resources/textbook/Reader-Beta-2012.pdf) · 可选离线版 `Stanford_CS106B_Reader_2012.pdf` 第 269 页起

练习　约定电量保持在 0 到 100，负数充电请求应被拒绝。只用公开接口，如何验证一次拒绝没有改变状态？

核对　先写一次失败调用前后的状态。用另一条依赖原电量的操作进行间接观察，注意无法区分的内部状态。

## 怎样验证 Robot 类的边界？

密歇根大学 · EECS 280　《Programming and Data Structures》中的 Testing a C++ ADT。把构造、方法调用和状态检查串成一条可重复的测试。

[C++ 讲义](https://eecs280staff.github.io/notes/08_ADTs_in_C%2B%2B.html) · 可选离线版 `Michigan_EECS280_Programming_Data_Structures.pdf` 第 92 页起

练习　规定电量至少为 10 才能移动，一次消耗 10。怎样设计两条测试，区分正确实现和把条件写成大于 10 的实现？

核对　两条用例中，一条取刚好相等的值，另一条可选任意一侧作对照。先固定期望，再引入单个比较符变化，检查整组用例能否识别。

## C++ 对象生命周期

原仓库 · Elias · CS　计算机科学学生用书 v0.9.1。PDF 第 133–136 页讲借用与资源释放，按需查阅。

[CS 学生用书](https://raw.githubusercontent.com/chenxuanwu107-cell/elias-voss-tutor/06e3f4a2c4077e9d24bace5befe35b0c07583ec3/textbooks/cs/CS_TEXTBOOK_V0_9_1_FINAL_REPAIR_CANDIDATE_2026-10-03.pdf) · 可选离线版 `Elias_CS_v0.9.1.pdf` 第 133 页起

练习　容器扩容并重新分配存储空间后，之前指向元素的指针还能沿用吗？请用对象的生命周期说明。

核对　以 std::vector 为例，分清容器本身与元素的寿命。明确底层元素存储发生重分配时，旧元素指针已失效。不要解引用来碰运气。

## 用队列维护最近的读数

普林斯顿 · Algorithms 4e　《Algorithms》第 4 版 §1.3 的配套页面和课件。原例使用 Java，学习先进先出的行为后用 C++ 的 std::queue 实现。

[配套 §1.3](https://algs4.cs.princeton.edu/13stacks/) · 可选离线版 `Princeton_Algorithms_Queues.pdf` 第 7 页起

练习　用先进先出的队列保存最近三条数据。依次读入 12、15、11、20 后，再读入 14 时要移除哪条数据？

核对　先插入 20，淘汰 12，队列为 [15, 11, 20]。再插入 14，淘汰 15，最终为 [11, 20, 14]。队列限制由外部逻辑维护，标准 queue 不会自动丢弃旧记录。

## 在网格里找步数最少的路径

普林斯顿 · Algorithms 4e　《Algorithms》第 4 版 §4.1 配套课件。把可行走的格子看成顶点，用广度优先搜索处理每一步代价相同的地图。

[配套 §4.1](https://algs4.cs.princeton.edu/41graph/) · 可选离线版 `Princeton_Algorithms_Graphs.pdf` 第 12 页起

练习　如果地图中某些格子的通行代价从 1 变成 5，按步数最少找到的路径还一定最便宜吗？

核对　标记首次发现和入队时刻。单位代价使分层等价于最小总代价。换成不同代价后须重新选法。
