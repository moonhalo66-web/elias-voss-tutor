# 白龙娘 · 七个学科辅导 Skill

这是本 Fork 新增的中文教学扩展，借鉴 [Elias Voss Tutor](https://github.com/chenxuanwu107-cell/elias-voss-tutor) 的教学方法。每个学科都能单独使用，按学习目标选择即可。

| 学科 | Skill | 可以这样开课 |
| --- | --- | --- |
| 数学与概率 | [dragon-math](dragon-math/SKILL.md) | 给我一道新的条件概率题，先让我独立做。 |
| C++ 与数据结构 | [dragon-cpp](dragon-cpp/SKILL.md) | 用一段机器人日志带我练文件读取的边界测试。 |
| Python 与 NumPy | [dragon-python](dragon-python/SKILL.md) | 用一个小矩阵讲清楚按行求均值时保留维度有什么用。 |
| 机器学习与 PyTorch | [dragon-ml](dragon-ml/SKILL.md) | 模型一次也没报警，怎么评估精确率和召回率？ |
| 机器人与控制 | [dragon-robotics](dragon-robotics/SKILL.md) | 用差速小车仿真，看左右轮速怎么影响转弯。 |
| 英语听说与表达 | [dragon-english](dragon-english/SKILL.md) | 给我一个短场景，等我用英语复述后再纠错。 |
| 论文精读与实验设计 | [dragon-paper](dragon-paper/SKILL.md) | 陪我看这张实验表，判断作者的结论有多少证据支持。 |

## 在 Codex 中使用

把需要的 `dragon-*` 文件夹完整复制到个人技能目录，例如 `~/.codex/skills/`，保留子目录结构。若已有同名技能，先比较版本。新会话中可以直接输入 `$dragon-ml` 加上学习目标。续课时若没有历史记录，可贴上次的代码或答案。

每个目录的 `SKILL.md` 定义教学方法，`references/lessons.md` 收录选读、练习和核对要点。想独立练习时，先尝试再看核对部分。数学、C++、机器学习和机器人还提供可选的验算程序，使用方法见相应的 `SKILL.md`。

## 教材

原项目的学生用书可在 [textbooks](../textbooks/) 中找到。其他课程与教材通过各科索引中的原文链接访问，PDF 文件名与页码供手头有对应版本的读者定位。自拟题目用于练习，不代表学校原题。原项目的许可说明见 [LICENSE](../LICENSE)。
