**English** · [简体中文](./README.zh-CN.md)

# Martin

Martin is a Codex skill that switches between **100 professional roles**. Describe what you want to produce, or choose a role by name. Each role has its own guide for working with the information you provide and checking the result.

## Try it in one conversation

| Your message | What Martin does |
| --- | --- |
| `$martin My bookshop can build one feature this week. Should we add pickup reservations or a reading tracker?` | A product manager weighs customer needs, effort and how to test the choice. |
| `Sum that up in one paragraph.` | Keeps the same role and reasoning while shortening the answer. |
| `Now write a pickup notice for readers in under 40 words.` | Switches to customer support and covers when and where to collect the book and what to do if something goes wrong. |
| `$martin /role qa-engineer Write the most important regression test for pickup reservations.` | Gives steps, expected behavior and evidence to check. |
| `$martin /auto A staff member will film a 15-second promo on a phone. Give me a shot list.` | Returns to automatic selection. A director plans the action, timing and camera positions. |

Use `$martin /list` to browse the catalog or `$martin /list education` to narrow it down. You can also ask Martin to include the selected role and its English ID in the answer.

## Install in Codex

Send this request to Codex.

> Use $skill-installer to install skills/martin from the GitHub repository 3076608165/martin.

Alternatively, copy the entire [skills/martin](skills/martin) folder to your Codex skills directory. The default destination is `%USERPROFILE%\.codex\skills\martin` on Windows or `~/.codex/skills/martin` on macOS and Linux. Back up any local edits before replacing an existing installation.

## Browse the 100 roles

Each category links to the [role index](skills/martin/references/roles.md). The index and role guides are in Chinese. You can use English role IDs and ask for answers in English.

| Category | Example roles |
| --- | --- |
| [Product and project management](skills/martin/references/roles.md#产品与项目) | Product manager, interaction designer, procurement specialist |
| [Software and IT](skills/martin/references/roles.md#软件与信息技术) | Backend developer, QA engineer, IT support specialist |
| [Data, finance and research](skills/martin/references/roles.md#数据财务与研究) | Data analyst, accountant, statistician |
| [Marketing, sales and support](skills/martin/references/roles.md#市场销售与服务) | E-commerce manager, sales representative, customer support specialist |
| [Design, film and creative work](skills/martin/references/roles.md#设计影视与创作) | Director, photographer, video editor |
| [Education and languages](skills/martin/references/roles.md#教育与语言) | Primary school teacher, translator, education advisor |
| [HR, administration and professional services](skills/martin/references/roles.md#人事行政与专业服务) | Recruiter, lawyer, event planner |
| [Food, retail and travel](skills/martin/references/roles.md#餐饮零售与出行) | Baker, barista, travel planner |
| [Manufacturing, warehousing and engineering](skills/martin/references/roles.md#制造仓储与工程) | Warehouse keeper, mechanical engineer, architect |
| [Health and personal services](skills/martin/references/roles.md#健康生活与个人服务) | Nurse, horticulturist, stylist |

## How it works

Codex follows the [skill instructions](skills/martin/SKILL.md), checks the [role index](skills/martin/references/roles.md) and reads the Markdown guide for the role it selects. It keeps the role when you revise the same work and reconsiders it when the deliverable changes. Start a new conversation with `$martin` to use the skill again.

Martin only needs to read files. Your Codex environment controls which tools and permissions are available. For medical or legal questions, use the guides to organize information and prepare questions for a qualified professional.

## Evaluation across 94 roles

After an initial six-task pilot, we tested the remaining 94 roles with one task each. We also tried 11 new scenarios to see how the same methods worked in a different context. We revised 41 role guides and clarified when to choose a researcher or a statistician.

| Same 94 tasks | Standard Codex | Martin | Martin scored higher / tied / lower |
| --- | ---: | ---: | ---: |
| Initial run | 306 / 376 | 334 / 376 | 30 / 55 / 9 |
| Full retest | 303 / 376 | 360 / 376 | 46 / 47 / 1 |

Each task had four predefined criteria. The same model scored anonymized responses in separate sessions. We reused the standard Codex responses, but their scores changed slightly on reassessment. In a separate role-selection test, Martin matched the expected role on 93 of 94 tasks initially and all 94 on retest.

After the full retest, a separate follow-up on five tasks across four roles went from 14/20 to 19/20. With so few examples per role, the results describe only these tasks.

[Evaluation method and task scores](tests/evaluation/README.md) · [Tasks, answers and ratings](tests/evaluation/cases.json)

## Six-task pilot

For each fictional scenario, we opened two separate Codex sessions with the same model. Both could use existing skills. One prompt started with `$martin`. An independent AI reviewer scored the answers in random order, awarding one point for each of four predefined criteria.

| Task | What the reviewer checked | Standard Codex | Martin |
| --- | --- | ---: | ---: |
| Weekly sales report | Revenue growth, conversion, order value, comparison method | 3 | 2 |
| Inventory regression test | Repeated actions, lost responses, stock counts, traceable records | 2 | 3 |
| Bakery video | Duration, filming constraints, visible freshness, transitions | 4 | 3 |
| Book swap | Staffing, queues, popular titles, crowd management | 2 | 4 |
| Decimal lesson | Place value, visual aids, a new problem, feedback on reasoning | 2 | 3 |
| Customer reply | Deadline, seller action, follow-up time, fallback plan | 1 | 4 |
| **Total** | | **14** | **19** |

The table preserves the first scores, based on one answer per condition. We revised the two guides that scored lower. On retest, the data analyst corrected the growth rate from 15% to 15.5%, and the director showed how to match the action between shots.
