<!-- project-architect-skills sha256=26457171f712c847d8f0ae1ad56b532854937437b7a65548065d9634e6a36198 -->

# 项目治理报告

最终工作区复检（新接手者的安装、测试、发版与宿主开发指引、五入口路由及 WorkBuddy 专家包的组成、五个技能入口、测试发现与 WorkBuddy 两种分发包、安装升级及 WorkBuddy 两个打包器、快速开始的安装、升级与 /paper-help 建项目、/paper-check 引用核验、人工回填与报告留存）。已修复 11 项，待验证 1 项。
覆盖尚不完整的入口　快速开始的安装、升级与 /paper-help 建项目。

| 入口 | 问题或用例 | 当前状态 | 来源 | 实测 |
| --- | --- | --- | --- | --- |
| /paper-check 引用核验、人工回填与报告留存 | 人工核验结论只对应同一篇文献 | 已修复 | 本轮 | 初检　原顺序 VERIFIED=甲；交换后 VERIFIED=乙、甲=PENDING_MANUAL。。收尾　甲在原顺序和新顺序都为 VERIFIED，乙仍待人工核对。身份不明的回填有提示，字符串 false 不升级 |
| /paper-check 引用核验、人工回填与报告留存 | 只有注册机构否定证据才能标记文献疑似不存在 | 已修复 | 本轮 | 初检　输出 NOT_FOUND，并写明 DataCite 已查无此文。。收尾　DataCite 只凭辅助源未命中时为 PENDING_MANUAL。Crossref 注册机构未命中用例仍为 NOT_FOUND |
| 快速开始的安装、升级与 /paper-help 建项目 | 安装器区分正式历史套件与第三方目录 | 已修复 | 本轮 | 初检　9 个 v0.1.x 标签预检均失败；两个端点版本实际升级失败，第三方共享模块反而被替换。。收尾　十个标签预检保持目标不变，升级成功且备份字节一致。第三方 _shared 原位保留。迁移和回滚测试通过 |
| /paper-check 引用核验、人工回填与报告留存 | 每次核验的报告可留存且中断任务可续验 | 已修复 | 本轮 | 初检　HTML/Markdown/JSON 三个文件均被覆写，跨分钟再次请求 r1、r2 且旧检查点仍留在目录。。收尾　两套 JSON、Markdown、HTML 都在，第一套保持原字节。跨分钟只请求 r2，结束后移除检查点。同一任务同时写入时第二个进程需等待前一次结束 |
| 安装升级及 WorkBuddy 两个打包器 | 两个打包器对技能市场必填项采用同一校验 | 已修复 | 本轮 | 初检　独立包拒绝，专家包照常生成，解压确认该字段缺失；当前正式资料和包齐全。。收尾　两种构建器在缺失或空白时均指出 paper-check.description_en，并在创建输出目录前退出。完整资料生成五个独立包和一个专家包 |
| 五个技能入口、测试发现与 WorkBuddy 两种分发包 | 内置流程的操作指南可定位迁移后的文件 | 已修复 | 本轮 | 初检　正文仍要求查看不存在的旧 SKILL.md。。收尾　六个包均通过 CRC，内含两处新引用及实际流程，发现入口数量符合各自约定 |
| 快速开始的安装、升级与 /paper-help 建项目 | 建项目验收能抓住分流反接及发布状态漂移 | 已修复 | 本轮 | 初检　分发校验、995 个测试仍通过，手工清单仍称无已发布命令。。收尾　正常版本通过。变异副本明确因两个意图接反而失败。手工清单中 topic/ 的示例与发布状态一致 |
| 新接手者的安装、测试、发版与宿主开发指引 | 项目级安装应落入研究项目而非临时克隆 | 已修复 | 本轮 | 初检　相对路径安装成功但写入待清理的临时克隆。。收尾　两份命令预览均打印准确目标，正式安装各生成五入口。临时源码目录内无 .codex/skills |
| 新接手者的安装、测试、发版与宿主开发指引 | 按现行入口维护与验收引用核验 | 已修复 | 本轮 | 初检　pytest 收集零项并退出 5，脚本在 __main__ 下直接调用 main。 指引还省去了 ISTIC 已实施的取题录步骤。 跨宿主清单仍指向已撤销的 /paper-verify。。收尾　直接脚本进入探测，ISTIC 有题录按常规核验，无题录转人工。当前跨宿主地址指向五入口及 workflows.yaml |
| 新接手者的安装、测试、发版与宿主开发指引 | 仓库发版说明反映实际发布门和版本清单 | 已修复 | 本轮 | 初检　五个入口版本落后，两个包均拒绝；贡献说明要求必做的裸模型对比或量化评估在主说明中列作可选。。收尾　95 项发版与分发检查通过，两个打包入口生成对应 ZIP，CHANGELOG 提取到预期摘要 |
| 五个技能入口、测试发现与 WorkBuddy 两种分发包 | 模板自检应按流程声明的模板类型判断 | 已修复 | 本轮 | 初检　整体 13/16；明确禁止外部脚本的 figure 被要求加载三种外部依赖。。收尾　全量 16/16 通过。两个故意破坏的反例均被断言发现 |
| 快速开始的安装、升级与 /paper-help 建项目 | 实际新宿主的菜单、建项目前后确认与产物 | 待验证 | 本轮 | 本轮到隔离安装、真实文件和路由断言。新的宿主会话交互及 WorkBuddy 后台安装待实测 |

## 初检结果

| 质检项 | 是否通过 | 说明 |
| --- | --- | --- |
| 必要文档 | ❌ 未通过 | 从临时克隆使用项目级相对路径会装错位置；维护说明中的冒烟、核验、跨宿主和发版步骤需要更新。 入口　新接手者的安装、测试、发版与宿主开发指引 |
| 架构图 | ✅ 通过 | 五个入口、26 项能力、24 份工作流的路由与源码一致；专家 ZIP 的 Agent、五项技能和共享目录与图一致。 入口　五入口路由及 WorkBuddy 专家包的组成 |
| 目录结构 | ❌ 未通过 | 可重建六个 WorkBuddy 包；两处操作仍指向旧 SKILL.md。模板自检仅 13/16 通过，包括要求离线图表模板加载 CDN 的误报。 入口　五个技能入口、测试发现与 WorkBuddy 两种分发包 |
| 代码异味 | ❌ 未通过 | 同一份技能资料缺英文简介时，独立打包器拒绝、专家打包器却写出 ZIP。当前提交的资料齐全。 入口　安装升级及 WorkBuddy 两个打包器 |
| 行为验证 | ❌ 未通过 | 用真实发行标签及本地固定 HTTP 响应复现升级失败、回填串条目、证据不足误报，以及报告覆盖与跨分钟断点失效。现有验收也漏检建项目与体检的路由互换。 入口　/paper-check 引用核验、人工回填与报告留存 核对范围：快速开始的安装、升级与 /paper-help 建项目（部分已查） |

## 必要文档

**项目规模**　中等项目（独立维护单元 1 个，自维护文件 164 个）

**规模依据**　301 个 Git 文件中，计 103 个 Python、29 个可执行 SKILL/WORKFLOW、16 个 HTML 模板以及 JS、登记/构建配置共 164 个维护文件；排除了普通说明、样例、第三方 CSL、fixture、资源与产物。、CLAUDE.md:38 与 README.md:74 界定 1 套同版本整包，含 5 个公开入口；WorkBuddy 的两种封装由同一套源码生成。

**本轮检查重点**　中等项目，仓库级交接，五个入口的路由，以及目录安装、两个 WorkBuddy 打包器和引用核验。

**检查结果**　发现问题

**项目资料完整性**　已核对本轮相关资料

### 已查范围

- 根 README（中英）、CLAUDE、CONTRIBUTING、tests/README、skills/README、evals/README、跨宿主清单、PRD 的版本说明和使用约束。
- 五入口路由、引用核验和 DOI 客户端映射、目录安装器、两个 WorkBuddy 打包入口、本地包指南、插件和 CI 清单。
- 两个与用户项目分离的本地克隆内复跑项目级安装、冒烟收集和模拟下一版本的清单与构建。未请求真实文献 API、未在 WorkBuddy 工作台导入或提交审核、未触发实际发版。
- 从根运行 git check-ignore。docs/plans、reports、reviews、specs、superpowers、adr 和 .claude 属于忽略范围，公开的 PRD、合并与出包说明、根 CLAUDE 仍属检查范围。
- 主审核对 WorkBuddy 公开规范中专家基础字段、市场展示字段、技能字段和提交信息要求。技能字段表将 description_en 列为必填。

### 按文档类别检查

#### 产品文档

| 内容 | 状态 | 当前结论 | 核对依据 |
| --- | --- | --- | --- |
| 项目用途 | 范围内未发现 | 可从五个入口按研究任务选取能力，研究决策和引用核验的责任边界清楚。 | README.md:20、README.md:36、docs/prd/paper-tutor-skills-prd-v1.md:73 |
| 主要流程与业务规则 | 范围内未发现 | 五个公开入口按意图路由，内部流程使用稳定 ID。核验流程说明取证、确认、报告和分支约束。 | docs/command-consolidation.md:15、skills/_shared/references/入口路由约定.md:19、skills/paper-verify/WORKFLOW.md:35 |

#### 技术文档

| 内容 | 状态 | 当前结论 | 核对依据 |
| --- | --- | --- | --- |
| 启动或最小使用示例 | 发现问题 | **与实现不符**　目录安装的项目级示例会写入临时克隆。在克隆根代入表中的 .codex/skills，实测退出 0 并把五个入口全部安装到克隆里；按下一步清理克隆将一并清掉安装。用独立研究项目的绝对目标，五个入口出现在预期项目。 | README.md:56、README.md:61、README.md:63、README.md:67、README.en.md:51、scripts/install_skills.py:41 |
| 必要配置 | 范围内未发现 | 普通命令使用宿主文件能力。Python 脚本的最低版本、在线凭证的可选性与导出工具另有说明；CI 列出 pytest 和 PyYAML 开发依赖。 | packaging/workbuddy/README.md:19、skills/paper-doctor/WORKFLOW.md:55、.github/workflows/tests.yml:36 |
| API 说明 | 范围内未发现 | 公开接口包含五个自然语言入口。核验流程给出文本、文件、单条 DOI、重跑和报告输出示例，并说明脚本工作目录；离线运行 verify.py --help 可见对应参数。 | skills/_shared/commands.yaml:1、skills/paper-check/SKILL.md:18、skills/_shared/references/入口路由约定.md:17、skills/paper-verify/WORKFLOW.md:41 |
| Claude Code 项目指引 | 范围内未发现 | 仓库根有专门维护指引，能找到分发单元、路由清单、开发命令和发布步骤。下列验证与架构项另列其中的失效断言。 | CLAUDE.md:3、CLAUDE.md:15、CLAUDE.md:133 |
| Codex 项目指引 | 不适用 | 本轮可核实的仓库角色是安装宿主和跨宿主行为核对。根及子目录未找到可随克隆加载的 AGENTS.md、AGENTS.override.md 或项目级替代指引。会话传入的用户通用约定不随仓库交付。当前资料不足以据此列为本仓库的开发工具缺档。 | CLAUDE.md:70、tests/跨宿主验证清单.md:27、git ls-files 与含隐藏文件的指引检索仅见根 CLAUDE.md、插件市场清单 |
| WorkBuddy 项目指引 | 不适用 | 开放平台与专家包资料证实它是分发、运行和验收宿主，已查贡献流程未指定用其维护源码。 | CONTRIBUTING.md:34、docs/workbuddy-publishing.md:72、packaging/workbuddy/README.md:28 |

#### 架构文档

| 内容 | 状态 | 当前结论 | 核对依据 |
| --- | --- | --- | --- |
| 模块职责与依赖 | 发现问题 | **与实现不符**　CLAUDE.md 将 ISTIC 注册的中文 DOI 写成直接转人工。路由先通过 doi_meta 请求题录，命中时可判定已核实、元数据不符或已撤稿，无题录才转人工。 | CLAUDE.md:62、skills/_shared/paper_shared/datasources/routing.py:29、skills/paper-verify/scripts/judge.py:106、tests/paper-verify/test_judge.py:245、tests/paper-verify/test_judge.py:266 |
| 架构决策记录（ADR） | 范围内未发现 | 五入口合并设计记录取舍，包括独立入口上限、help 的归属和保留内部目录与留痕的理由。WorkBuddy 的专家包及独立包也有各自的发布目的。Git 忽略的 ADR 等私有路径不据此列缺口。 | docs/command-consolidation.md:17、docs/command-consolidation.md:21、docs/workbuddy-publishing.md:16、docs/workbuddy-publishing.md:90、.gitignore:34 |

#### 测试文档

| 内容 | 状态 | 当前结论 | 核对依据 |
| --- | --- | --- | --- |
| 验证改动的方法 | 发现问题 | **与实现不符**　CLAUDE.md 的在线冒烟命令交给 pytest，隔离运行返回 5，显示 no tests ran。直接执行脚本能进入 main，离线取证在函数体前结束。现行 CLAUDE.md 又将跨宿主验收引到仅有旧命令的 v0.1.0 清单，该清单仍要求用 /paper-verify 触发并向 commands.yaml 的旧命令条目回填。 | CLAUDE.md:25、tests/datasources/smoke_real_api.py:4、tests/datasources/smoke_real_api.py:161、CLAUDE.md:137、tests/跨宿主验证清单.md:54、tests/跨宿主验证清单.md:151、skills/_shared/workflows.yaml:482 |

#### 部署文档

| 内容 | 状态 | 当前结论 | 核对依据 |
| --- | --- | --- | --- |
| 部署说明 | 发现问题 | **与实现不符**　发版步骤漏列五份入口 SKILL.md 的 version。隔离演练只改指南第 2 步所列文件和 CHANGELOG 后，清单测试 38 条通过，五个入口守卫全部失败，两个 WorkBuddy 打包器均拒绝；补齐五个版本后 43 条通过并得到五个独立包和一个专家包。指南另称自动检查发版日期和摘要，但日期为待定、正文只有小标题的段落仍可成功提取。 | CLAUDE.md:116、CLAUDE.md:117、tests/test_manifest_consistency.py:47、scripts/package_workbuddy.py:160、scripts/package_workbuddy_expert.py:104、scripts/extract_changelog_notes.py:58、.github/workflows/release.yml:52、docs/workbuddy-publishing.md:84、[WorkBuddy 专家规范·基础字段（111–122 行）、展示字段（141–152 行）](https://open.workbuddy.cn/docs/expert)、[WorkBuddy 技能规范·技能字段（63–77 行）](https://open.workbuddy.cn/docs/skill)、[WorkBuddy 开发者公约·提交信息（2.1.2）](https://open.workbuddy.cn/docs/developer-agreement) |

### 文档冗余

| 状态 | 对照内容与维护影响 | 核对依据 | 合并建议 |
| --- | --- | --- | --- |
| 发现问题 | 贡献指南强制裸模型对比，测试说明强制量化门槛与选题中立性。CLAUDE.md、根 README、PRD 状态说明和 CI 对当前三条门与可选评估的口径一致。评估目录同时写了可选和必做。 接手者沿 README 到不同入口会得出相反的发布决定。 | CLAUDE.md:151、README.md:120、CONTRIBUTING.md:42、tests/README.md:21、tests/README.md:26、evals/README.md:11、evals/README.md:22、docs/prd/paper-tutor-skills-prd-v1.md:10、.github/workflows/tests.yml:13 | 保留 CLAUDE.md:151。以 CLAUDE.md 的三条现行发布门为准，其他入口链接权威说明。测试手册保留量化指标和样本，评估说明保留对照方法，分别标明适用时机。 |

### 建议补写

#### 技术文档

- **启动或最小使用示例**　按项目级安装步骤执行后，研究项目无法发现入口或保留升级备份。 **补写位置**　在中英文快速开始说明先确定研究项目绝对路径。分别从克隆与研究项目两个目录验证，克隆移走后研究项目仍含恰好五份 SKILL.md。

#### 架构文档

- **模块职责与依赖**　新接手者可能照维护说明跳过中文题录的自动核验。 **补写位置**　在 CLAUDE.md 的数据源段更正 ISTIC 路由和命中/未命中结果，链接路由与相应判断用例。

#### 测试文档

- **验证改动的方法**　开发者无法从冒烟命令得到任何端点结果，五入口版本也无法对照旧快捷命令完成宿主验收。 **补写位置**　将冒烟命令改为从仓库根直接运行脚本并说明逐源输出。当前跨宿主验收说明改用 /paper-check 引用核验、/paper-research 检索或选题，沿 workflows.yaml 定位当前记录位置，旧版本实测留在原记录。

#### 部署文档

- **部署说明**　遵照清单升级时会在入口元数据守卫和封包步骤受阻，Release 正文的人工检查也可能被跳过。 **补写位置**　在 CLAUDE.md 发版一节列出五个入口的版本字段及守卫，区分自动拦截与人工核对日期、摘要。用临时下一版本从清单测试走到两种打包，不推标签。

### 专项核对

本轮选定 1 项检查范围，完整核对 1 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 必要文档 | 新接手者的安装、测试、发版与宿主开发指引 | 已查 |  |

## 架构图

**检查结果**　范围内未发现。已核实本轮范围内的关键关系。

**资料完整性**　已核对本轮相关资料

**适用性**　需要。接手者要能从公开命令定位内部流程，并能从专家来源文件定位 WorkBuddy ZIP 中实际加载的技能与共享资源。（README.md:40、CLAUDE.md:42、docs/workbuddy-publishing.md:36）

### 已查范围

- 核对 README.md 的入口表和仓库结构、CLAUDE.md 的 skills 目录树、docs/command-consolidation.md 的完整能力归属表，以及 docs/workbuddy-publishing.md 的附件与专家包目录树。
- 从五个 SKILL.md、commands.yaml 和 workflows.yaml 逐项追到内部流程，从 packaging/workbuddy 的专家配置与 Agent 定义追到生成器以及当前提交 ec3e141aac34 重建的专家 ZIP。
- 完整检查 ZIP 文件名、压缩文件 CRC、包内清单、Agent 预加载、共享资源和工作流路径。当前提交离线运行 tests/test_manifest_consistency.py、tests/test_workbuddy_expert.py，合计 49 个测试通过。宿主内自然语言触发、开放平台上传与审核不属本地组成核对。
- git check-ignore -v 已确认 .gitignore:21 至 25 及 .gitignore:34 保护的内部文档路径。所需关系均可由仓库公开视图独立核实。

### 图件对照

| 图件位置 | 类型 | 核对内容 | 结果 | 说明 | 核对依据 |
| --- | --- | --- | --- | --- | --- |
| README.md:36、README.md:114 和 CLAUDE.md:41 | 实现视图 | 五个公开目录以 SKILL.md 被发现，内部能力和 _shared 同属 skills 分发树 | 一致 | help、research、write、check、submit 是全部公开目录。help 与 submit 各自另有 WORKFLOW.md，其他内部能力与公共 Python 资源按目录树分置。doctor 和 typeset 均导入共享 toolchain。 | skills/README.md:7、skills/_shared/commands.yaml:2、scripts/validate_commands.py:25、skills/paper-doctor/scripts/doctor.py:207、skills/paper-typeset/scripts/export.py:29 |
| docs/command-consolidation.md:7 | 实现视图 | 五个公开入口分别承担 3、7、7、6、3 条能力路由 | 一致 | 比对文档能力名、两份 YAML 的双向归属及五个 SKILL.md 的相对路径，26 条均在源码和 ZIP 中解析到同一流程。 | skills/_shared/commands.yaml:2、skills/_shared/workflows.yaml:9、skills/paper-help/SKILL.md:18、skills/paper-research/SKILL.md:18、skills/paper-write/SKILL.md:18、skills/paper-check/SKILL.md:18、skills/paper-submit/SKILL.md:18 |
| docs/command-consolidation.md:7 | 实现视图 | 格式与结论检查共用 verify，写作入口里的文献支撑补齐保留开发中状态 | 一致 | 26 条能力落在 24 份 WORKFLOW.md 上；format 与 claim 指向 verify，由入口指定对应分支。25 条标记 released，只有 anchor 标记 planned。 | skills/_shared/workflows.yaml:320、skills/_shared/workflows.yaml:517、skills/_shared/workflows.yaml:530、skills/paper-check/SKILL.md:18、skills/paper-write/SKILL.md:24、skills/_shared/references/入口路由约定.md:19 |
| docs/workbuddy-publishing.md:9、docs/workbuddy-publishing.md:38 | 实现视图 | 一个专家清单引用一个 Agent，Agent 预加载相同的五个技能 | 一致 | 包里的 expertType 为 agent，agents 仅含 agents/paper-tutor.md。Agent 的五个名称、清单里的五个目录和实际 SKILL.md 逐一相符。 | packaging/workbuddy/expert.json:8、packaging/workbuddy/agents/paper-tutor.md:6、scripts/package_workbuddy_expert.py:65、scripts/package_workbuddy_expert.py:91、tests/test_workbuddy_expert.py:47 |
| docs/workbuddy-publishing.md:9、docs/workbuddy-publishing.md:38 | 实现视图 | 打包器写入一份 skills 资源树及声明的专家资料，包外提供清单和摘要 | 一致 | 重建包共 150 项，其中 145 项来自受 Git 跟踪的 skills 文件，含 41 项 _shared 资源。其余五项为插件清单、Agent 定义、头像、README 和 LICENSE。82 个非 Markdown 技能资源逐字节相符。包的 SHA-256 与包外清单一致。 | README.md:93、scripts/package_workbuddy.py:38、scripts/package_workbuddy_expert.py:96、scripts/package_workbuddy_expert.py:114、scripts/package_workbuddy_expert.py:127、tests/test_workbuddy_expert.py:58 |

### 专项核对

本轮选定 1 项检查范围，完整核对 1 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 架构图 | 五入口路由及 WorkBuddy 专家包的组成 | 已查 |  |

## 目录结构

**检查结果**　发现问题

### 已查范围

- 在与当前工作区相同的 Git 提交 ec3e141 的隔离副本核对五个公开入口、26 项技能能力与 24 份 WORKFLOW.md，比较 commands.yaml、workflows.yaml、宿主发现及包内路由。
- 按 CI 参数收集 tests/ 下全体受跟踪测试，检查私有 Skillhub 单测和手工联网探针的发现边界。在临时目录实际运行入口、安装器、插件与两类 ZIP 的 99 项集成测试。
- 对两个发布脚本、145 个受跟踪技能文件、专家元数据、原有 dist/ 两类清单及六个 ZIP 逐项核对。在项目外独立重建并检查目录、内容、哈希、解压后脚本调用和真实本地 BibTeX 解析。
- 验证到本地解压后的资源及命令。WorkBuddy 真实后台导入、人工确认及线上服务响应属于另行开展的宿主与联网验收。

### 路径对照

| 实际路径 | 预期归属 | 结论 | 对照说明 | 核对依据 |
| --- | --- | --- | --- | --- |
| skills/paper-*/SKILL.md、WORKFLOW.md 与 skills/_shared/ | 公开入口保留在五个 paper-* 目录，内部正文保留在原能力目录，共享资源在 _shared/ | 符合约定 | 明确约定。五个宿主入口与公开清单一致。26 项内部能力指向 24 份正文，format、claim 与 verify 共用一份，anchor 保持 planned。安装、插件、入口及 WorkBuddy 专项 99 项通过。 | skills/README.md:3、skills/README.md:7、skills/_shared/commands.yaml:37、skills/_shared/workflows.yaml:320、skills/_shared/workflows.yaml:517、tests/test_manifest_consistency.py:22、scripts/install_skills.py:54 |
| tests/、tests/datasources/smoke_real_api.py 与本机 Skillhub 测试 | tests/ 下由 pytest 收集公开自动测试，联网探针单独启动，私有辅助测例由 Git 忽略 | 符合约定 | 明确约定。干净提交以 CI 参数发现 45 个测试文件的 995 项，全部受跟踪 test*.py 均入选。开放仓库外另保留的 tests/test_validate_skills.py 在本机目录布局额外贡献 13 项，与私有工具一起加入另一个临时副本后发现 1008 项。CI 和发版均显式排除联网冒烟。 | CONTRIBUTING.md:30、tests/README.md:34、.github/workflows/tests.yml:42、.github/workflows/release.yml:53、.gitignore:27、.gitignore:32 |
| CLAUDE.md 中的手工联网探针命令 | tests/datasources/smoke_real_api.py 的脚本入口 main() | 偏离约定 | 明确约定。维护说明用 pytest 调用只含 main() 的联网探针。隔离副本按说明调用返回退出码 5，显示 no tests ran。直接运行脚本才会进入探测，网络端点未调用。 | CLAUDE.md:25、tests/datasources/smoke_real_api.py:4、tests/datasources/smoke_real_api.py:38、tests/datasources/smoke_real_api.py:161 |
| skills/paper-init/WORKFLOW.md 与 skills/paper-screen/references/纳排标准与排除理由码.md 中的旧文件名 | skills/paper-daily/WORKFLOW.md 与 skills/paper-screen/WORKFLOW.md | 偏离约定 | 明确约定。建项目流程要求打开 paper-daily 的 SKILL.md 查目录自建约定，筛选参考要求打开 SKILL.md 查退出码。在源码和两种格式的全部六个 ZIP 中，对应旧文件均不存在，两个实际 WORKFLOW.md 中均有指定章节。包校验只解析标准 Markdown 链接，正文内直接写旧文件名没有触发断链检查。 | skills/README.md:7、skills/paper-init/WORKFLOW.md:135、skills/paper-daily/WORKFLOW.md:160、skills/paper-screen/references/纳排标准与排除理由码.md:30、skills/paper-screen/WORKFLOW.md:75、tests/test_workbuddy_package.py:68、tests/test_workbuddy_expert.py:74 |
| skills/_shared/scripts/check_templates.py 的模板目录发现 | 按模板对应流程约定检查 skills/paper-*/references/报告样式模板.html | 偏离约定 | 明确约定。脚本说明写 13 套模板，实际遍历所有含报告样式模板的目录，共 16 套。独立运行退出码 1，13/16 通过。figure 得 3/6，报缺 Tailwind CDN、typography、共享 JS，而本流程要求离线单文件。screen 得 4/6，报缺 text-l1/bg-l1-bg 和样例.html，流程要求五块筛选报告，模板用 .t1–.t4。style 同为 4/6 并报相同两项，流程要求六块风格报告、七条模板底线，也用 .t1–.t4。两个流程均未将样例.html 列作执行依赖。 | skills/_shared/scripts/check_templates.py:27、skills/_shared/scripts/check_templates.py:35、skills/_shared/scripts/check_templates.py:64、skills/_shared/references/报告组件库.md:23、skills/paper-figure/WORKFLOW.md:119、skills/paper-screen/WORKFLOW.md:91、skills/paper-screen/references/报告样式模板.html:163、skills/paper-style/WORKFLOW.md:106、skills/paper-style/references/报告样式模板.html:170 |
| docs/{plans,reports,reviews,specs,superpowers,adr}/、.claude/、dist/ | 私有过程资料与可重建产物在 Git 分发边界之外 | 符合约定 | 明确约定。git check-ignore 对列出的目录全部命中。两类 ZIP 只带已跟踪的技能资源和各自列举的附属文件，原包和本次重建包均未发现上述私有目录、缓存或测试目录。 | .gitignore:12、.gitignore:14、.gitignore:21、.gitignore:34、docs/workbuddy-publishing.md:59、scripts/package_workbuddy.py:38、scripts/package_workbuddy_expert.py:114 |

### 建议调整

- **CLAUDE.md 中的手工联网探针命令 → tests/datasources/smoke_real_api.py 的脚本入口 main()**　修正指引为 python3 tests/datasources/smoke_real_api.py，保留 CI 离线排除规则。
- **skills/paper-init/WORKFLOW.md 与 skills/paper-screen/references/纳排标准与排除理由码.md 中的旧文件名 → skills/paper-daily/WORKFLOW.md 与 skills/paper-screen/WORKFLOW.md**　把指向现行规则的两个引用改为对应 WORKFLOW.md 的相对链接，原源码和解压后的两种包都能定位其章节。
- **skills/_shared/scripts/check_templates.py 的模板目录发现 → 按模板对应流程约定检查 skills/paper-*/references/报告样式模板.html**　在原检查器标出适用模板并按各流程校验，保留 figure 的离线要求，识别组件库准许的命名 class；先明确样例文件适用范围，避免将缺样例解释为发包漏档。

### 修改源与生成产物同步

**范围内未发现**

- 修改源　skills/ 下 145 个受跟踪文件、打包元数据、仓库许可与 packaging/workbuddy/ 的专家定义、Agent、头像和 README。
- 交付产物　dist/workbuddy-expert/paper-tutor-expert-0.2.0.zip、manifest.json 与 SHA256SUMS.txt。
- 实际消费者　WorkBuddy 专家包格式，.codebuddy-plugin/plugin.json 声明五个 SKILL.md，Agent 按需加载流程，本地解压后运行脚本。
- 生成与核对操作　在独立 Git 副本执行 python3 -B scripts/package_workbuddy_expert.py --output <临时目录>，逐项比对已存在 ZIP、清单与哈希。以清单列出的 07fe169 技能树配当前打包工具和专家资料再复建。
- 预期内容　150 个包成员，五个公开入口、一份共享资源、24 份内部正文、两份 CSL 及其许可证，关键脚本及本地输入能运行。
- 实际观察　原 ZIP 校验和正确，以 07fe169 技能树及现有打包工具可逐字节重现 ZIP、清单和校验和。当前 ec3e141 与 07fe169 的 skills/ Git 树相同，当前重建 ZIP 成员无增删，仅五份 Markdown 中的八条仓库链接改钉当前提交。运行资源和专家资料一致。
- 核对依据　docs/workbuddy-publishing.md:10、docs/workbuddy-publishing.md:55、scripts/package_workbuddy_expert.py:94、scripts/package_workbuddy_expert.py:114、scripts/package_workbuddy_expert.py:128、tests/test_workbuddy_expert.py:39、tests/test_workbuddy_expert.py:69

**范围内未发现**

- 修改源　相同的 skills/ 资源、五个公开入口的原元数据、scripts/workbuddy_metadata.json、许可。
- 交付产物　dist/workbuddy/ 下五个 0.2.0 独立 ZIP 及 manifest.json。
- 实际消费者　独立 WorkBuddy 技能只发现顶层的 SKILL.md，读取 references/suite/skills/ 中的 ENTRY.md、WORKFLOW.md 与脚本。
- 生成与核对操作　在独立 Git 副本执行 python3 -B scripts/package_workbuddy.py --output <临时目录>，比对各层成员、哈希、解压后实际脚本与包内链接，按清单提交另外复建。
- 预期内容　每包一个注册入口，保留完整套件、五个私有 ENTRY.md、24 个 WORKFLOW.md、CSL 与许可。
- 实际观察　五包各 147 个成员，建包结果均可解压，运行测试读入本地 BibTeX。以 07fe169 技能树及当前打包工具可重现原五 ZIP 和清单；当前 ec3e141 的五包差异同样仅来自每包八处外链的提交号。原工作流正文遗留的两处旧指引已列在路径对照。
- 核对依据　docs/workbuddy-publishing.md:90、scripts/package_workbuddy.py:79、scripts/package_workbuddy.py:108、scripts/package_workbuddy.py:153、tests/test_workbuddy_package.py:33、tests/test_workbuddy_package.py:82

### 专项核对

本轮选定 1 项检查范围，完整核对 1 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 目录结构 | 五个技能入口、测试发现与 WorkBuddy 两种分发包 | 已查 |  |

## 代码异味

**检查结果**　发现问题

### 已查范围

- 逐一核对 scripts/install_skills.py、scripts/package_workbuddy.py、scripts/package_workbuddy_expert.py 共 14 个函数（含嵌套函数）。Python AST 口径为 40 行有效代码、4 层嵌套、4 个布尔分项、8 个结构决策点；对照公共 CLI、scripts/validate_commands.py、README.md、docs/workbuddy-publishing.md 及三个对应测试文件。
- Python 3.11.9 运行 tests/test_install_skills.py、tests/test_workbuddy_package.py、tests/test_workbuddy_expert.py，21 项通过。它们覆盖新装、升级备份、预检、回滚和两种可重现 ZIP 的独立解压、入口发现与脚本运行。
- 用本地历史标签的完整 skills 子目录重放安装 CLI。v0.1.0～v0.1.2 的 dry-run 在 _shared 停止，v0.1.3～v0.1.8 在 paper-abstract 停止。v0.1.0 与 v0.1.8 的实际安装均退出 1，原目录内容哈希一致；v0.2.0 再装成功、留存备份并保留五入口。scripts/install_skills.py:23–32 与 tests/test_install_skills.py:23–29 为同一归属识别缺陷的源码和仿真依据，交行为项合并。
- 将同一份临时市场目录中的 paper-check.description_en 删除，分别调用两个 build 入口；独立包拒绝，专家包仍写出缺少该字段的 ZIP。当前正式数据含有全部必填字段。

### 方法级检查

| 异味 | 状态 | 核对口径与结论 |
| --- | --- | --- |
| 长方法 | 范围内未发现 | install 为 58 个有效代码行，validate_expert 为 51 行，专家 build 为 56 行。安装事务阶段和专家构建步骤均可由现有入口定位。具体升级和市场字段缺口可精确到归属判断与元数据分支，单独拆长方法属于可选整理。 |
| 深层嵌套 | 范围内未发现 | 专家 build 的逐资源循环、Markdown 类型、公开入口和身份/版本预检位于 96、99、101、104 行，达到 4 层。各层按文件类型缩小范围，测试分别检查二进制、普通 Markdown 和公开入口，无独立嵌套治理项。 |
| 多段嵌套逻辑 | 范围内未发现 | validate_expert 的 37–40、43–45、59–61、62–64 行在成功路径分别核对双语、列表、Agent 必填字段与镜像值，守卫各有字段错误信息。adapt_links.replace 的 62–66 行已返回或抛错，与 67–70 行的局部处理互斥。未确认多段嵌套造成独立维护阻碍。 |
| 复杂条件表达式 | 范围内未发现 | install:44 的四项均为目标目录或来源重合限制，validate_expert:72 的四项依次保护长度、签名和尺寸读取，两处均可按输入边界独立判断。历史版本误拒实际来自 owned 所要求的标记。 |
| 复杂方法 | 范围内未发现 | install 有 17 个、validate_expert 有 22 个、专家 build 有 10 个结构决策点。已验证安装预检及回滚、专家拒绝错误元数据、普通资源和入口分支。确认的维护问题在重复定义市场字段校验，按共同改动目标在下项列一次。 |

### 模块层面关联诊断

- **逻辑重复 · 两个 WorkBuddy 分发入口分别拼装五个技能的市场字段，必填校验已不一致**　发现问题。同一 paper-check.description_en 缺失时，独立包抛出 Missing required WorkBuddy field；专家包继续成功并产生缺失英文简介的 SKILL.md。专家包集成测试对每个内置技能同样要求 description_en。目前提交的源数据完整。（scripts/package_workbuddy.py:98、scripts/package_workbuddy.py:162、scripts/package_workbuddy_expert.py:101、scripts/package_workbuddy_expert.py:118、tests/test_workbuddy_expert.py:51、docs/workbuddy-publishing.md:55）
  - 维护影响　维护者调整同一份市场目录时，专家构建 CLI 可将缺字段产物交给上传者。当前有效值样例无法锁住两处针对缺字段的行为。
  - 建议　复用逐技能的必填字段判定，在任一打包器遇到缺字段时指明入口和字段，并以同一临时目录样例回归；保留独立包的单个 SKILL.md 和私有 ENTRY.md、专家包的五个 SKILL.md 及各自的链接规则。

### 专项核对

本轮选定 1 项检查范围，完整核对 1 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 代码异味 | 安装升级及 WorkBuddy 两个打包器 | 已查 |  |

## 行为验证

**检查结果**　发现问题

**入口**　快速开始的安装、升级与 /paper-help 建项目

**选取依据**　README 将安装器与建项目列为第一次使用的连续步骤。以新安装、两个真实 Git 历史版本和同名依赖贯穿预检、备份、恢复、路由与验收。

### 最小运行可复现

**待确认**（已实跑）

- 操作与环境　macOS、Python 3.11.9、HEAD ec3e141，运行 python3 -B /private/tmp/paper-tutor-health-E364acUa/behavior-work/replay.py。克隆、宿主技能目录与项目样本均在临时目录。
- 输入　README 的新 `.codex/skills`、`--dry-run` 和正式安装。按已安装的 `/paper-help 帮我建个科研工作目录` 对应表项打开流程。
- 预期　预检无写入，新装交付五个入口及全部依赖。建项目先出方案，确认后生成指定骨架。
- 预期出处　README.md:52、README.md:61、skills/paper-init/WORKFLOW.md:13
- 观察　预检后宿主父目录仍不存在。正式安装退出 0，交付 28 个包目录、5 个公开入口，分发校验通过。已安装的建项目表项与清单共同指向 paper-init/WORKFLOW.md，流程文件与源文件逐字节一致。
- 核对依据　README.md:52、skills/paper-help/SKILL.md:18、skills/_shared/workflows.yaml:9、skills/paper-init/WORKFLOW.md:13、docs/command-consolidation.md:31、tests/paper-init/README.md:258
- 原因　本轮离线使用临时宿主目录，没有在新开的实际宿主会话发送命令。菜单刷新、确认前零创建及确认后的项目骨架尚待端到端验证。

### 业务行为符合约定

**发现问题**（已实跑）

- 操作与环境　python3 -B /private/tmp/paper-tutor-health-E364acUa/behavior-work/replay.py 启动真实 CLI 为两个临时宿主安装，记录第三方消费者在安装前后的退出码。
- 输入　一处是另一个写作工具占用 paper-write。另一处是独立的 reading-log 测试技能依赖自己 `_shared` 的笔记模块，目录中有自身 VERSION、commands.yaml 和 paper_shared/。
- 预期　任何同名来源冲突均于写入前退出，第三方原有模块在安装后仍可用。
- 预期出处　README.md:73、docs/command-consolidation.md:24
- 观察　独立 paper-write 触发退出 1，逐文件校对无变化。另一套 `_shared` 却出现在预检的替换清单中，正式安装退出 0，旧共享目录完整进入备份，原模块离开使用路径。reading-log 消费脚本由退出 0 变为 FileNotFoundError、退出 1。
- 维护影响　独立工具的命令仍在菜单目录中，但加载依赖失败。恢复工作依赖人工从备份找回其共享目录。
- 核对依据　README.md:73、scripts/install_skills.py:23、scripts/install_skills.py:59、scripts/install_skills.py:86、tests/test_install_skills.py:83

### 回归验证有效

**发现问题**（已实跑）

- 操作与环境　在无修改临时克隆运行安装、清单及骨架校验的 62 个测试。在另一临时克隆仅对调「建项目／环境体检」行的目的流程，运行分发校验与 CI 使用的全量离线 pytest。另将正确与过时的发布状态分别送入骨架校验器。
- 输入　v0.1.8 标签与同名第三方 `_shared`。对调后「建项目」实际指向 paper-doctor，清单仍要求 paper-init。人工验收清单要求当前所有写入者均为「后续版本」，现行清单含已发布的 topic/ 写入者。
- 预期　安装回归使用真实历史输入并保护外部依赖，路由用例在意图行错配时失败。人工验收按当前注册表识别已发布写入者。
- 预期出处　docs/command-consolidation.md:24、docs/command-consolidation.md:29、skills/paper-init/WORKFLOW.md:164、skills/_shared/workflows.yaml:76
- 观察　现状关联测试 62 passed，旧包夹具手工添加了正式 v0.1.8 没有的字段。对调路由后分发校验仍 OK，全套 995 passed、24 subtests passed。验收清单现行步骤仍断言无已发布命令；骨架校验器对「/paper-research 选题」与「本套件当前没有已发布的命令」都返回无错误。
- 关联用例或检索范围　tests/test_install_skills.py::test_upgrade_removes_all_old_discovery_files_and_preserves_other_skills、tests/test_manifest_consistency.py::test_public_entry_metadata_and_routes、tests/paper-init/test_skeleton_checker.py；在临时副本执行 python3 -B -m pytest tests/ -q --ignore=tests/datasources/smoke_real_api.py -p no:cacheprovider -p no:asyncio。
- 维护影响　已有测试允许旧正式版迁移失败、第三方共享模块被替换，也允许建项目链接错指体检。人工验收还会将包含已发布写入者的正确 README 判错。
- 核对依据　.github/workflows/tests.yml:42、tests/test_install_skills.py:23、tests/test_manifest_consistency.py:50、scripts/validate_commands.py:49、tests/paper-init/README.md:68、tests/paper-init/skeleton_checker.py:90、skills/paper-init/WORKFLOW.md:164、skills/_shared/workflows.yaml:84

### 契约兼容

**范围内未发现**（已实跑）

- 操作与环境　python3 -B /private/tmp/paper-tutor-health-E364acUa/behavior-work/replay.py 在已有项目的 .codex/skills 保留根目录历史留痕和配置，升级标签后的 b825c16 安装并校对原始字节。
- 输入　v0.1.8:tests/paper-help/fixtures/.paper/usage-trace.md 的 863 字节原件，含学科和引用偏好的 project.paper.yaml 样本。
- 预期　安装器只处理技能目录，已有项目配置与 .paper/ 记录继续保留。
- 预期出处　README.md:75、docs/command-consolidation.md:23
- 观察　b825c16 安装升级后，项目根的使用留痕、项目信息文件均与升级前逐字节相同。
- 核对依据　README.md:75、docs/command-consolidation.md:23、tests/paper-help/fixtures/.paper/usage-trace.md:1、scripts/install_skills.py:57

### 中断与重试

**范围内未发现**（已实跑）

- 操作与环境　python3 -B /private/tmp/paper-tutor-health-E364acUa/behavior-work/replay.py 在当前安装重复执行，再对来自 b825c16 的 25 个旧包目录，在移入第四个新包 paper-check 时注入一次 OSError，解除故障后重跑同一 CLI。
- 输入　安装器认可的标签后真实旧包，当前安装中的用户笔记，另有独立技能。
- 预期　暂存或移动失败会恢复原包，重试后正常产生五个公开入口并保留原备份。
- 预期出处　scripts/install_skills.py:67、scripts/install_skills.py:93、docs/command-consolidation.md:37
- 观察　首次重装将本地笔记保存在备份，独立技能保持原样。移动中断后全部原目录名和文件内容与事前相符，重试退出 0。重试生成的备份完整，目标内容与全新安装相同。
- 核对依据　scripts/install_skills.py:67、scripts/install_skills.py:86、scripts/install_skills.py:93、tests/test_install_skills.py:106、docs/command-consolidation.md:37

### 存量数据迁移与恢复

**发现问题**（已实跑）

- 操作与环境　python3 -B /private/tmp/paper-tutor-health-E364acUa/behavior-work/replay.py 对 git archive v0.1.8 skills 与 git archive b825c16 skills 分别按旧 README 复制全部子目录；运行现行安装器的预检及正式升级，并比较目录与内容散列。
- 输入　v0.1.8 正式标签 b272d4e 与正式标签后、五入口合并前的 b825c16，二者原有公开 SKILL.md 各 24 份。
- 预期　本套件旧版应在备份后升级成五个公开入口，冲突的第三方保留。
- 预期出处　README.md:73、CHANGELOG.md:36、docs/command-consolidation.md:29
- 观察　v0.1.8 的预检和正式安装均在最先检查的 paper-abstract 退出 1，原 24 个入口保留。标签后 b825c16 的预检依据字段已经存在，正式升级成功。
- 维护影响　按上一正式版本说明安装的用户无法从 README 的安装器路径升级到五入口。
- 迁移前数据　两组输入都从本地 Git 对象提取。正式标签的技能头只有 name 和 description，之后 f5460b7 才增加了归属检测需要的 displayName 与 summary。
- 升级后的核对结果　v0.1.8 的目标逐文件无改动，无备份目录；b825c16 返回 0 并出现五个正确公开入口。
- 恢复结果或恢复约定　正式标签在预检退出，尚未走到备份或恢复。成功对照的 b825c16 全部旧目录与备份逐文件相同；移动失败后的重试另行验证。
- 核对依据　README.md:73、CHANGELOG.md:36、scripts/install_skills.py:29、scripts/install_skills.py:60、tests/test_install_skills.py:27、docs/command-consolidation.md:24

### 失败可诊断性

**范围内未发现**（已实跑）

- 操作与环境　python3 -B /private/tmp/paper-tutor-health-E364acUa/behavior-work/replay.py 使用已有第三方 paper-write 的目标，真实执行首次安装并从标准错误定位冲突。
- 输入　含自有名称与说明的第三方 paper-write/SKILL.md，和来自可识别旧版的其他包。
- 预期　同名冲突应在任何改动前中止，错误指明冲突位置。
- 预期出处　README.md:73、scripts/install_skills.py:60
- 观察　CLI 退出 1，错误包含完整目标 paper-write 路径；全部目标目录、文件内容保持原样，未创建备份。
- 调用方看到的失败信号　标准错误为 Installation stopped: Unrecognized or symlinked package, left untouched，退出码 1。
- 依据提示或日志能定位到的位置　提示直接给出临时宿主内的 .codex/skills/paper-write。
- 核对依据　README.md:73、scripts/install_skills.py:60、scripts/install_skills.py:113、tests/test_install_skills.py:83


### 专项核对

本轮选定 1 项检查范围，完整核对 0 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 行为验证 | 快速开始的安装、升级与 /paper-help 建项目 | 部分已查 | 最小运行可复现：本轮离线使用临时宿主目录，没有在新开的实际宿主会话发送命令。菜单刷新、确认前零创建及确认后的项目骨架尚待端到端验证。 |

## 行为验证

**检查结果**　发现问题

**入口**　/paper-check 引用核验、人工回填与报告留存

**选取依据**　README 列出的主用途。核对用户可依赖的文献核验状态与报告中的证据。

### 最小运行可复现

**范围内未发现**（已实跑）

- 操作与环境　在 ec3e141 的独立 Git 副本，以 Python 3.11.9 调用 verify.run，真实经过解析、fetch_batch、路由、客户端、判定与三种报告。HTTP opener 只返回确定性本地响应，时间可固定。
- 输入　两条互异的中文 DOI，注册机构 ISTIC，获取题录均返回 404。
- 预期　每条待人工核对，摘要可定位 HTML、Markdown、JSON。
- 预期出处　skills/paper-verify/WORKFLOW.md:23
- 观察　两条均 PENDING_MANUAL，三个实际输出文件存在。原顺序回填后只有确认的甲升级为 VERIFIED。
- 核对依据　skills/paper-verify/WORKFLOW.md:46、skills/paper-verify/scripts/verify.py:105、skills/paper-verify/scripts/verify.py:162

### 业务行为符合约定

**发现问题**（已实跑）

- 操作与环境　在 ec3e141 的独立 Git 副本，以 Python 3.11.9 调用 verify.run，真实经过解析、fetch_batch、路由、客户端、判定与三种报告。HTTP opener 只返回确定性本地响应，时间可固定。
- 输入　先手工确认甲，再调换甲乙顺序重用旧 JSON。独立输入 10.5281/zenodo.12345，前缀答复 DataCite，OpenAlex 回 404；测试不判断该 DOI 在现实中是否存在。
- 预期　人工确认只属于原文献。没有完整 DOI 的注册机构否定证据，应待人工核对。
- 预期出处　skills/paper-verify/WORKFLOW.md:14、skills/paper-verify/WORKFLOW.md:27
- 观察　顺序调换后 r1 的乙被标 VERIFIED，甲退回 PENDING_MANUAL。DataCite 样例只发起 doi.org/ra/10.5281 与 OpenAlex 两个请求，报告却写注册机构 DataCite 查无此文并标 NOT_FOUND。
- 维护影响　未经人工核实的条目可被放行，辅助库缺记录的文献也可能被读者误判为不存在。
- 核对依据　skills/paper-verify/scripts/verify.py:65、skills/paper-verify/scripts/verify.py:139、skills/paper-verify/scripts/parse_refs.py:204、skills/_shared/paper_shared/datasources/routing.py:25、skills/paper-verify/scripts/judge.py:160、skills/paper-verify/WORKFLOW.md:27

### 回归验证有效

**发现问题**（仅静态核对）

- 操作与环境　对照实际 CI 收集及核验、DOI 路由、断点测试的输入与断言。
- 输入　同一条前后移位、非 arXiv 的 DataCite DOI、同分钟两个报告、跨分钟续验。
- 预期　错绑、无注册机构证据的否定、报告覆盖、重复查询已完成项均应被回归断言捕获。
- 预期出处　skills/paper-verify/WORKFLOW.md:14、skills/paper-verify/WORKFLOW.md:27、skills/paper-verify/WORKFLOW.md:133
- 观察　人工回填用例仅造 r1；DataCite 测试只验路由；断点用例直接给引擎同一个固定 state.json，未走公开脚本生成文件名的分支。全套离线测试通过，而上述问题均可在当前代码复现。
- 关联用例或检索范围　tests/paper-verify/test_verify.py:64、tests/datasources/test_routing.py:79、tests/datasources/test_batch.py:94、tests/paper-verify/test_judge.py:200
- 维护影响　现有绿灯无法证明核验结论身份、证据与报告留存符合契约。
- 核对依据　tests/paper-verify/test_verify.py:64、tests/datasources/test_routing.py:79、tests/datasources/test_batch.py:94、tests/paper-verify/test_judge.py:200、.github/workflows/tests.yml:42

### 中断与重试

**发现问题**（已实跑）

- 操作与环境　在 ec3e141 的独立 Git 副本，以 Python 3.11.9 调用 verify.run，真实经过解析、fetch_batch、路由、客户端、判定与三种报告。HTTP opener 只返回确定性本地响应，时间可固定。 固定第一次核验时间，落盘第一个检查点后抛出受控中断；下一分钟以相同文献重跑并记录触发的查询。另在同一分钟依次核验甲、乙。
- 输入　甲乙两个 DOI，一分钟内完成两次独立核验，以及 10:09 中断、10:10 重试同一组。
- 预期　两次独立核验各有一套报告；同一任务重试时跳过已保存在进度文件的条目。
- 预期出处　skills/paper-verify/WORKFLOW.md:133、skills/paper-verify/WORKFLOW.md:148
- 观察　不同输入的三种报告路径完全相同且内容被替换。同一输入跨分钟重跑后 r1 和 r2 均重新查询，记录 done=[r1] 的旧进度仍在。默认缓存设置下仍再次发出两条题录请求。
- 维护影响　前一次的报告链接显示后一次的结果，中断后重复提交已经完成的查询。
- 核对依据　skills/paper-verify/scripts/verify.py:117、skills/paper-verify/scripts/verify.py:163、skills/_shared/paper_shared/datasources/batch.py:227、skills/paper-verify/WORKFLOW.md:133


### 专项核对

本轮选定 1 项检查范围，完整核对 1 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 行为验证 | /paper-check 引用核验、人工回填与报告留存 | 已查 |  |

## 治理计划

本轮选定 6 项检查范围，完整核对 5 项。

| 检查项 | 模块或入口 | 核对情况 | 原因 |
| --- | --- | --- | --- |
| 必要文档 | 新接手者的安装、测试、发版与宿主开发指引 | 已查 |  |
| 架构图 | 五入口路由及 WorkBuddy 专家包的组成 | 已查 |  |
| 目录结构 | 五个技能入口、测试发现与 WorkBuddy 两种分发包 | 已查 |  |
| 代码异味 | 安装升级及 WorkBuddy 两个打包器 | 已查 |  |
| 行为验证 | 快速开始的安装、升级与 /paper-help 建项目 | 部分已查 | 最小运行可复现：本轮离线使用临时宿主目录，没有在新开的实际宿主会话发送命令。菜单刷新、确认前零创建及确认后的项目骨架尚待端到端验证。 |
| 行为验证 | /paper-check 引用核验、人工回填与报告留存 | 已查 |  |

本轮按以下顺序执行 11 项。

### 1. 防止人工确认套用到另一条引用

- **优先理由**　影响核验的可信度，在真实解析、判定及报告链中已复现。
- **维护影响**　只调换参考文献次序，就会把原本未获人工确认的文献标记为已核实。
- **核对依据**　skills/paper-verify/scripts/verify.py:65、skills/paper-verify/scripts/verify.py:139、skills/paper-verify/scripts/parse_refs.py:204、skills/paper-verify/WORKFLOW.md:14、tests/paper-verify/test_verify.py:64
- **目标与范围**　限定核验编排、必要的回填说明及回归用例。
- **改前基线**　原顺序甲、乙，仅确认甲时结果正确。交换顺序后 VERIFIED 转到乙，两份输入指纹不同。
- **执行步骤**　在应用回填前验证条目身份或输入匹配；对于缺少可靠身份信息的旧报告给出可操作提示。保留与原输入匹配的合法回填。
- **验收方法**　原顺序的甲仍获确认；交换、增删、换 DOI 时乙不能被放行。匹配不了就提示用户复核；JSON 与人读报告一致。
- **回退办法**　保存当前核验编排、说明与用例的改前状态；必要时逐文件恢复并重放甲乙对照。

### 2. 收紧 DataCite 条目的查无此文判定

- **优先理由**　同一份报告的证据链与面向读者的否定结论直接冲突。
- **维护影响**　仅辅助来源未收录就显示注册机构已查无此文，易使研究者丢弃一条仍应复核的引用。
- **核对依据**　skills/paper-verify/WORKFLOW.md:27、skills/_shared/paper_shared/datasources/routing.py:25、skills/paper-verify/scripts/judge.py:160、tests/datasources/test_routing.py:79、tests/paper-verify/test_judge.py:200
- **目标与范围**　仅改核验的证据判据、相关用例及文案。
- **改前基线**　本地 HTTP 固定响应下，前缀返回 DataCite，OpenAlex 404。全程未查询 DataCite 的完整 DOI 记录，JSON 报 NOT_FOUND。
- **执行步骤**　区分前缀识别、辅助源未命中、权威方对完整 DOI 的明确否定；核对 Crossref、中文 DOI 和网络失败既有分支。
- **验收方法**　DataCite 仅辅助源未命中时转待人工核对；确有权威否定、已命中与网络失败的对照例各保留正确状态。
- **回退办法**　恢复判定与测试的改前版本，重放同一组状态与报告证据链。

### 3. 修正安装器对旧版本和第三方目录的归属判断

- **优先理由**　既有安装与其他消费者的资产同时受影响。实际发行标签和外部共享目录分别提供正反样例。
- **维护影响**　旧用户无法按公开说明升级；合法的其他技能依赖可能被移入备份，原路径上的调用中断。
- **核对依据**　README.md:75、docs/command-consolidation.md:24、scripts/install_skills.py:20、scripts/install_skills.py:55、tests/test_install_skills.py:23、tests/test_install_skills.py:59
- **目标与范围**　改 install_skills.py 的归属预检与安装回归，用正式标签的必要特征和真实第三方反例；提醒手工修改过或身份不明目录的处理方式。
- **改前基线**　v0.1.0～v0.1.8 预检均退出 1；实际升级 v0.1.0 和 v0.1.8 均保留原文件但无法升级；第三方 _shared 样本则被替换。
- **执行步骤**　以可信旧版身份信息识别本套件；依据不足时在写入前停止；保留原有备份、预览与失败恢复语义。
- **验收方法**　预检覆盖正式历史标签；从 v0.1.0/v0.1.8 升级到恰好五个入口并逐文件核对备份；第三方样本仍原位可读，回滚与重复安装通过。
- **回退办法**　只回退安装器及其用例，重放三类样例；所有操作均在临时宿主目录。

### 4. 分别标识独立核验报告与同一任务的检查点

- **优先理由**　故障同时涉及用户可读的研究记录及远端查询，已有固定时钟和中断样例。
- **维护影响**　前一次报告被覆盖，历史链接内容变更；隔一分钟重试时重复查询已保存的结果。
- **核对依据**　skills/paper-verify/scripts/verify.py:117、skills/paper-verify/scripts/verify.py:163、skills/paper-verify/WORKFLOW.md:133、skills/_shared/paper_shared/datasources/batch.py:227、tests/datasources/test_batch.py:92
- **目标与范围**　限核验报告命名、进度文件查找及关联校验，补核验入口层的重试测试；必要时同步核验流程的操作说明。
- **改前基线**　同一输出目录、同一分钟的两批输入共用 JSON/Markdown/HTML 路径，前一套消失；10:09 已保存 r1，10:10 重跑仍查询 r1、r2。
- **执行步骤**　独立创建每次报告，恢复任务按同一输入或显式续验标识找到可信进度；避免冲突时把其他任务证据混入。
- **验收方法**　同分钟两次产生各自三份可读报告；跨分钟按同一输入重试不重复查询已保存的 r1；不同输入的状态不会误用。
- **回退办法**　恢复核验运行标识和进度读取的改前代码与测试，在临时目录重放相同的固定时间样例。

### 5. 在安装示例中明确项目级目标相对哪个目录

- **优先理由**　首次项目安装即受影响，预检和安装的实际落点均已重放。
- **维护影响**　按说明从临时源码根直接代入表中相对路径，会把整套装进待清理的临时仓库。安装器正常返回成功，研究项目依然没有技能。
- **核对依据**　README.md:56、README.md:61、README.md:63、README.md:67、README.en.md:51、scripts/install_skills.py:41
- **目标与范围**　改中英文 README 的项目级示例和确认安装路径的提示，保持用户级示例有效。
- **改前基线**　从临时克隆根传 .codex/skills，Target 显示克隆目录；传研究项目绝对路径才装到目标项目。两次都是 5 个入口。
- **执行步骤**　给出从克隆目录也能准确指向研究项目的写法，并要求核对 dry-run 打印的 Target。
- **验收方法**　从临时克隆照抄项目级示例，确认 5 个入口均在独立研究项目内；清理克隆后仍可找到。
- **回退办法**　撤回两份 README 的对应段落，保留其他改动；在临时目录重放。

### 6. 统一 WorkBuddy 包的必填元数据校验

- **优先理由**　正式资料齐全，但同一份缺字段输入已让两条官方命令返回相反结果。
- **维护影响**　修改市场资料时直接运行推荐的专家打包命令，可能生成缺少英文说明的 ZIP。
- **核对依据**　scripts/package_workbuddy.py:98、scripts/package_workbuddy_expert.py:101、tests/test_workbuddy_expert.py:56、tests/test_workbuddy_package.py:33、https://open.workbuddy.cn/docs/skill
- **目标与范围**　限两处打包器的共用字段校验和两个生成入口的负例测试；保留各自 ZIP 布局与发现入口。
- **改前基线**　在临时目录移除 paper-check 的 description_en，独立包拒绝打包，专家包仍写出缺字段 ZIP。
- **执行步骤**　复用现有必填字符串校验，对专家包中每个技能应用同一规则。
- **验收方法**　完整资料仍产出五个单技能包和一个五入口专家包；缺字段或空值时两条命令均在写出不合格包前指出哪个字段缺失。
- **回退办法**　恢复两处打包器和新增用例的改前状态，在临时目录重建两种 ZIP 比对。

### 7. 统一发布门并补全新版本的同步清单

- **优先理由**　当开发者发下个版本时会实质受阻；隔离演练有修正对照。
- **维护影响**　照现有步骤升级版本会被五个入口和两条打包命令拦下。不同手册还会让贡献者对量化评估是否必须作出相反决定。
- **核对依据**　README.md:120、CLAUDE.md:116、CLAUDE.md:117、CLAUDE.md:151、CONTRIBUTING.md:42、tests/README.md:26、skills/paper-check/SKILL.md:6、tests/test_manifest_consistency.py:47、scripts/package_workbuddy_expert.py:104、scripts/extract_changelog_notes.py:1
- **目标与范围**　改发版手册与冲突的贡献、测试和评估说明，集中当前发布口径、列全五个版本字段以及实际人工/自动检查。
- **改前基线**　只按文档改根清单、两个 README、共享 VERSION 与 CHANGELOG，插件测试 38 项通过，但五个 SKILL.md 的版本断言失败、两个打包器均拒绝；补齐后 43 项通过、两种包均能生成。
- **执行步骤**　集中三项现行发布条件，区分可选量化与人工检查；列全五入口的同步位置，并校对 smoke 与构建验证入口。
- **验收方法**　在隔离副本按文档演练下一补丁版本，五入口及插件版本断言、两个打包器通过；同一维护者从各手册查到相同的必做/可选条件。
- **回退办法**　恢复这些文档的相关章节；验证实际代码与真实项目版本没有被演练改动。

### 8. 更新核验维护和跨宿主验收的入口说明

- **优先理由**　可观察失败且有仓库已经提供的入口，修复范围很小。
- **维护影响**　按交接手册启动在线冒烟只会收到零用例，完全没有执行探测。
- **核对依据**　CLAUDE.md:25、tests/datasources/smoke_real_api.py:4、tests/datasources/smoke_real_api.py:38、tests/datasources/smoke_real_api.py:161、.github/workflows/tests.yml:42、CLAUDE.md:62、skills/_shared/paper_shared/datasources/routing.py:29、skills/paper-verify/scripts/judge.py:106、tests/paper-verify/test_judge.py:247、CLAUDE.md:137、tests/跨宿主验证清单.md:54、tests/跨宿主验证清单.md:151、skills/_shared/workflows.yaml:482
- **目标与范围**　调整实际引用错误命令的维护说明，保留普通 CI 的离线运行方式。 同步同一指引内 ISTIC 先取题录、无命中再转人工的说明。 同步当前跨宿主清单所指的命令与能力登记位置，保留历史记录。
- **改前基线**　对文档中的 pytest 命令本地执行，退出 5、no tests ran；脚本直接执行才进入 main。 同一开发指引写 ISTIC 径直转人工，而现有代码和用例覆盖先取题录及未命中的分支。 当前维护指南还引向仍以 /paper-verify 为测试入口的历史清单。
- **执行步骤**　将手工在线探测写为 python3 tests/datasources/smoke_real_api.py，标明其成功信号与网络前提。 将当前宿主验收和已有的历史验收留档区分。
- **验收方法**　跟随说明能进入脚本 main 并尝试调用探测；可用本地测试替身识别已进入探测，离线 pytest 不含真实 API。 对照 ISTIC 在取得题录与未取得题录时的两种结果。 从新维护说明沿 /paper-check 引用核验 可走到所需流程并找到现行留痕位置。
- **回退办法**　恢复说明中的旧命令，核对常规测试入口不受影响。

### 9. 修复流转说明中的旧 SKILL.md 路径

- **优先理由**　公开的已安装包有实际断路，重建和解压均可复查。
- **维护影响**　从安装包查目录创建规则和筛选退出码时，说明指向已撤下的内部技能入口。
- **核对依据**　skills/paper-init/WORKFLOW.md:135、skills/paper-daily/WORKFLOW.md:160、skills/paper-screen/references/纳排标准与排除理由码.md:30、skills/paper-screen/WORKFLOW.md:75、skills/README.md:7、tests/test_workbuddy_package.py:63
- **目标与范围**　改 paper-init、paper-screen 中当前仍供操作的引用，并检验安装布局与两种 WorkBuddy 包的指向。
- **改前基线**　两个旧路径在当前源码与 6 个 ZIP 均缺失；相应 WORKFLOW.md 中的规定仍在。
- **执行步骤**　使用现有工作流文件的可解析相对链接，并在打包已有的链接校验里覆盖它们。
- **验收方法**　从公开入口可点达 paper-daily 的目录约定与 paper-screen 的退出码规则，六个 ZIP 解压后仍可定位。
- **回退办法**　恢复两处引用和对应用例，重建并对照改前包。

### 10. 让建项目验收按实际意图和发布清单判断

- **优先理由**　本次最常用的首个入口有可复现的回归缺口。
- **维护影响**　入口行指错时现有测试全绿，按手工验收又会把正确列出已发布任务的 README 判错。
- **核对依据**　skills/paper-help/SKILL.md:18、tests/test_manifest_consistency.py:41、tests/paper-init/README.md:68、skills/paper-init/WORKFLOW.md:164、skills/_shared/workflows.yaml:76
- **目标与范围**　调整建项目的手工用例和入口路由回归；正常入口的当前路由正确。
- **改前基线**　只交换建项目与体检的目标，validate_commands 与 995 项测试仍通过；手工清单仍要求当前无发布能力。
- **执行步骤**　把两种意图对应的流程分别断言；写入者按 workflows.yaml 中的实际发布状态生成预期。
- **验收方法**　真实映射继续通过；交换路径的隔离副本触发失败；已发布与未发布各取一项核对手工清单。
- **回退办法**　回退测试和验收文档并重放同一对照样例。

### 11. 修正模板检查器对离线与命名样式模板的误报

- **优先理由**　公开的工具在仓库当前模板上退出 1，与流程约定可直接比对。
- **维护影响**　自检器要求离线模板加载 CDN，也把允许的语义样式类报错。展开报告模板维护时，红灯无法指向应修位置。
- **核对依据**　skills/_shared/scripts/check_templates.py:27、skills/_shared/scripts/check_templates.py:35、skills/paper-figure/WORKFLOW.md:119、skills/paper-figure/WORKFLOW.md:101、skills/paper-screen/WORKFLOW.md:91、skills/paper-style/WORKFLOW.md:106、skills/_shared/references/报告组件库.md:23
- **目标与范围**　限共享模板检查器及其针对不同模板契约的验证，不改离线模板的设计。
- **改前基线**　当前检查器扫描 16 个目录，通过 13 个；figure 报缺 CDN/插件/JS，screen 与 style 报缺两个固定 class/样例。
- **执行步骤**　按各流程约定判定离线、共享样式、组件语义和样例适用范围；对确实没有约定样例的模板不虚报缺包。
- **验收方法**　合法的单文件离线 figure 和允许的命名样式不再误报；故意添加外部依赖或破坏明确必备结构的临时反例必须失败。
- **回退办法**　仅还原检查器和对应用例，重跑 16 个模板以比对基线。

## 执行复核

### 1. 防止人工确认套用到另一条引用

**结果**　通过

**实际改动**　核验脚本按解析后的 DOI、标题、作者、年份及刊物等字段唯一匹配人工记录，判定仅认布尔真

**结构信号增量对照**

- skills/paper-verify/scripts/verify.py，run 的 long_method 为 removed
- skills/paper-verify/scripts/judge.py，judge 的 long_method 为 increased

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 结构 | 比较 Git 初检快照和最终工作区，沿正常入口核对实现及回归断言 | 直接覆盖原失败的边界，现有入口与分发结构继续可用 | 核验脚本按解析后的 DOI、标题、作者、年份及刊物等字段唯一匹配人工记录，判定仅认布尔真 | 通过 |
| 行为 | 真实解析、取证和报告链重放甲乙调序。再验证删除、改 DOI、重复以及字符串 false | 原顺序的甲仍获确认；交换、增删、换 DOI 时乙不能被放行。匹配不了就提示用户复核；JSON 与人读报告一致。 | 甲在原顺序和新顺序都为 VERIFIED，乙仍待人工核对。身份不明的回填有提示，字符串 false 不升级 | 通过 |

### 2. 收紧 DataCite 条目的查无此文判定

**结果**　通过

**实际改动**　六态判定要求 Crossref 注册机构实际执行完整 DOI 查找并返回未命中。DataCite 保留已有辅助查询

**结构信号增量对照**

- skills/paper-verify/scripts/judge.py，judge 的 long_method 为 increased

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 结构 | 比较 Git 初检快照和最终工作区，沿正常入口核对实现及回归断言 | 直接覆盖原失败的边界，现有入口与分发结构继续可用 | 六态判定要求 Crossref 注册机构实际执行完整 DOI 查找并返回未命中。DataCite 保留已有辅助查询 | 通过 |
| 行为 | 以 DOI 前缀注册 DataCite、OpenAlex 404 的固定 HTTP 响应走实际核验入口，并运行六态测试 | DataCite 仅辅助源未命中时转待人工核对；确有权威否定、已命中与网络失败的对照例各保留正确状态。 | DataCite 只凭辅助源未命中时为 PENDING_MANUAL。Crossref 注册机构未命中用例仍为 NOT_FOUND | 通过 |

### 3. 修正安装器对旧版本和第三方目录的归属判断

**结果**　通过

**实际改动**　安装预检按正式历史文件指纹、当前套件标识及已安装共享目录标记判断归属

**结构信号增量对照**

- scripts/install_skills.py，install 的 long_method 为 increased、owned 的 bumpy_road 为 added

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 结构 | 比较 Git 初检快照和最终工作区，沿正常入口核对实现及回归断言 | 直接覆盖原失败的边界，现有入口与分发结构继续可用 | 安装预检按正式历史文件指纹、当前套件标识及已安装共享目录标记判断归属 | 通过 |
| 行为 | 从正式 v0.1.0 至 v0.1.8 和 v0.2.0 的 Git 归档逐次执行预检和升级，重放第三方目录样例 | 预检覆盖正式历史标签；从 v0.1.0/v0.1.8 升级到恰好五个入口并逐文件核对备份；第三方样本仍原位可读，回滚与重复安装通过。 | 十个标签预检保持目标不变，升级成功且备份字节一致。第三方 _shared 原位保留。迁移和回滚测试通过 | 通过 |

### 4. 分别标识独立核验报告与同一任务的检查点

**结果**　通过

**实际改动**　报告按运行分配独立路径，断点按输入与缓存模式持久化。查询结束的引用即时写检查点，独占锁保护同一任务

**结构信号增量对照**

- skills/paper-verify/scripts/verify.py，run 的 long_method 为 removed
- skills/_shared/paper_shared/datasources/batch.py，BatchEngine._assemble 的 complex_method 为 decreased、BatchEngine._assemble 的 long_method 为 removed、BatchEngine._run_with_injected 的 bumpy_road 为 removed、BatchEngine.run 的 bumpy_road 为 added、BatchEngine.run 的 complex_method 为 added

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 结构 | 比较 Git 初检快照和最终工作区，沿正常入口核对实现及回归断言 | 直接覆盖原失败的边界，现有入口与分发结构继续可用 | 报告按运行分配独立路径，断点按输入与缓存模式持久化。查询结束的引用即时写检查点，独占锁保护同一任务 | 通过 |
| 行为 | 固定时钟运行两批报告。在取证保存首条后中断，再于下一分钟恢复并记录查询。另重放旧断点与锁测试 | 同分钟两次产生各自三份可读报告；跨分钟按同一输入重试不重复查询已保存的 r1；不同输入的状态不会误用。 | 两套 JSON、Markdown、HTML 都在，第一套保持原字节。跨分钟只请求 r2，结束后移除检查点。同一任务同时写入时第二个进程需等待前一次结束 | 通过 |

### 5. 在安装示例中明确项目级目标相对哪个目录

**结果**　通过

**实际改动**　中英文 README 以研究项目为项目级路径基准，增加绝对路径和 Target 核对

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 交接 | 从临时源码目录逐份复制 README 中的预览和安装命令，把占位路径换成独立研究项目 | 从临时克隆照抄项目级示例，确认 5 个入口均在独立研究项目内；清理克隆后仍可找到。 | 两份命令预览均打印准确目标，正式安装各生成五入口。临时源码目录内无 .codex/skills | 通过 |

### 6. 统一 WorkBuddy 包的必填元数据校验

**结果**　通过

**实际改动**　两个构建器共用 skill_metadata 对市场字段和版本检查。独立包生成前完成全套元数据验证

**结构信号增量对照**

- scripts/package_workbuddy_expert.py，build 的 complex_method 为 decreased、build 的 deep_nested_logic 为 removed、build 的 long_method 为 decreased

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 结构 | 比较 Git 初检快照和最终工作区，沿正常入口核对实现及回归断言 | 直接覆盖原失败的边界，现有入口与分发结构继续可用 | 两个构建器共用 skill_metadata 对市场字段和版本检查。独立包生成前完成全套元数据验证 | 通过 |
| 行为 | 以同一份市场资料分别测试删除英文简介、设为空白和资料完整三种结果 | 完整资料仍产出五个单技能包和一个五入口专家包；缺字段或空值时两条命令均在写出不合格包前指出哪个字段缺失。 | 两种构建器在缺失或空白时均指出 paper-check.description_en，并在创建输出目录前退出。完整资料生成五个独立包和一个专家包 | 通过 |

### 7. 统一发布门并补全新版本的同步清单

**结果**　通过

**实际改动**　发版步骤涵盖五份入口版本，明确自动检查与人工核对，其他手册引用统一发布门

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 交接 | 在隔离副本照 CLAUDE.md 模拟升级到 v0.2.1，并运行清单检查、两种 WorkBuddy 打包用例和版本说明提取 | 在隔离副本按文档演练下一补丁版本，五入口及插件版本断言、两个打包器通过；同一维护者从各手册查到相同的必做/可选条件。 | 95 项发版与分发检查通过，两个打包入口生成对应 ZIP，CHANGELOG 提取到预期摘要 | 通过 |

### 8. 更新核验维护和跨宿主验收的入口说明

**结果**　通过

**实际改动**　CLAUDE.md 记录正确冒烟入口和 ISTIC 路由，跨宿主清单增加当前公开入口与登记位置

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 交接 | 提取维护说明的命令，用本地测试替身确认执行进入 main 的网络探测。核对中文 DOI 的命中与未命中用例，核对当前入口清单 | 跟随说明能进入脚本 main 并尝试调用探测；可用本地测试替身识别已进入探测，离线 pytest 不含真实 API。 对照 ISTIC 在取得题录与未取得题录时的两种结果。 从新维护说明沿 /paper-check 引用核验 可走到所需流程并找到现行留痕位置。 | 直接脚本进入探测，ISTIC 有题录按常规核验，无题录转人工。当前跨宿主地址指向五入口及 workflows.yaml | 通过 |

### 9. 修复流转说明中的旧 SKILL.md 路径

**结果**　通过

**实际改动**　建项目和筛选的说明链接到真实内部 WORKFLOW.md

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 交接 | 本地重建两种分发格式共六个 ZIP，逐个检查新相对引用和目标成员 | 从公开入口可点达 paper-daily 的目录约定与 paper-screen 的退出码规则，六个 ZIP 解压后仍可定位。 | 六个包均通过 CRC，内含两处新引用及实际流程，发现入口数量符合各自约定 | 通过 |

### 10. 让建项目验收按实际意图和发布清单判断

**结果**　通过

**实际改动**　建项目清单按已发布能力判定写入者。结构测试绑定三个意图和实际路径

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 结构 | 比较 Git 初检快照和最终工作区，沿正常入口核对实现及回归断言 | 直接覆盖原失败的边界，现有入口与分发结构继续可用 | 建项目清单按已发布能力判定写入者。结构测试绑定三个意图和实际路径 | 通过 |
| 行为 | 在临时副本交换 paper-help 的建项目和环境体检路由，仅运行新增断言。再从正常工作区运行相同用例 | 真实映射继续通过；交换路径的隔离副本触发失败；已发布与未发布各取一项核对手工清单。 | 正常版本通过。变异副本明确因两个意图接反而失败。手工清单中 topic/ 的示例与发布状态一致 | 通过 |

### 11. 修正模板检查器对离线与命名样式模板的误报

**结果**　通过

**实际改动**　模板校验按流程区分单文件离线和共享 Tailwind 的要求，识别命名的四层样式。

| 验收 | 实际操作 | 预期 | 观察结果 | 结论 |
| --- | --- | --- | --- | --- |
| 结构 | 比较 Git 初检快照和最终工作区，沿正常入口核对实现及回归断言 | 直接覆盖原失败的边界，现有入口与分发结构继续可用 | 模板校验按流程区分单文件离线和共享 Tailwind 的要求，识别命名的四层样式。 | 通过 |
| 行为 | 运行模板校验，再在样本中加入外部 CDN 或破坏一层命名样式 | 合法的单文件离线 figure 和允许的命名样式不再误报；故意添加外部依赖或破坏明确必备结构的临时反例必须失败。 | 全量 16/16 通过。两个故意破坏的反例均被断言发现 | 通过 |

## 维护导读

### 调整引用人工回填与证据判定

- **当前入口**　skills/paper-verify/scripts/verify.py::_load_manual
- **受影响的调用方**　skills/paper-check/SKILL.md 的引用核验分支通过 paper-verify/WORKFLOW.md 调用 verify.py，再调用 judge.judge 并向三个视图写入同一条目的状态。
- **核对依据**　skills/paper-check/SKILL.md:18、skills/paper-verify/WORKFLOW.md:41、skills/paper-verify/scripts/verify.py::_load_manual、skills/paper-verify/scripts/judge.py::judge

自查步骤

1. 以本轮甲乙和 DataCite 对照从 verify.run 重放。分别核对每项 DOI、人工注记、状态以及 evidence.queries。
2. 相同输入对照应保持正常回填；移位后不应升级未经确认的条目，未取得注册机构对完整 DOI 的否定时应保持待人工核对。

## 本轮复检依据

初检工作区　sha256:c5e89c8d1a9f8e1f6bd70ceec17936bc97ab3ba32be7db26f6e25583cb460328

交付工作区　sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad

交付版本核对文件　.agents/plugins/marketplace.json、.claude-plugin/marketplace.json、.claude-plugin/plugin.json、.codex-plugin/plugin.json、.github/workflows/release.yml、.github/workflows/tests.yml、.gitignore、AGENTS.md、CHANGELOG.md、CLAUDE.md、CONTRIBUTING.md、README.en.md、README.md、docs/command-consolidation.md、docs/prd/paper-tutor-skills-prd-v1.md、docs/workbuddy-publishing.md、evals/README.md、packaging/workbuddy/agents/paper-tutor.md、packaging/workbuddy/expert.json、scripts/extract_changelog_notes.py、scripts/install_skills.py、scripts/legacy_install_fingerprints.json、scripts/package_workbuddy.py、scripts/package_workbuddy_expert.py、scripts/validate_commands.py、scripts/workbuddy_metadata.json、skills/README.md、skills/_shared/README.md、skills/_shared/VERSION、skills/_shared/commands.yaml、skills/_shared/paper_shared/datasources/__init__.py、skills/_shared/paper_shared/datasources/batch.py、skills/_shared/paper_shared/datasources/clients/arxiv.py、skills/_shared/paper_shared/datasources/clients/doi_meta.py、skills/_shared/paper_shared/datasources/clients/openalex.py、skills/_shared/paper_shared/datasources/routing.py、skills/_shared/references/报告组件库.md、skills/_shared/scripts/check_templates.py、skills/_shared/workflows.yaml、skills/paper-check/SKILL.md、skills/paper-daily/WORKFLOW.md、skills/paper-figure/WORKFLOW.md、skills/paper-figure/references/报告样式模板.html、skills/paper-help/SKILL.md、skills/paper-init/WORKFLOW.md、skills/paper-research/SKILL.md、skills/paper-screen/WORKFLOW.md、skills/paper-screen/references/报告样式模板.html、skills/paper-screen/references/纳排标准与排除理由码.md、skills/paper-style/WORKFLOW.md、skills/paper-style/references/报告样式模板.html、skills/paper-submit/SKILL.md、skills/paper-verify/WORKFLOW.md、skills/paper-verify/scripts/judge.py、skills/paper-verify/scripts/parse_refs.py、skills/paper-verify/scripts/report.py、skills/paper-verify/scripts/report_html.py、skills/paper-verify/scripts/verify.py、skills/paper-write/SKILL.md、tests/README.md、tests/datasources/fakes.py、tests/datasources/smoke_real_api.py、tests/datasources/test_batch.py、tests/datasources/test_routing.py、tests/paper-init/README.md、tests/paper-verify/test_judge.py、tests/paper-verify/test_verify.py、tests/test_install_skills.py、tests/test_manifest_consistency.py、tests/test_plugin_manifest.py、tests/test_release_notes.py、tests/test_workbuddy_expert.py、tests/test_workbuddy_package.py、tests/跨宿主验证清单.md

**人工核验结论只对应同一篇文献**　在独立副本运行 verify_replay.py 的 same 和 reordered 两例，只给旧报告第一条甲填 verified，再交换两条。

预期　人工确认只可绑定甲，无法安全匹配时要求重核。

实测　甲在原顺序和新顺序都为 VERIFIED，乙仍待人工核对。身份不明的回填有提示，字符串 false 不升级

**只有注册机构否定证据才能标记文献疑似不存在**　在正式 verify.run→fetch_batch→路由→判定上注入本地 HTTP；前缀回 DataCite，唯一题录 HTTP 请求为 OpenAlex 404。

预期　无完整 DOI 的权威否定时保留待人工核对。

实测　DataCite 只凭辅助源未命中时为 PENDING_MANUAL。Crossref 注册机构未命中用例仍为 NOT_FOUND

**安装器区分正式历史套件与第三方目录**　将各正式标签的 skills/ 导入临时宿主目录，执行公开安装器；另提供有独立消费者且字段同名的第三方 _shared。

预期　套件旧版可安全备份升级；第三方同名目录在写入前被识别并原位保留。

实测　十个标签预检保持目标不变，升级成功且备份字节一致。第三方 _shared 原位保留。迁移和回滚测试通过

**每次核验的报告可留存且中断任务可续验**　在隔离目录固定时间先后核验甲与乙；另一目录在保存 r1 后受控中断，下一分钟用同一输入重跑。

预期　两个不同输入保有各自报告；已有进度的同一输入只查询待处理项。

实测　两套 JSON、Markdown、HTML 都在，第一套保持原字节。跨分钟只请求 r2，结束后移除检查点。同一任务同时写入时第二个进程需等待前一次结束

**两个打包器对技能市场必填项采用同一校验**　仅在独立副本删掉市场元数据 paper-check.description_en，用两个打包器分别生成 ZIP 并读取 frontmatter。

预期　两种分发器均拒绝缺必填英文简介的技能。

实测　两种构建器在缺失或空白时均指出 paper-check.description_en，并在创建输出目录前退出。完整资料生成五个独立包和一个专家包

**内置流程的操作指南可定位迁移后的文件**　逐字跟随建项目说明与筛选规则的两个文件引用，并在两类分发包内核对目标和正文。

预期　引用应带到包含对应规则的 WORKFLOW.md。

实测　六个包均通过 CRC，内含两处新引用及实际流程，发现入口数量符合各自约定

**建项目验收能抓住分流反接及发布状态漂移**　在临时副本交换 paper-help 建项目和体检的两个链接，重跑验证与全套 pytest；对照手工清单。

预期　两项调换应使测试失败，手工预期应识别 released 的能力。

实测　正常版本通过。变异副本明确因两个意图接反而失败。手工清单中 topic/ 的示例与发布状态一致

**项目级安装应落入研究项目而非临时克隆**　在同一临时源码根，分别使用表中 .codex/skills 和独立研究项目的绝对路径做带预览安装。

预期　按项目级示例运行，安装内容应留在读者的研究项目。

实测　两份命令预览均打印准确目标，正式安装各生成五入口。临时源码目录内无 .codex/skills

**按现行入口维护与验收引用核验**　按 CLAUDE.md 的 pytest 命令调用 smoke_real_api.py，核对标准输出和源码入口。 同时从指引的 ISTIC 路由沿注册表与判定用例跟踪。

预期　指令应实际启动该脚本的探测。

实测　直接脚本进入探测，ISTIC 有题录按常规核验，无题录转人工。当前跨宿主地址指向五入口及 workflows.yaml

**仓库发版说明反映实际发布门和版本清单**　临时模拟 0.2.1，严格按当前 CLAUDE.md 修改，再运行清单与两个打包器；对照贡献、测试与主 README。

预期　照步骤可生成版本一致的发行包，维护说明的发布门一致。

实测　95 项发版与分发检查通过，两个打包入口生成对应 ZIP，CHANGELOG 提取到预期摘要

**模板自检应按流程声明的模板类型判断**　在项目隔离副本执行 python3 -B skills/_shared/scripts/check_templates.py 并对照三份工作流的约束。

预期　自检同意合规的离线与命名样式模式，同时识别真正违反特定模板契约的修改。

实测　全量 16/16 通过。两个故意破坏的反例均被断言发现

**干净安装可发现五入口及本地建项目规则**　在不存在的临时宿主路径先做 dry-run，再从跟踪文件全套安装并打开建项目的已安装工作流。

预期　预览没有写入，新装可定位五个公开入口和正确的建项目工作流。

实测　从不含技能的研究项目预览并安装，得到五入口，建项目指向 paper-init/WORKFLOW.md

**实际新宿主的菜单、建项目前后确认与产物**　离线核对已安装包入口与工作流，仅到磁盘文件及路由。

预期　在真实新宿主会话发起建项目，确认前零创建，确认后生成相应项目骨架。

实测　本轮到隔离安装、真实文件和路由断言。新的宿主会话交互及 WorkBuddy 后台安装待实测

**固定输入无人工回填时正常产生三种核验报告**　两条中文 DOI 固定前缀响应 ISTIC，题录均未取得，用真实解析、判定、报告输出。

预期　两项 PENDING_MANUAL，JSON、Markdown、HTML 可读取。

实测　固定 ISTIC 响应下两条均待人工核对，三种报告可读，原顺序回填可升级甲

**干净检出入口发现与两类分发包内容一致**　校验五个入口和两套清单；对 6 个 ZIP 按同源资源与固定版本重建、核对成员和校验和。

预期　保留五入口、全部工作流与共享资源；同源、同版本输入生成同样内容。

实测　五入口校验通过，六个 ZIP 可重建、解压及复核链接，专家发现五入口，独立包各一入口

**当前完整资料生成了两种约定的包**　用完整市场资料运行两个构建器及安装/打包专项用例。

预期　一个五入口专家包和五个单入口技能包按各自契约生成。

实测　完整资料生成一个五入口专家包及五个单入口技能包

**项目约定的离线测试发现与回归基线**　Python 3.11.9，干净提交运行 pytest tests/ -q -p no:asyncio -p no:cacheprovider --ignore=tests/datasources/smoke_real_api.py；独立副本再加入工作区本地忽略的测试。

预期　当前受跟踪的所有离线测试通过。

实测　无私有文件的隔离副本 1005 个测试通过，31 个子测试通过。当前工作区 1019 个测试通过，31 个子测试通过。Python 3.9 可解析 14 个改动的 Python 文件。

**架构树、五入口路由与专家 ZIP 的组成一致**　按两张结构树、五入口对照表核对路由清单、文件系统与专家 ZIP 的成员、plugin.json 和 Agent 声明。

预期　5 个公开技能映射 26 项能力和 24 份工作流；专家包 1 个 Agent 和完整的 1 份共享资源。

实测　五入口、26 项状态记录及 24 份内部工作流的分发关系一致。专家包含一个 Agent 和共享目录

<!-- project-architect-recheck-v1 {"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad","initial_workspace":"sha256:c5e89c8d1a9f8e1f6bd70ceec17936bc97ab3ba32be7db26f6e25583cb460328","coverage":{"selected":[{"check":"必要文档","unit":"新接手者的安装、测试、发版与宿主开发指引"},{"check":"架构图","unit":"五入口路由及 WorkBuddy 专家包的组成"},{"check":"目录结构","unit":"五个技能入口、测试发现与 WorkBuddy 两种分发包"},{"check":"代码异味","unit":"安装升级及 WorkBuddy 两个打包器"},{"check":"行为验证","unit":"快速开始的安装、升级与 /paper-help 建项目"},{"check":"行为验证","unit":"/paper-check 引用核验、人工回填与报告留存"}],"results":[{"check":"必要文档","unit":"新接手者的安装、测试、发版与宿主开发指引","status":"已查","verdict":"通过"},{"check":"架构图","unit":"五入口路由及 WorkBuddy 专家包的组成","status":"已查","verdict":"通过"},{"check":"目录结构","unit":"五个技能入口、测试发现与 WorkBuddy 两种分发包","status":"已查","verdict":"通过"},{"check":"代码异味","unit":"安装升级及 WorkBuddy 两个打包器","status":"已查","verdict":"通过"},{"check":"行为验证","unit":"快速开始的安装、升级与 /paper-help 建项目","status":"部分已查","verdict":"待确认","reason":"最小运行可复现：本轮离线使用临时宿主目录，没有在新开的实际宿主会话发送命令。菜单刷新、确认前零创建及确认后的项目骨架尚待端到端验证。"},{"check":"行为验证","unit":"/paper-check 引用核验、人工回填与报告留存","status":"已查","verdict":"通过"}]},"cases":[{"target":"人工核验结论只对应同一篇文献","check":"行为验证","unit":"/paper-check 引用核验、人工回填与报告留存","operation":"在独立副本运行 verify_replay.py 的 same 和 reordered 两例，只给旧报告第一条甲填 verified，再交换两条。","expected":"人工确认只可绑定甲，无法安全匹配时要求重核。","result":"通过","observed":"甲在原顺序和新顺序都为 VERIFIED，乙仍待人工核对。身份不明的回填有提示，字符串 false 不升级","decision":"已修复","fixed":true,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"},{"target":"只有注册机构否定证据才能标记文献疑似不存在","check":"行为验证","unit":"/paper-check 引用核验、人工回填与报告留存","operation":"在正式 verify.run→fetch_batch→路由→判定上注入本地 HTTP；前缀回 DataCite，唯一题录 HTTP 请求为 OpenAlex 404。","expected":"无完整 DOI 的权威否定时保留待人工核对。","result":"通过","observed":"DataCite 只凭辅助源未命中时为 PENDING_MANUAL。Crossref 注册机构未命中用例仍为 NOT_FOUND","decision":"已修复","fixed":true,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"},{"target":"安装器区分正式历史套件与第三方目录","check":"行为验证","unit":"快速开始的安装、升级与 /paper-help 建项目","operation":"将各正式标签的 skills/ 导入临时宿主目录，执行公开安装器；另提供有独立消费者且字段同名的第三方 _shared。","expected":"套件旧版可安全备份升级；第三方同名目录在写入前被识别并原位保留。","result":"通过","observed":"十个标签预检保持目标不变，升级成功且备份字节一致。第三方 _shared 原位保留。迁移和回滚测试通过","decision":"已修复","fixed":true,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"},{"target":"每次核验的报告可留存且中断任务可续验","check":"行为验证","unit":"/paper-check 引用核验、人工回填与报告留存","operation":"在隔离目录固定时间先后核验甲与乙；另一目录在保存 r1 后受控中断，下一分钟用同一输入重跑。","expected":"两个不同输入保有各自报告；已有进度的同一输入只查询待处理项。","result":"通过","observed":"两套 JSON、Markdown、HTML 都在，第一套保持原字节。跨分钟只请求 r2，结束后移除检查点。同一任务同时写入时第二个进程需等待前一次结束","decision":"已修复","fixed":true,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"},{"target":"两个打包器对技能市场必填项采用同一校验","check":"代码异味","unit":"安装升级及 WorkBuddy 两个打包器","operation":"仅在独立副本删掉市场元数据 paper-check.description_en，用两个打包器分别生成 ZIP 并读取 frontmatter。","expected":"两种分发器均拒绝缺必填英文简介的技能。","result":"通过","observed":"两种构建器在缺失或空白时均指出 paper-check.description_en，并在创建输出目录前退出。完整资料生成五个独立包和一个专家包","decision":"已修复","fixed":true,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"},{"target":"内置流程的操作指南可定位迁移后的文件","check":"目录结构","unit":"五个技能入口、测试发现与 WorkBuddy 两种分发包","operation":"逐字跟随建项目说明与筛选规则的两个文件引用，并在两类分发包内核对目标和正文。","expected":"引用应带到包含对应规则的 WORKFLOW.md。","result":"通过","observed":"六个包均通过 CRC，内含两处新引用及实际流程，发现入口数量符合各自约定","decision":"已修复","fixed":true,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"},{"target":"建项目验收能抓住分流反接及发布状态漂移","check":"行为验证","unit":"快速开始的安装、升级与 /paper-help 建项目","operation":"在临时副本交换 paper-help 建项目和体检的两个链接，重跑验证与全套 pytest；对照手工清单。","expected":"两项调换应使测试失败，手工预期应识别 released 的能力。","result":"通过","observed":"正常版本通过。变异副本明确因两个意图接反而失败。手工清单中 topic/ 的示例与发布状态一致","decision":"已修复","fixed":true,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"},{"target":"项目级安装应落入研究项目而非临时克隆","check":"必要文档","unit":"新接手者的安装、测试、发版与宿主开发指引","operation":"在同一临时源码根，分别使用表中 .codex/skills 和独立研究项目的绝对路径做带预览安装。","expected":"按项目级示例运行，安装内容应留在读者的研究项目。","result":"通过","observed":"两份命令预览均打印准确目标，正式安装各生成五入口。临时源码目录内无 .codex/skills","decision":"已修复","fixed":true,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"},{"target":"按现行入口维护与验收引用核验","check":"必要文档","unit":"新接手者的安装、测试、发版与宿主开发指引","operation":"按 CLAUDE.md 的 pytest 命令调用 smoke_real_api.py，核对标准输出和源码入口。 同时从指引的 ISTIC 路由沿注册表与判定用例跟踪。","expected":"指令应实际启动该脚本的探测。","result":"通过","observed":"直接脚本进入探测，ISTIC 有题录按常规核验，无题录转人工。当前跨宿主地址指向五入口及 workflows.yaml","decision":"已修复","fixed":true,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"},{"target":"仓库发版说明反映实际发布门和版本清单","check":"必要文档","unit":"新接手者的安装、测试、发版与宿主开发指引","operation":"临时模拟 0.2.1，严格按当前 CLAUDE.md 修改，再运行清单与两个打包器；对照贡献、测试与主 README。","expected":"照步骤可生成版本一致的发行包，维护说明的发布门一致。","result":"通过","observed":"95 项发版与分发检查通过，两个打包入口生成对应 ZIP，CHANGELOG 提取到预期摘要","decision":"已修复","fixed":true,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"},{"target":"模板自检应按流程声明的模板类型判断","check":"目录结构","unit":"五个技能入口、测试发现与 WorkBuddy 两种分发包","operation":"在项目隔离副本执行 python3 -B skills/_shared/scripts/check_templates.py 并对照三份工作流的约束。","expected":"自检同意合规的离线与命名样式模式，同时识别真正违反特定模板契约的修改。","result":"通过","observed":"全量 16/16 通过。两个故意破坏的反例均被断言发现","decision":"已修复","fixed":true,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"},{"target":"干净安装可发现五入口及本地建项目规则","check":"行为验证","unit":"快速开始的安装、升级与 /paper-help 建项目","operation":"在不存在的临时宿主路径先做 dry-run，再从跟踪文件全套安装并打开建项目的已安装工作流。","expected":"预览没有写入，新装可定位五个公开入口和正确的建项目工作流。","result":"通过","observed":"从不含技能的研究项目预览并安装，得到五入口，建项目指向 paper-init/WORKFLOW.md","decision":"通过","fixed":false,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"},{"target":"实际新宿主的菜单、建项目前后确认与产物","check":"行为验证","unit":"快速开始的安装、升级与 /paper-help 建项目","operation":"离线核对已安装包入口与工作流，仅到磁盘文件及路由。","expected":"在真实新宿主会话发起建项目，确认前零创建，确认后生成相应项目骨架。","result":"待验证","observed":"本轮到隔离安装、真实文件和路由断言。新的宿主会话交互及 WorkBuddy 后台安装待实测","decision":"待验证","fixed":false,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"},{"target":"固定输入无人工回填时正常产生三种核验报告","check":"行为验证","unit":"/paper-check 引用核验、人工回填与报告留存","operation":"两条中文 DOI 固定前缀响应 ISTIC，题录均未取得，用真实解析、判定、报告输出。","expected":"两项 PENDING_MANUAL，JSON、Markdown、HTML 可读取。","result":"通过","observed":"固定 ISTIC 响应下两条均待人工核对，三种报告可读，原顺序回填可升级甲","decision":"通过","fixed":false,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"},{"target":"干净检出入口发现与两类分发包内容一致","check":"目录结构","unit":"五个技能入口、测试发现与 WorkBuddy 两种分发包","operation":"校验五个入口和两套清单；对 6 个 ZIP 按同源资源与固定版本重建、核对成员和校验和。","expected":"保留五入口、全部工作流与共享资源；同源、同版本输入生成同样内容。","result":"通过","observed":"五入口校验通过，六个 ZIP 可重建、解压及复核链接，专家发现五入口，独立包各一入口","decision":"通过","fixed":false,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"},{"target":"当前完整资料生成了两种约定的包","check":"代码异味","unit":"安装升级及 WorkBuddy 两个打包器","operation":"用完整市场资料运行两个构建器及安装/打包专项用例。","expected":"一个五入口专家包和五个单入口技能包按各自契约生成。","result":"通过","observed":"完整资料生成一个五入口专家包及五个单入口技能包","decision":"通过","fixed":false,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"},{"target":"项目约定的离线测试发现与回归基线","check":"目录结构","unit":"五个技能入口、测试发现与 WorkBuddy 两种分发包","operation":"Python 3.11.9，干净提交运行 pytest tests/ -q -p no:asyncio -p no:cacheprovider \u002d\u002dignore=tests/datasources/smoke_real_api.py；独立副本再加入工作区本地忽略的测试。","expected":"当前受跟踪的所有离线测试通过。","result":"通过","observed":"无私有文件的隔离副本 1005 个测试通过，31 个子测试通过。当前工作区 1019 个测试通过，31 个子测试通过。Python 3.9 可解析 14 个改动的 Python 文件。","decision":"通过","fixed":false,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"},{"target":"架构树、五入口路由与专家 ZIP 的组成一致","check":"架构图","unit":"五入口路由及 WorkBuddy 专家包的组成","operation":"按两张结构树、五入口对照表核对路由清单、文件系统与专家 ZIP 的成员、plugin.json 和 Agent 声明。","expected":"5 个公开技能映射 26 项能力和 24 份工作流；专家包 1 个 Agent 和完整的 1 份共享资源。","result":"通过","observed":"五入口、26 项状态记录及 24 份内部工作流的分发关系一致。专家包含一个 Agent 和共享目录","decision":"通过","fixed":false,"workspace":"sha256:2226dd64f8d57a0abcf5e2330c67717c0a14e49ecadf3a984e36fbd29bd7cdad"}],"files":[".agents/plugins/marketplace.json",".claude-plugin/marketplace.json",".claude-plugin/plugin.json",".codex-plugin/plugin.json",".github/workflows/release.yml",".github/workflows/tests.yml",".gitignore","AGENTS.md","CHANGELOG.md","CLAUDE.md","CONTRIBUTING.md","README.en.md","README.md","docs/command-consolidation.md","docs/prd/paper-tutor-skills-prd-v1.md","docs/workbuddy-publishing.md","evals/README.md","packaging/workbuddy/agents/paper-tutor.md","packaging/workbuddy/expert.json","scripts/extract_changelog_notes.py","scripts/install_skills.py","scripts/legacy_install_fingerprints.json","scripts/package_workbuddy.py","scripts/package_workbuddy_expert.py","scripts/validate_commands.py","scripts/workbuddy_metadata.json","skills/README.md","skills/_shared/README.md","skills/_shared/VERSION","skills/_shared/commands.yaml","skills/_shared/paper_shared/datasources/__init__.py","skills/_shared/paper_shared/datasources/batch.py","skills/_shared/paper_shared/datasources/clients/arxiv.py","skills/_shared/paper_shared/datasources/clients/doi_meta.py","skills/_shared/paper_shared/datasources/clients/openalex.py","skills/_shared/paper_shared/datasources/routing.py","skills/_shared/references/报告组件库.md","skills/_shared/scripts/check_templates.py","skills/_shared/workflows.yaml","skills/paper-check/SKILL.md","skills/paper-daily/WORKFLOW.md","skills/paper-figure/WORKFLOW.md","skills/paper-figure/references/报告样式模板.html","skills/paper-help/SKILL.md","skills/paper-init/WORKFLOW.md","skills/paper-research/SKILL.md","skills/paper-screen/WORKFLOW.md","skills/paper-screen/references/报告样式模板.html","skills/paper-screen/references/纳排标准与排除理由码.md","skills/paper-style/WORKFLOW.md","skills/paper-style/references/报告样式模板.html","skills/paper-submit/SKILL.md","skills/paper-verify/WORKFLOW.md","skills/paper-verify/scripts/judge.py","skills/paper-verify/scripts/parse_refs.py","skills/paper-verify/scripts/report.py","skills/paper-verify/scripts/report_html.py","skills/paper-verify/scripts/verify.py","skills/paper-write/SKILL.md","tests/README.md","tests/datasources/fakes.py","tests/datasources/smoke_real_api.py","tests/datasources/test_batch.py","tests/datasources/test_routing.py","tests/paper-init/README.md","tests/paper-verify/test_judge.py","tests/paper-verify/test_verify.py","tests/test_install_skills.py","tests/test_manifest_consistency.py","tests/test_plugin_manifest.py","tests/test_release_notes.py","tests/test_workbuddy_expert.py","tests/test_workbuddy_package.py","tests/跨宿主验证清单.md"],"initial_files":[".agents/plugins/marketplace.json",".claude-plugin/marketplace.json",".claude-plugin/plugin.json",".codex-plugin/plugin.json",".github/workflows/release.yml",".github/workflows/tests.yml",".gitignore","AGENTS.md","CLAUDE.md","CONTRIBUTING.md","README.en.md","README.md","docs/command-consolidation.md","docs/prd/paper-tutor-skills-prd-v1.md","docs/workbuddy-publishing.md","evals/README.md","packaging/workbuddy/agents/paper-tutor.md","packaging/workbuddy/expert.json","scripts/extract_changelog_notes.py","scripts/install_skills.py","scripts/package_workbuddy.py","scripts/package_workbuddy_expert.py","scripts/validate_commands.py","scripts/workbuddy_metadata.json","skills/README.md","skills/_shared/README.md","skills/_shared/VERSION","skills/_shared/commands.yaml","skills/_shared/paper_shared/datasources/__init__.py","skills/_shared/paper_shared/datasources/batch.py","skills/_shared/paper_shared/datasources/clients/arxiv.py","skills/_shared/paper_shared/datasources/clients/doi_meta.py","skills/_shared/paper_shared/datasources/clients/openalex.py","skills/_shared/paper_shared/datasources/routing.py","skills/_shared/references/报告组件库.md","skills/_shared/scripts/check_templates.py","skills/_shared/workflows.yaml","skills/paper-check/SKILL.md","skills/paper-daily/WORKFLOW.md","skills/paper-figure/WORKFLOW.md","skills/paper-figure/references/报告样式模板.html","skills/paper-help/SKILL.md","skills/paper-init/WORKFLOW.md","skills/paper-research/SKILL.md","skills/paper-screen/WORKFLOW.md","skills/paper-screen/references/报告样式模板.html","skills/paper-screen/references/纳排标准与排除理由码.md","skills/paper-style/WORKFLOW.md","skills/paper-style/references/报告样式模板.html","skills/paper-submit/SKILL.md","skills/paper-verify/WORKFLOW.md","skills/paper-verify/scripts/judge.py","skills/paper-verify/scripts/parse_refs.py","skills/paper-verify/scripts/report.py","skills/paper-verify/scripts/report_html.py","skills/paper-verify/scripts/verify.py","skills/paper-write/SKILL.md","tests/README.md","tests/datasources/fakes.py","tests/datasources/smoke_real_api.py","tests/datasources/test_batch.py","tests/datasources/test_routing.py","tests/paper-init/README.md","tests/paper-verify/test_judge.py","tests/paper-verify/test_verify.py","tests/test_install_skills.py","tests/test_manifest_consistency.py","tests/test_plugin_manifest.py","tests/test_release_notes.py","tests/test_workbuddy_expert.py","tests/test_workbuddy_package.py","tests/跨宿主验证清单.md"],"initial_coverage":{"selected":[{"check":"必要文档","unit":"新接手者的安装、测试、发版与宿主开发指引"},{"check":"架构图","unit":"五入口路由及 WorkBuddy 专家包的组成"},{"check":"目录结构","unit":"五个技能入口、测试发现与 WorkBuddy 两种分发包"},{"check":"代码异味","unit":"安装升级及 WorkBuddy 两个打包器"},{"check":"行为验证","unit":"快速开始的安装、升级与 /paper-help 建项目"},{"check":"行为验证","unit":"/paper-check 引用核验、人工回填与报告留存"}],"results":[{"check":"必要文档","unit":"新接手者的安装、测试、发版与宿主开发指引","status":"已查","verdict":"未通过"},{"check":"架构图","unit":"五入口路由及 WorkBuddy 专家包的组成","status":"已查","verdict":"通过"},{"check":"目录结构","unit":"五个技能入口、测试发现与 WorkBuddy 两种分发包","status":"已查","verdict":"未通过"},{"check":"代码异味","unit":"安装升级及 WorkBuddy 两个打包器","status":"已查","verdict":"未通过"},{"check":"行为验证","unit":"快速开始的安装、升级与 /paper-help 建项目","status":"部分已查","verdict":"未通过","reason":"最小运行可复现：本轮离线使用临时宿主目录，没有在新开的实际宿主会话发送命令。菜单刷新、确认前零创建及确认后的项目骨架尚待端到端验证。"},{"check":"行为验证","unit":"/paper-check 引用核验、人工回填与报告留存","status":"已查","verdict":"未通过"}]}} -->
