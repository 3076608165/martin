**English** · [简体中文](./README.zh-CN.md)

# Martin

**15 in-depth roles and 85 lightweight roles for Codex.** Let Martin choose a role for your task, name one yourself, or ask two roles to work from the same brief and compare their recommendations.

[Role index](skills/martin/references/roles.md) · [Benchmark](tests/benchmark/README.md) · [Version 0.2.0](CHANGELOG.md) · [MIT license](LICENSE)

## Did the improvements carry over to new tasks?

**On 11 new scenarios, scores rose from 32 to 38 out of 44.** Five roles improved, six tied and none scored lower. On the original tasks for those same roles, scores rose from 32 to 43. The new tasks showed a smaller gain, 6 points versus 11.

| Historical comparison · same 11 roles | Before | After | Change |
| --- | ---: | ---: | ---: |
| Original tasks used to revise the guides | 32 / 44 | 43 / 44 | +11 |
| **New scenarios, first use** | **32 / 44** | **38 / 44** | **+6** |
| Same scenarios after further revisions | 31 / 44 | 42 / 44 | +11 |

The first comparison on new tasks covers 11 of the 41 roles revised in the earlier project. Those roles were selected for weak initial results. Each had only one new task. Differences in difficulty and scoring can affect the five-point gap. The later 31 → 42 comparison reused the questions after they had informed revisions, so it cannot independently confirm the first result.

[Inspect the matched tasks and scoring history](tests/evaluation/README.md#同一批职业换题后表现如何) · [Raw scores](tests/evaluation/cases.json)

The separate [20-task evaluation](#repeated-evaluation-on-20-tasks) below tested the new in-depth guides. Both reviewers gave them lower totals than the previous guides.

## One problem, two perspectives

> `$martin /compare product-manager qa-engineer` We have two person-days to build library desk reservations. Each reader can book one desk at a time. We can't store student IDs. What should we show the librarian tonight?

**The product manager** checks whether the library already has a unique reader code that contains no student ID. If so, start with bookings and cancellations at the counter and track how often a booking succeeds.

**The QA engineer** uses mock code A to book desk 1. Then A tries to book desk 2 and B tries to book desk 1. Both attempts should fail. Once A cancels, B should be able to book desk 1. Check that no student ID appears in the records.

The product manager wants evidence that staff can complete a booking. The QA engineer looks for double bookings, conflicting requests and privacy issues. If the library can't guarantee one code per reader, use mock data for the demo and flag the one-desk limit as unverified.

## Switch roles in one conversation

| Your message | What Martin does |
| --- | --- |
| `$martin Plan a two-day rollout for desk reservations.` | Selects a project manager based on the requested deliverable. |
| `$martin /role qa-engineer Write one regression test.` | Uses the named role. Chinese names and aliases also work. |
| `$martin /compare product-manager qa-engineer Review desk reservations.` | Gives two proposals, explains where they differ and identifies what would change the decision. |
| `$martin /auto Turn this into a training exercise for staff.` | Resumes automatic selection while keeping the numbers, preferences, decisions and constraints. |
| `Translate the exercise into Chinese.` | Translates the existing text directly. |
| `$martin /list education` or `$martin /list deep` | Lists roles and English IDs by field or level of detail. |

The [skill instructions](skills/martin/SKILL.md) load the relevant role guides on demand. Simple factual questions, one-step rewrites, direct translations and continuations can skip role selection. Martin asks before substituting an unlisted role. Selecting a role grants no professional credentials, tool permissions or authority to act externally.

## Install in Codex

Send this request to Codex to install this version.

> Use $skill-installer to install skills/martin from the main branch of the GitHub repository 3076608165/martin.

Alternatively, copy the entire [skills/martin](skills/martin) folder to your Codex skills directory. The default destination is `%USERPROFILE%\.codex\skills\martin` on Windows or `~/.codex/skills/martin` on macOS and Linux. Back up any local edits before replacing an existing installation. Restart Codex and run `$martin /list deep` to check the installation. The skill itself only needs to read Markdown files.

## Two levels of detail

Each in-depth guide explains when to use the role, what to check, common mistakes and counterexamples, how to structure the deliverable and when to ask for clarification. The other 85 roles use shorter guides. Martin chooses by task, and you can select any role manually.

| Field | In-depth roles |
| --- | --- |
| Product and software | Product manager, QA engineer, backend developer, security engineer, technical writer |
| Data and business | Data analyst, statistician, machine learning engineer, accountant, e-commerce manager |
| Education, creative work and professional services | Primary school teacher, director, lawyer, nurse, HR manager |

For example, a [data analyst](skills/martin/references/roles/data-analyst.md) checks denominators, channel mix and changes in metrics. A [statistician](skills/martin/references/roles/statistician.md) checks which observations are independent, how to estimate effects and how much uncertainty remains. Try `$martin /compare data-analyst statistician` to get both perspectives.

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

## Repeated evaluation on 20 tasks

All three groups received the task and role name. The baseline used only that information. The other groups also received the previous or revised role guide. Each group produced three answers per task, for 180 answers in total. Two models independently scored anonymized answers.

| Reviewer · 20 tasks | Baseline | Previous | Revised | Revised vs. previous · higher / tied / lower |
| --- | ---: | ---: | ---: | ---: |
| Same model (out of 240) | 187 | 208 | 204 | 12 / 36 / 12 |
| Second model (out of 240) | 200 | 220 | 212 | 7 / 42 / 11 |

**Both reviewers scored the revised version above the baseline and below the previous version.** Across the 15 revised roles, the first reviewer's score fell from 155 to 147 and the second's from 167 to 156, each out of 180. Scores also varied for the five lightweight roles whose guides stayed the same. Each role had only one task, so these results say little about performance on other tasks.

[Scores by role and instructions for rerunning the benchmark](tests/benchmark/README.md) · [Raw responses and scores](tests/benchmark/results.json)

## Earlier evaluations

| Round | Standard Codex | Martin | Follow-up |
| --- | ---: | ---: | --- |
| Six-task pilot | 14 / 24 | 19 / 24 | A later check of saved responses put the sales report at 2 → 4 and the bakery video at 3 → 4. The other four tasks were not retested. |
| First run across 94 roles | 306 / 376 | 334 / 376 | A targeted retest covered 38 tasks. We also tried 11 new scenarios. |
| Full retest across 94 roles | 303 / 376 | 360 / 376 | On reassessment, 16 unchanged baseline responses received different marks on individual criteria. |

These earlier evaluations used one answer per task in each group. Some tasks helped us revise the prompts. We report those scores separately from the new benchmark. [See the earlier responses and scoring criteria](tests/evaluation/README.md).

## Local checks

Run these commands from the repository root with Python 3.10 or later. The checks run offline without a model or API key. GitHub Actions runs the same checks on pushes and pull requests.

```sh
python scripts/check.py
python -B -m unittest discover -s tests -v
python scripts/bench.py --verify tests/benchmark/results.json
```

Generating new responses requires a signed-in Codex CLI and the baseline commit. [See the procedure and limitations](tests/benchmark/README.md).
