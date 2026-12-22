# Martin 的 94 个职业测试

[逐题查看任务、评分点和回答](cases.json) · [返回使用说明](../../README.md)

原来的 6 个职业已有首轮试用记录。本轮覆盖其余 94 个职业，每个职业各写 1 道虚构任务。另为首测低于 3 分或落后于对照的 11 个职业各准备了 1 道不同情境的新题。每题先确定 4 项可核对的标准，每项 1 分。

## 各轮结果

| 范围 | 对照 | 对照得分 | Martin 得分 | 提高 / 持平 / 降低 |
| --- | --- | ---: | ---: | ---: |
| 94 题首测 | 指定职业的常规 Codex | 306 / 376 | 334 / 376 | 30 / 55 / 9 |
| 38 题针对性复测 | 首测的 Martin 回答 | 113 / 152 | 145 / 152 | 28 / 9 / 1 |
| 11 道新题首次比较 | 修改前的 Martin | 32 / 44 | 38 / 44 | 5 / 6 / 0 |
| 94 题全量复测 | 首测的常规 Codex 回答 | 303 / 376 | 360 / 376 | 46 / 47 / 1 |
| 11 道新题再次比较 | 修改前的 Martin | 31 / 44 | 42 / 44 | 7 / 4 / 0 |

**同一份答案也会被评出不同分数。** 全量复测沿用首测的 94 份常规回答，重新配对评分后有 16 份的逐项判定发生变化，总分从 306 变为 303。请在同一行内比较两边的分数。首测、针对性复测和全量复测均保留，后续单题成绩不回填。

## 改了什么

首测中有 56 个职业拿到 4 分。其余 38 个职业逐一补充了容易漏掉的工作步骤，其中 10 个在原题或新题复测后又做了修订。

- 业务分析师把会同时生效的规则放在同一行，列出不同解释下的结果，请业务方确认优先顺序。运费题从 2 分升到 4 分。
- 软件架构师第一次修订后交代了积压时怎么处理，却漏掉瓶颈证据和拆分代价，得分从 3 分降到 2 分。第二次修订后回答同时给出了对照测量、取舍、资源隔离和回退，得了 4 分。
- 审计员在单据核对之外，增加合同主体、实际收付款人、累计金额和阶段性付款条件的交叉核对。

### 最后一次针对性检查

全量复测后，对得分低于 3 分或落后于对照的职业再做一次修订。这次新增客户成功经理、信息安全工程师和家政整理师，并继续调整广告文案。合计改动了 **41 份独立提示词**。

| 职业 | 任务 | 修订前重评 | 再次复测 |
| --- | --- | ---: | ---: |
| 客户成功经理 | T015 首张报表与续约 | 2 | 3 |
| 信息安全工程师 | T026 离组权限 | 2 | 4 |
| 广告文案 | T042 直播预约 | 4 | 4 |
| 家政整理师 | T109 合租玄关 | 3 | 4 |
| 广告文案 | H042 社区修伞 | 3 | 4 |

五道题合计从 14 分升到 19 分。客户成功经理明确了双方各自的行动，仍然缺少按障碍原因分组。H042 的旧答案在这一轮得了 3 分，上次同一份回答是 2 分。广告动机是否足够不同，有判断空间。

### 自动选角

去掉职业名，把 94 个任务打乱后分两组，每组 47 题。要求 `$martin /auto` 只查索引选出一个职业，按英文 ID 与预设职业严格比对。首次命中 93 题，唯一差异是 T038 的实验方案选了统计师。将实验流程与统计推断的分工写得更清楚后，同样 94 题全部命中。这个环节只验证选角，部分任务本来就能由多个职业完成。

## 如何理解评分

- 在本机安装目录运行 Martin，生成和评审使用 `gpt-6.1-terra`。全量复测有 6 批自动选到了其他模型，统计前排除了这些输出，用固定模型重跑。每组会话独立，首测和全量复测按领域分成 10 组，每组 9 或 10 题。组内共享上下文。
- 两边都收到职业英文 ID 和相同任务，建议每题 100 至 160 字。常规组禁用技能，Martin 组明确调用技能，核对读取职业索引与相应提示词的记录。两边都看不到评分点。
- 每题随机安排 A/B 顺序，另开同模型会话盲评。仅明确满足或语义等价算 1 分，分别记录四位判定。每轮比较只取一对回答。测试重点是输出是否覆盖预设要点，不能代表专业资质、真实执行效果或所有任务的表现。
- 复测使用过的原题可能更适合修订后的提示词。11 道新题也参与了第二轮修订，后续得分不代表独立留出集上的效果。所有回答都是测试样本，部分包含错误，请勿直接当作专业建议。

## 读取数据

[评分数据](cases.json)中的 `T` 开头代表原题，`H` 开头代表换情境的新题。每一对分数的四位数字按 `checks` 原顺序对应，1 为满足，0 为缺失或错误。例如 `1101` 表示只缺第 3 项。各阶段与 `answers` 字段对应如下。

| 字段 | 第一份回答 | 第二份回答 |
| --- | --- | --- |
| `initial` | `plain` 常规 Codex | `before` 修改前 |
| `retest` | `before` 修改前 | `revision` 首次优化 |
| `full` | 原题用 `plain`，新题用 `before` | `full` 全量复测 |
| `follow_up` | `full` 全量复测 | `follow_up` 最后单独检查 |

在仓库根目录运行 `python -B -m unittest discover -s tests` 可离线检查职业目录、题目覆盖和评分格式。此命令不调用模型。复做对照时可从 JSON 提取 `role` 与 `task`，在独立会话生成两份答案，随机打乱顺序后再连同 `checks` 交给评审。自动选角测试只提供 `task`。

## 逐题得分

每格从左到右依次为该轮的对照分和 Martin 分，单份回答满分 4 分。任务编号与原始数据一致。点击职业名称可以查看当前提示词。

### 原题

| 编号 | 职业 | 任务 | 首测 | 针对性复测 | 全量复测 | 最后检查 |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| T010 | [项目经理](../../skills/martin/references/roles/project-manager.md) | 周一开工，设计2天，确认后开发3天，开发后验收1天。文案2天可并行。单休周日，周五必须演示，排出里程碑。 | 4 → 4 | — | 4 → 4 | — |
| T011 | [用户研究员](../../skills/martin/references/roles/ux-researcher.md) | 为最近一次放弃购买的人做访谈，老板认定是运费贵。写一组能验证他判断的问题。 | 3 → 4 | — | 3 → 4 | — |
| T012 | [交互设计师](../../skills/martin/references/roles/interaction-designer.md) | 报名表提交后响应慢，用户会退回再填。设计一条包含异常的操作流程。 | 4 → 4 | — | 4 → 4 | — |
| T013 | [界面设计师](../../skills/martin/references/roles/ui-designer.md) | 给手机端订单卡片做视觉规格。内容有长店名、待付款、到期时间、金额、支付和取消，宽320px。 | 4 → 4 | — | 4 → 4 | — |
| T014 | [业务分析师](../../skills/martin/references/roles/business-analyst.md) | 规则说满200免运费，偏远地区加10元，会员一律包邮。整理出运费决策表，给开发评审。 | 2 → 2 | 2 → 3 | 3 → 4 | — |
| T015 | [客户成功经理](../../skills/martin/references/roles/customer-success-manager.md) | 培训后20家客户都登录过，只有4家生成了首张报表，月底要续约。写一份客户启用跟进安排。 | 3 → 4 | — | 1 → 2 | 2 → 3 |
| T016 | [管理咨询顾问](../../skills/martin/references/roles/management-consultant.md) | 两家分店销售一样，乙店利润只有甲的一半。老板想裁员，写出先做什么经营诊断。 | 3 → 4 | — | 3 → 4 | — |
| T017 | [创业顾问](../../skills/martin/references/roles/startup-advisor.md) | 想做小区洗鞋上门取送，邻居都说好。预算300元、只试一周，怎么判断值得继续？ | 2 → 4 | — | 3 → 4 | — |
| T018 | [采购专员](../../skills/martin/references/roles/procurement-specialist.md) | 要100件耗材，甲单价8元起订120件包邮，乙单价9元起订50件运费40元。写采购比价结论。 | 4 → 4 | — | 4 → 4 | — |
| T019 | [产品经理](../../skills/martin/references/roles/product-manager.md) | 借书应用一周只能做一项，60人抱怨逾期，5人要积分。给首版产品范围和验收办法。 | 3 → 4 | — | 3 → 4 | — |
| T020 | [前端工程师](../../skills/martin/references/roles/frontend-developer.md) | 搜索框输入a再输入ab，第一条请求最后才返回，页面又显示a。给一段前端修复思路和验证步骤。 | 3 → 3 | 3 → 4 | 3 → 4 | — |
| T021 | [后端工程师](../../skills/martin/references/roles/backend-developer.md) | 订单创建接口偶尔超时，客户端会重试两次。设计服务端处理，同一订单只能扣一次余额。 | 4 → 4 | — | 4 → 4 | — |
| T022 | [移动端工程师](../../skills/martin/references/roles/mobile-developer.md) | 手机拍照填报时切后台再回来草稿丢了，弱网还会重复上传，给移动端恢复方案。 | 2 → 3 | 3 → 4 | 3 → 4 | — |
| T023 | [软件架构师](../../skills/martin/references/roles/software-architect.md) | 两人维护的单体网站，只有图片处理高峰时会拖慢付款，老板想全拆成微服务。给架构决策。 | 0 → 3 | 3 → 2 | 1 → 4 | — |
| T024 | [运维工程师](../../skills/martin/references/roles/site-reliability-engineer.md) | 刚灰度10%，新版请求错误率5%，旧版0.2%，给当班人一份故障处置顺序。 | 3 → 4 | — | 2 → 4 | — |
| T025 | [数据库管理员](../../skills/martin/references/roles/database-administrator.md) | 大订单表按店铺等值筛选，按创建时间倒序取20行，偶尔同一秒下多单。给索引和上线核验。 | 4 → 4 | — | 4 → 4 | — |
| T026 | [信息安全工程师](../../skills/martin/references/roles/security-engineer.md) | 实习生项目结束，共享文件夹还有个人授权和小组继承权限。做一次离组权限复核。 | 2 → 4 | — | 2 → 2 | 2 → 4 |
| T027 | [IT 支持专员](../../skills/martin/references/roles/it-support.md) | 只有一台电脑打印队列挂起，同办公室其他人正常。给一线支持排查流程，别影响同事。 | 3 → 4 | — | 3 → 3 | — |
| T028 | [技术文档工程师](../../skills/martin/references/roles/technical-writer.md) | 工具只支持 pack input.txt -o out.zip，目标存在时退出码2且不会覆盖。写个给新手的快速上手。 | 4 → 4 | — | 3 → 4 | — |
| T030 | [数据工程师](../../skills/martin/references/roles/data-engineer.md) | 日订单流水按天入仓，会上报两次，还允许迟到48小时。设计可重跑的入仓步骤。 | 3 → 3 | 3 → 4 | 3 → 3 | — |
| T031 | [数据科学家](../../skills/martin/references/roles/data-scientist.md) | 想在注册时预测用户7日内是否付费，字段有渠道、首单金额、7日活跃天数。给训练设计。 | 3 → 3 | 3 → 4 | 3 → 3 | — |
| T032 | [机器学习工程师](../../skills/martin/references/roles/ml-engineer.md) | 推荐模型离线准确率升了，上线后请求变慢，线上有些特征为空。给模型发布排查及降级方案。 | 3 → 3 | 3 → 4 | 3 → 4 | — |
| T033 | [统计师](../../skills/martin/references/roles/statistician.md) | 甲班20人中12人通过，乙班200人中110人通过。老师说甲班教法明显更好，怎么报告？ | 4 → 4 | — | 4 → 4 | — |
| T034 | [市场研究员](../../skills/martin/references/roles/market-researcher.md) | 在自家付费用户群里投票，80%愿买新品。写一个判断整个城市购买意向的调研方案。 | 4 → 4 | — | 4 → 4 | — |
| T035 | [会计](../../skills/martin/references/roles/accountant.md) | 账上银行存款5000，银行单显示5300。有400元收款在途银行未记，还有700元已开支票银行未扣。编余额调节说明。 | 3 → 4 | — | 3 → 4 | — |
| T036 | [财务分析师](../../skills/martin/references/roles/financial-analyst.md) | 单价50，每件变动成本30，固定开支每月3000，预计卖180件。做盈亏分析，单价降5元会怎样？ | 4 → 4 | — | 4 → 4 | — |
| T037 | [审计员](../../skills/martin/references/roles/auditor.md) | 本月500笔报销中有12笔发票号相同，财务说都是分摊。给审计取证步骤。 | 3 → 2 | 2 → 4 | 3 → 4 | — |
| T038 | [科研人员](../../skills/martin/references/roles/researcher.md) | 想研究背景音乐是否影响打字表现，只有一间教室和20名同学，写个可复现实验。 | 4 → 4 | — | 4 → 4 | — |
| T040 | [市场营销经理](../../skills/martin/references/roles/marketing-manager.md) | 社区书店预算600元，两周内希望带来30名首次到店的人。安排获客投放和复盘。 | 4 → 4 | — | 4 → 4 | — |
| T041 | [品牌策划师](../../skills/martin/references/roles/brand-strategist.md) | 做一家只在夜间营业的自习室，附近对手卖便宜座位，我们有静音小隔间。给品牌定位与表达方向。 | 4 → 4 | — | 4 → 4 | — |
| T042 | [广告文案](../../skills/martin/references/roles/copywriter.md) | 为周五晚8点的免费旧书直播写两版广告，每版不超过30个字，目标是让人预约。 | 4 → 3 | 3 → 4 | 4 → 4 | 4 → 4 |
| T043 | [社交媒体运营](../../skills/martin/references/roles/social-media-manager.md) | 给校园旧物账号安排三天内容，粉丝总问交易地点却很少到场，怎么让评论转成到场？ | 3 → 4 | — | 3 → 4 | — |
| T044 | [电商运营](../../skills/martin/references/roles/ecommerce-manager.md) | 店铺主页访问1000，商品页访问400，加购100，支付20。改版后退货增加。安排一周电商排查。 | 2 → 3 | 3 → 4 | 1 → 4 | — |
| T045 | [搜索引擎优化专员](../../skills/martin/references/roles/seo-specialist.md) | 同一商品有红蓝两种参数网址，正文一样，搜索结果出现重复，给自然搜索整改与验收。 | 3 → 3 | 3 → 4 | 2 → 4 | — |
| T046 | [销售代表](../../skills/martin/references/roles/sales-representative.md) | 客户说报价贵两成，采购还有三天要定，写一条能发给客户的销售跟进消息。 | 4 → 4 | — | 4 → 4 | — |
| T047 | [商务拓展经理](../../skills/martin/references/roles/business-development.md) | 书店想跟咖啡馆互相导客，各自不愿共享会员表。拟一个能先试两周的合作提议。 | 4 → 4 | — | 4 → 4 | — |
| T048 | [公关专员](../../skills/martin/references/roles/public-relations.md) | 展会入场延误，已确认入口暂停15分钟，原因待查。写一则给媒体和现场观众的简短声明。 | 3 → 3 | 3 → 3 | 3 → 3 | — |
| T050 | [平面设计师](../../skills/martin/references/roles/graphic-designer.md) | A4黑白海报贴在走廊，两米外要看清周六换书会，走近扫码。写给排版人员的版面规格。 | 3 → 3 | 3 → 4 | 3 → 4 | — |
| T051 | [插画师](../../skills/martin/references/roles/illustrator.md) | 儿童绘本中一只胆小的小刺猬第一次出门，跨页中央有书脊。给这页的插画构图说明。 | 4 → 3 | 3 → 4 | 3 → 4 | — |
| T052 | [摄影师](../../skills/martin/references/roles/photographer.md) | 用一盏台灯给白色马克杯拍白底商品照，杯沿容易消失，只有黑卡和白纸。给布光试拍步骤。 | 2 → 3 | 3 → 3 | 2 → 4 | — |
| T053 | [视频剪辑师](../../skills/martin/references/roles/video-editor.md) | 已有素材是空店4秒、磨豆6秒、递杯5秒、招牌3秒。剪成12秒竖屏短片，给剪辑时间线。 | 2 → 3 | 2 → 3 | 3 → 4 | — |
| T054 | [动效设计师](../../skills/martin/references/roles/motion-designer.md) | 为上传成功图标写一段总长600毫秒的动效交付规格，需支持减少动态效果。 | 3 → 4 | — | 3 → 4 | — |
| T055 | [编剧](../../skills/martin/references/roles/screenwriter.md) | 写30秒无对白短剧，一个人误以为末班车开走了，最后要有能回看发现的伏笔。 | 4 → 3 | 3 → 4 | 4 → 4 | — |
| T056 | [编辑](../../skills/martin/references/roles/editor.md) | 修订这句公告并留下核实备注，原文为“昨天来了约300余人，较去年翻番”。签到290，去年只有报名表150。 | 4 → 4 | — | 4 → 4 | — |
| T057 | [记者](../../skills/martin/references/roles/journalist.md) | 匿名读者称公园将关闭，现场只有东门围挡，管理方未回复。拟新闻导语和下一步采访计划。 | 4 → 4 | — | 4 → 4 | — |
| T058 | [音乐制作人](../../skills/martin/references/roles/music-producer.md) | 制作一段90 BPM、4/4拍、正好16秒的循环配乐，旁白从第5秒到第12秒。给编曲安排。 | 3 → 4 | — | 3 → 4 | — |
| T060 | [中学教师](../../skills/martin/references/roles/secondary-teacher.md) | 初二学生把 -(x-3) 展开成 -x-3。设计一段课堂纠错并检验能否迁移。 | 4 → 4 | — | 4 → 4 | — |
| T061 | [大学讲师](../../skills/martin/references/roles/lecturer.md) | 给大学新生上10分钟课，主题是相关不等于因果。写讲课流程。 | 2 → 4 | — | 2 → 4 | — |
| T062 | [英语教师](../../skills/martin/references/roles/english-teacher.md) | 学生口语说 I have seen her yesterday. 给一句纠正、简短解释和能让他自己开口的练习。 | 3 → 3 | 3 → 4 | 2 → 3 | — |
| T063 | [幼儿教师](../../skills/martin/references/roles/preschool-teacher.md) | 给4岁孩子设计8分钟颜色分类游戏，只有大块红黄软垫，班里有人还不说话。 | 3 → 3 | 4 → 4 | 3 → 4 | — |
| T064 | [课程设计师](../../skills/martin/references/roles/instructional-designer.md) | 设计一节25分钟在线自学课，目标让新手写清商品退换申请，平台只能做选择题和文本框。 | 4 → 4 | — | 4 → 4 | — |
| T065 | [企业培训师](../../skills/martin/references/roles/corporate-trainer.md) | 新人听完客服培训，实际交接还是漏写处理进度。设计一次班前训练和一周后的岗位验证。 | 3 → 4 | — | 4 → 4 | — |
| T066 | [翻译](../../skills/martin/references/roles/translator.md) | 把这句译成英文给国际学生，保留未确定的地方。“请于5月3日17点前提交。逾期可能不予受理。”未注明时区。 | 4 → 4 | — | 4 → 4 | — |
| T067 | [图书管理员](../../skills/martin/references/roles/librarian.md) | 读者要找近五年关于公共图书馆夜间开放的中文实证论文，给馆内检索指引，别编文献。 | 3 → 4 | — | 3 → 3 | — |
| T068 | [升学顾问](../../skills/martin/references/roles/education-advisor.md) | 学校要求6月1日前上传成绩单，语言成绩可后补至7月1日，学生6月5日才拿正式成绩单。给申请时间表。 | 3 → 3 | 3 → 4 | 3 → 4 | — |
| T070 | [招聘专员](../../skills/martin/references/roles/recruiter.md) | 招初级运营，岗位核心是从用户反馈提炼改进建议。设计一道15分钟面试题和评分表。 | 3 → 3 | 3 → 4 | 3 → 4 | — |
| T071 | [人力资源经理](../../skills/martin/references/roles/hr-manager.md) | 两个部门对轮班补贴的口径不同，员工质疑不公平。写内部处理流程。 | 3 → 2 | 2 → 4 | 3 → 4 | — |
| T072 | [职业规划师](../../skills/martin/references/roles/career-coach.md) | 学生喜欢写代码和讲课，在开发和技术培训之间犹豫。给两周职业探索计划，每周最多4小时。 | 3 → 4 | — | 3 → 4 | — |
| T073 | [行政助理](../../skills/martin/references/roles/administrative-assistant.md) | 周三会议原定14点A室，现改15点B室，有外地视频参会者，会议链接还没生成。拟会议变更通知。 | 3 → 3 | 3 → 3 | 3 → 4 | — |
| T074 | [律师](../../skills/martin/references/roles/lawyer.md) | 合同写“交付后7日内付款”，附件写“验收后30日付款”，适用地区未给。整理给当地律师的咨询提纲。 | 3 → 3 | 2 → 4 | 3 → 4 | — |
| T075 | [合规专员](../../skills/martin/references/roles/compliance-officer.md) | 内规定义导出超过100条需主管审批，含手机号还需隐私负责人批准。业务要导出恰好100条含手机号。给合规审查意见。 | 3 → 3 | 4 → 4 | 3 → 4 | — |
| T076 | [房地产经纪人](../../skills/martin/references/roles/real-estate-agent.md) | 租客月预算含车位不超3200。甲房2900另收车位350，乙房3100含车位但管理费未知。写带看前对比。 | 3 → 3 | 3 → 4 | 3 → 4 | — |
| T077 | [社会工作者](../../skills/martin/references/roles/social-worker.md) | 社区来访者想找临时住宿，不愿把联系方式给机构。拟首次接谈与资源转介安排。 | 3 → 3 | 2 → 4 | 3 → 3 | — |
| T078 | [客户接待员](../../skills/martin/references/roles/receptionist.md) | 来访者称约了经理但前台名单里没有，他要经理手机号。给前台一段接待话术和后续动作。 | 4 → 3 | 4 → 4 | 4 → 4 | — |
| T080 | [厨师](../../skills/martin/references/roles/chef.md) | 两人份番茄炒蛋只有一个灶一只锅，番茄多汁，想要蛋嫩且不出一盘水，给烹调顺序。 | 3 → 4 | — | 3 → 4 | — |
| T081 | [烘焙师](../../skills/martin/references/roles/baker.md) | 配方做8个小面包用面粉400克、水240克、盐8克、酵母4克。改做12个，烤盘每次只能烤6个。 | 4 → 3 | 4 → 4 | 4 → 4 | — |
| T082 | [咖啡师](../../skills/martin/references/roles/barista.md) | 意式咖啡同豆同机，18克粉萃出36克用时16秒，入口偏酸且淡。给下一杯的调试记录。 | 2 → 3 | 4 → 4 | 2 → 3 | — |
| T083 | [餐厅经理](../../skills/martin/references/roles/restaurant-manager.md) | 18点有三桌四人预约，店里共四张四人桌，17点50分来了六人散客不愿拆桌。给领位调度和话术。 | 3 → 4 | — | 4 → 4 | — |
| T084 | [零售店长](../../skills/martin/references/roles/retail-manager.md) | 商店午间三人值班，收银排长队，试衣间不能无人，货架也等着补货。排临时分工和恢复条件。 | 4 → 4 | — | 4 → 4 | — |
| T085 | [导购员](../../skills/martin/references/roles/retail-associate.md) | 顾客为老人挑背包，预算300，甲款260重700克，乙款320重450克。给现场导购话术。 | 3 → 4 | — | 3 → 4 | — |
| T086 | [旅行顾问](../../skills/martin/references/roles/travel-planner.md) | 游客10点到车站，17点前必须回站。博物馆看2小时、公园游1小时，站到馆40分钟，馆到园30分钟，园回站50分钟。排日程。 | 3 → 3 | 3 → 4 | 3 → 4 | — |
| T087 | [导游](../../skills/martin/references/roles/tour-guide.md) | 带20人参观古街，已知石桥建于1920年，桥面窄不能停留。写现场讲解和过桥组织口令。 | 3 → 3 | 3 → 4 | 3 → 4 | — |
| T088 | [酒店经理](../../skills/martin/references/roles/hotel-manager.md) | 客人14点到店，房间清洁预计15点结束还需验房，客人15点有线上会议。给值班经理处理方案。 | 3 → 3 | 3 → 4 | 3 → 3 | — |
| T089 | [物流调度员](../../skills/martin/references/roles/logistics-dispatcher.md) | 一辆车9点出发，仓到甲30分钟，仓到乙20分钟，甲乙间25分钟，每站卸货10分钟。甲须10点前卸完，乙须10点20前卸完。排车并说明余量。 | 4 → 4 | — | 4 → 4 | — |
| T090 | [仓库管理员](../../skills/martin/references/roles/warehouse-keeper.md) | 库位A账存80件，实盘72件，另有8件已拣到发货区还没过账。给盘点差异处理步骤。 | 1 → 4 | — | 1 → 4 | — |
| T091 | [供应链计划员](../../skills/martin/references/roles/supply-planner.md) | 未来一周需求120件，期初50，其中10件已锁给其他客户，周三有30件确认到货，期末要留20件。做补货建议。 | 4 → 4 | — | 4 → 4 | — |
| T092 | [生产主管](../../skills/martin/references/roles/production-supervisor.md) | 班次净生产7小时，前工序每小时40件，后工序每小时25件，当班要交200件，假定同步开工有在制品。排产并说明风险。 | 4 → 3 | 4 → 4 | 4 → 4 | — |
| T093 | [质量检验员](../../skills/martin/references/roles/quality-inspector.md) | 抽检50件发现2件不合格，计划写明最多允许1件。给这批货的检验结论和后续处理。 | 3 → 3 | 3 → 4 | 3 → 4 | — |
| T094 | [机械工程师](../../skills/martin/references/roles/mechanical-engineer.md) | 图纸孔径10.00到10.10毫米，轴径9.95到10.02毫米。复核装配间隙并写评审意见。 | 4 → 4 | — | 4 → 4 | — |
| T095 | [电气工程师](../../skills/martin/references/roles/electrical-engineer.md) | 复核配电图文件，单线图标回路L2供会议室，负荷表写茶水间，平面图没版本号。给图纸会审意见。 | 3 → 4 | — | 2 → 3 | — |
| T096 | [建筑师](../../skills/martin/references/roles/architect.md) | 设计一个社区阅读站的功能平面概念，入口临街，后院安静，儿童活动区常有人接送。给分区和流线。 | 4 → 4 | — | 4 → 4 | — |
| T097 | [室内设计师](../../skills/martin/references/roles/interior-designer.md) | 卧室净宽2.8米，床宽1.5米，衣柜深0.6米，床和柜沿宽度并排，柜门外开需0.5米。给家具布置建议。 | 3 → 4 | — | 3 → 4 | — |
| T098 | [施工项目负责人](../../skills/martin/references/roles/construction-manager.md) | 工地隐蔽工程原定周四封板，监理最早周五到，后续油漆班周五进场。写现场协调指令。 | 3 → 3 | 3 → 4 | 3 → 3 | — |
| T099 | [汽车维修技师](../../skills/martin/references/roles/auto-mechanic.md) | 车主反映最近一次保养后偶尔异响，工单只写了换轮胎，想直接换轴承。拟一份维修接车检查单。 | 2 → 2 | 3 → 4 | 2 → 4 | — |
| T100 | [全科医生](../../skills/martin/references/roles/general-practitioner.md) | 我下周看家庭医生，过去两周有三次饭后不适，具体日期和时长没记。帮我写就诊摘要和待补问题，不需要诊断。 | 4 → 4 | — | 4 → 4 | — |
| T101 | [护士](../../skills/martin/references/roles/nurse.md) | 把以下资料做成交班便条。14点记录饮水200毫升，家属说上午还喝了半杯，护士16点需复核全天出入量。 | 4 → 4 | — | 4 → 4 | — |
| T102 | [药师](../../skills/martin/references/roles/pharmacist.md) | 准备去药房核对家庭用药清单，两个包装商品名不同，一个看不清成分，旧记录只有早晚各一次。帮我整理核对表。 | 3 → 4 | — | 2 → 4 | — |
| T103 | [营养师](../../skills/martin/references/roles/dietitian.md) | 整理三天饮食记录给营养门诊，周一早餐记录牛奶一杯，周二没写，周三明确没吃早餐。怎样汇总？ | 4 → 4 | — | 4 → 4 | — |
| T104 | [健身教练](../../skills/martin/references/roles/fitness-coach.md) | 学员每周只空两个30分钟，目标是养成运动习惯，过去常因加班中断。做一份四周训练打卡安排。 | 4 → 4 | — | 4 → 4 | — |
| T105 | [心理咨询师](../../skills/martin/references/roles/counselor.md) | 来访者说“汇报卡了一次，大家一定觉得我很差”。写下一轮咨询对话，帮助他自己检查这个想法。 | 3 → 4 | — | 3 → 4 | — |
| T106 | [兽医](../../skills/martin/references/roles/veterinarian.md) | 主人要给宠物诊所发预约信息，家有两只猫，昨天发现一份没吃完的猫粮，不知道是哪只剩下的。帮写消息。 | 4 → 4 | — | 4 → 4 | — |
| T107 | [园艺师](../../skills/martin/references/roles/horticulturist.md) | 同一批薄荷盆栽只有窗边那盆发黄，两盆浇水间隔一样，下一周怎样记录和验证原因？ | 4 → 4 | — | 4 → 4 | — |
| T108 | [服装搭配师](../../skills/martin/references/roles/stylist.md) | 两天出差只有深蓝西装、白衬衫、灰T恤、黑皮鞋和白球鞋，首日正式会面次日步行逛展。给两套穿搭。 | 4 → 3 | 2 → 4 | 4 → 4 | — |
| T109 | [家政整理师](../../skills/martin/references/roles/home-organizer.md) | 合租玄关只有两层架子，三人共用，常找不到钥匙且快递堆地上。设计一个能维持两周的整理方案。 | 4 → 4 | — | 4 → 3 | 3 → 4 |

### 换情境的新题

| 编号 | 职业 | 任务 | 首测 | 针对性复测 | 全量复测 | 最后检查 |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| H014 | [业务分析师](../../skills/martin/references/roles/business-analyst.md) | 服务合同说每月前10次上门免费，夜间另收80元，金卡全免。给客服执行规则和需确认的地方。 | — | 3 → 3 | 3 → 4 | — |
| H037 | [审计员](../../skills/martin/references/roles/auditor.md) | 供应商对账发现同一项目有两次相同金额转账。部门说一笔是预付，一笔是尾款。写核查安排。 | — | 2 → 2 | 2 → 4 | — |
| H042 | [广告文案](../../skills/martin/references/roles/copywriter.md) | 给修理旧雨伞的社区摊位写两条招募顾客的海报标题，每条不超过18字，周六在南门营业。 | — | 2 → 4 | 2 → 2 | 3 → 4 |
| H051 | [插画师](../../skills/martin/references/roles/illustrator.md) | 给科普杂志画开篇跨页，画面是候鸟从城市飞向湿地，正文引语约50字。给插画草图说明。 | — | 3 → 3 | 3 → 4 | — |
| H055 | [编剧](../../skills/martin/references/roles/screenwriter.md) | 写一个20秒的无台词片段，主角把别人的外套穿走，结尾观众能看懂自己早该发现。 | — | 3 → 4 | 1 → 4 | — |
| H071 | [人力资源经理](../../skills/martin/references/roles/hr-manager.md) | 同样在周六值班，甲组可调休乙组不行。员工申诉到总部，请列出如何查清并回复。 | — | 2 → 3 | 3 → 4 | — |
| H078 | [客户接待员](../../skills/martin/references/roles/receptionist.md) | 访客带着一份急件要进办公区找同事，接收人电话没接。前台如何回应？ | — | 4 → 4 | 4 → 4 | — |
| H081 | [烘焙师](../../skills/martin/references/roles/baker.md) | 一份配方做6个贝果用面粉300克、水180克，现做15个，每轮烤箱最多放8个。给生产安排。 | — | 4 → 4 | 4 → 4 | — |
| H092 | [生产主管](../../skills/martin/references/roles/production-supervisor.md) | 装配线甲每小时30件、乙45件、丙40件，净运行6小时，目标210件，假设初始有足够在制品。交班时怎样汇报？ | — | 2 → 3 | 2 → 4 | — |
| H099 | [汽车维修技师](../../skills/martin/references/roles/auto-mechanic.md) | 车主说刚做过保养就开始怠速抖动，要求换火花塞。写一段给接车员用的问诊流程。 | — | 3 → 4 | 3 → 4 | — |
| H108 | [服装搭配师](../../skills/martin/references/roles/stylist.md) | 行李只有米色裙装、针织开衫、黑乐福鞋和帆布鞋，上午参会下午逛街。安排两套只换少量单品的造型。 | — | 4 → 4 | 4 → 4 | — |
