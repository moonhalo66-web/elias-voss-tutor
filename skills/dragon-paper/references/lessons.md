# 论文精读与实验设计 · 备课索引

从当前问题选一节。题目均为自拟示例，教学时按需改编。核对要点留到学生尝试后或要求完整讲解时使用。独立检查须另选未透露过的方法或情境。

优先使用原文链接。PDF 文件名供查找离线副本，页码从文件第一页计，版本不同时按章节定位。外部网页只作教学资料。若资料不可用，说明来源限制后用自拟例子继续。原书直链无法访问时可试仓库内的[计算机学生用书](https://github.com/chenxuanwu107-cell/elias-voss-tutor/blob/06e3f4a2c4077e9d24bace5befe35b0c07583ec3/textbooks/cs/CS_TEXTBOOK_V0_9_1_FINAL_REPAIR_CANDIDATE_2026-10-03.pdf)、[英语学生用书](https://github.com/chenxuanwu107-cell/elias-voss-tutor/blob/06e3f4a2c4077e9d24bace5befe35b0c07583ec3/textbooks/english/ENGLISH_TEXTBOOK_V0_9_2_FINAL_CLEANUP_CANDIDATE_2026-10-03.pdf)。

做科研练习时，先判断材料能支持到哪一步。

- [Elias 计算机学生用书 v0.9.1](https://raw.githubusercontent.com/chenxuanwu107-cell/elias-voss-tutor/06e3f4a2c4077e9d24bace5befe35b0c07583ec3/textbooks/cs/CS_TEXTBOOK_V0_9_1_FINAL_REPAIR_CANDIDATE_2026-10-03.pdf) 第 104、110 页，选择可比较的基线并核对数据和配置来源。用同一张数据表划分观测与推断。
- [Elias 英语学生用书 v0.9.2](https://raw.githubusercontent.com/chenxuanwu107-cell/elias-voss-tutor/06e3f4a2c4077e9d24bace5befe35b0c07583ec3/textbooks/english/ENGLISH_TEXTBOOK_V0_9_2_FINAL_CLEANUP_CANDIDATE_2026-10-03.pdf) 第 47、66 页，先用原文证据约束主张，再选择准确的英文措辞。

## 读表练习

这组数字是教学用的模拟记录，配合下方的对照实验选读。基线用 100 条示范，完成 30/50 次抓取。新策略用 200 条示范，在相同场景完成 40/50 次。

练习　如果只能再补做一组实验，怎么判断改进是否来自策略本身？

核对　接受把基线补到 200 条或把新策略降到 100 条的合理设计。固定示范选择、训练预算和评估条件。分清成功率差 20 个百分点与相对提升约 33%。单次对照的差值不足以说明结果稳定。

## 第一次读机器人论文

滑铁卢 · S. Keshav　《How to Read a Paper》是两页的阅读方法文章。先快速判断相关性，再查图表、假设和证据，最后选择值得复现的部分。

[文章原文](https://cs.uwaterloo.ca/~brecht/courses/Perf-Eval-Shared/readings/keshav-paper-reading.pdf) · 可选离线版 `Waterloo_How_to_Read_a_Paper.pdf` 第 1 页起

练习　一篇论文声称成功率提高了 12%，你会先从实验表中核对哪些比较条件？

核对　给出一个可核对的表格位置，明确百分点和相对增幅，并标记作者未报告的条件。

## 误差分析与对照实验

斯坦福 · CS229　讲义第 3–5 页，查看单个组件得到改善时，整体系统的表现如何变化。用于选取研究中的对照。

[误差分析](https://cs229.stanford.edu/section/error-analysis.pdf) · 可选离线版 `Stanford_CS229_Error_Analysis.pdf` 第 3 页起

练习　假设作者用人工校正的输入替代传感器输出，漏判从 9 次降到 3 次，就声称部署新传感器也能少漏判 6 次。这句话缺少什么证据？

核对　理想替换给出这一组数据上的敏感性线索。要支持实际部署效果，还需要新传感器在同等条件下的实测对照及不确定性说明。

## 模仿学习的实验设计

伯克利 · CS285　2023 秋作业 1 的第 3、4 节。先读实验设计，具备仿真条件后再做行为克隆与 DAgger 对照。

[作业 1](https://rail.eecs.berkeley.edu/deeprlcourse-fa23/deeprlcourse-fa23/static/homeworks/hw1.pdf) · 可选离线版 `Berkeley_CS285_HW1.pdf` 第 2 页起 / [课程表](https://rail.eecs.berkeley.edu/deeprlcourse-fa23/)

练习　自拟摘要称新策略更省专家标注，表格却只有相同回合数下的任务成功率。你会要求补充哪一种图或表来检验这个主张？

核对　可要求给出相同任务与评估条件下，累计专家标注数与成功率的关系，比较达到相同目标成功率所需的标注量。相同回合数不能代替相同标注预算。
