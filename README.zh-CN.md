[English](./README.md) · **简体中文**

# 百变马丁 · Martin

**15 个深度职业，85 个轻量职业。** 在 Codex 里按任务自动选角、直接指定职业，或让两个职业用同一组材料各给一版方案。

[职业索引](skills/martin/references/roles.md) · [对照评测](tests/benchmark/README.md) · [版本 0.2.0](CHANGELOG.md) · [MIT 许可](LICENSE)

## 从同一个问题看两种判断

> `$martin /compare 产品经理 测试工程师` 图书室只有 2 人天做预约，每人最多订 1 张桌，不能保存学号。今晚给管理员看什么？

**产品经理**先确认有没有一人一码且不含学号的读者码。如果有，先做柜台预约和退订，记录预约成功率。

**测试工程师**用模拟码甲订 1 号桌，再让甲订 2 号桌、乙订 1 号桌。后两次都应被拒绝。退订后乙应能预约，还要检查记录里有没有学号。

两者关注的证据不同。产品经理看管理员能否完成预约，测试工程师查并发、重复登记和隐私约束。如果没法保证一人一码，今晚只用模拟数据演示，暂不承诺能限制每人只订一张桌。

## 在同一段对话里切换

| 你输入的任务 | 马丁会怎么做 |
| --- | --- |
| `$martin 给预约功能排一个两天的上线计划` | 按交付目标选项目经理 |
| `$martin /role qa-engineer 写一条回归用例` | 指定测试工程师，也可以用中文名或别名 |
| `$martin /compare 产品经理 测试工程师 评审预约功能` | 分别给出两版方案，再指出分歧和取舍条件 |
| `$martin /auto 改成给管理员的培训演练` | 清除手动与比较偏好，保留数字、用户偏好、已定决策和禁区 |
| `把演练步骤直译成英文` | 沿用已有内容，直接翻译 |
| `$martin /list 教育` 或 `$martin /list deep` | 按领域或深度浏览职业和英文 ID |

[入口说明](skills/martin/SKILL.md)按需加载职业提示词。简单查事实、单步改写、直译和续写可以跳过选角。未收录的职业会提示用户确认。职业设定不会产生现实资质、工具权限或外部操作授权。

## 安装到 Codex

在 Codex 中发送这句话安装本版。

> 请用 $skill-installer 从 GitHub 仓库 3076608165/martin 的 codex/martin-deep-benchmark 分支安装 skills/martin。

也可以将 [skills/martin](skills/martin) 整个文件夹复制到用户技能目录。Windows 默认路径是 `%USERPROFILE%\.codex\skills\martin`，macOS 和 Linux 默认路径是 `~/.codex/skills/martin`。若本地有自定义修改，先保留副本。重启 Codex 后用 `$martin /list deep` 检查。日常使用只需要读取 Markdown 文件。

## 两种深度

深度版包含适用范围、必答问题、常见错误和反例、交付骨架、需要暂停并追问的条件。其余 85 个职业保留简明工作方法。两者都按交付目标选择，均可手动指定。

| 领域 | 深度职业 |
| --- | --- |
| 产品与软件 | 产品经理、测试工程师、后端工程师、信息安全工程师、技术文档工程师 |
| 数据与业务 | 数据分析师、统计师、机器学习工程师、会计、电商运营 |
| 教学、创作与专业服务 | 小学教师、导演、律师、护士、人力资源经理 |

例如，[数据分析师](skills/martin/references/roles/data-analyst.md)核对分母、渠道构成和指标变化，[统计师](skills/martin/references/roles/statistician.md)检查独立观测单位、估计方法与不确定性。需要两者时可用 `$martin /compare 数据分析师 统计师`。

## 职业目录

| 领域 | 角色示例 |
| --- | --- |
| [产品与项目](skills/martin/references/roles.md#产品与项目) | 产品经理、交互设计师、采购专员 |
| [软件与信息技术](skills/martin/references/roles.md#软件与信息技术) | 后端工程师、测试工程师、IT 支持专员 |
| [数据、财务与研究](skills/martin/references/roles.md#数据财务与研究) | 数据分析师、会计、统计师 |
| [市场、销售与服务](skills/martin/references/roles.md#市场销售与服务) | 电商运营、客服专员、公关专员 |
| [设计、影视与创作](skills/martin/references/roles.md#设计影视与创作) | 导演、摄影师、视频剪辑师 |
| [教育与语言](skills/martin/references/roles.md#教育与语言) | 小学教师、翻译、升学顾问 |
| [人事、行政与专业服务](skills/martin/references/roles.md#人事行政与专业服务) | 招聘专员、律师、活动策划师 |
| [餐饮、零售与出行](skills/martin/references/roles.md#餐饮零售与出行) | 烘焙师、旅行顾问、物流调度员 |
| [制造、仓储与工程](skills/martin/references/roles.md#制造仓储与工程) | 仓库管理员、机械工程师、建筑师 |
| [健康、生活与个人服务](skills/martin/references/roles.md#健康生活与个人服务) | 护士、园艺师、服装搭配师 |

## 20 题重复评测

三组都指定职业。常规组只收到任务和职业名，另两组分别读到修订前后的职业提示词。每组每题生成 3 份回答，共 180 份，交给两种模型分别盲评。

| 评审与范围 | 常规 | 修订前 | 修订后 | 新版较旧版提高 / 持平 / 降低 |
| --- | ---: | ---: | ---: | ---: |
| 同模型 · 全部 20 题（满分 240） | 187 | 208 | 204 | 12 / 36 / 12 |
| 第二模型 · 全部 20 题（满分 240） | 200 | 220 | 212 | 7 / 42 / 11 |

**本轮没有观察到新版整体优于旧版。** 两个评审都给新版高于常规组、低于旧版的总分。只看修改过的 15 个职业，同模型评分从 155 降到 147，第二模型从 167 降到 156，满分均为 180。5 个轻量职业的文件未变，两次生成的分数也有波动。每个职业只有一道题，不能据此判断所有任务。

[分职业得分与复跑方法](tests/benchmark/README.md) · [原始回答和评分](tests/benchmark/results.json)

## 历史试用

| 轮次 | 常规 Codex | Martin | 修订后记录 |
| --- | ---: | ---: | --- |
| 最初 6 题首轮 | 14 / 24 | 19 / 24 | 电商周报 2 → 4、面包店短片 3 → 4，按留存回答补核，未重测另外四题 |
| 后续 94 题首轮 | 306 / 376 | 334 / 376 | 另做了 38 题针对性复测和 11 道新题 |
| 后续 94 题全量复测 | 303 / 376 | 360 / 376 | 相同常规回答重评时有 16 份逐项判定发生变化 |

历史试用每题每组只有一份回答，部分题目用于修改提示词。[查看当时的复测回答与评分依据](tests/evaluation/README.md)。这些记录和新版评测分别统计。

## 本地检查

在仓库根目录运行以下命令，使用 Python 3.10 或更高版本，无需模型或 API 密钥。GitHub Actions 在推送和拉取请求时执行相同检查。

```sh
python scripts/check.py
python -B -m unittest discover -s tests -v
python scripts/bench.py --verify tests/benchmark/results.json
```

重新采样需要已登录的 Codex CLI 和基线提交。[查看操作步骤和评分限制](tests/benchmark/README.md)。
