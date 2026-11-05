# WorkBuddy 开放平台发布

规则核对日期：2026-11-05。当前版本 **v0.2.0**，首选分发形式为一个「学术研究辅导」专家，内置五个技能及一份共享资源。打包只准备文件，不上传或提审。

## 直接上传的附件

运行 `python3 scripts/package_workbuddy_expert.py`，得到：

```text
dist/workbuddy-expert/
├── paper-tutor-expert-0.2.0.zip  ← 上传这个文件
├── manifest.json               ← 市场信息、文件清单及哈希
└── SHA256SUMS.txt              ← ZIP 的 SHA-256
```

选择 WorkBuddy 开放平台的**专家**创建或版本更新入口，上传 ZIP。类型为单专家 `agent`，不是专家团 `team`。不要将之前 `dist/workbuddy/` 中的五个独立技能 ZIP 当作专家包上传，也无需为该专家另行安装那五个 ZIP。

## 市场资料

| 项目 | 内容 |
| --- | --- |
| 唯一标识 | `paper-tutor` |
| 中文名称 | 学术研究辅导 |
| 英文名称 | Paper Tutor |
| 专业方向 | 学术研究与论文辅导 |
| 类别 | `15-Education`（教育学习） |
| 作者 | cabbage2000-lab |
| 作者邮箱 | wjlei6339@gmail.com（用户授权公开） |
| 版本 | 从项目版本清单生成，当前为 0.2.0 |
| 中文简介 | 面向研究生与科研工作者，提供文献检索核验、写作图表辅导、修订与投稿准备，保留研究判断和真实留痕。 |

简介为 48 字，标签及快捷提示各 3 条，均有中英两版。`defaultInitPrompt` 与第一条快捷提示相同。完整资料位于包内 `.codebuddy-plugin/plugin.json` 和包外 manifest.json。

头像使用内置 imagegen 生成，最终文件为 `packaging/workbuddy/avatars/expert.png`，512×512 PNG，小于 500 KB。提示词与生成方式记录在 `packaging/workbuddy/avatar-prompt.txt`。

## 专家包结构

```text
paper-tutor/
├── .codebuddy-plugin/plugin.json
├── agents/paper-tutor.md
├── avatars/expert.png
├── skills/
│   ├── paper-help/SKILL.md
│   ├── paper-research/SKILL.md
│   ├── paper-write/SKILL.md
│   ├── paper-check/SKILL.md
│   ├── paper-submit/SKILL.md
│   ├── _shared/
│   └── 其他内部流程目录、脚本与资源
├── LICENSE
└── README.md
```

`plugin.json.skills` 列出五个技能目录，Agent frontmatter 的 `skills` 列出对应名称。只预加载五个简短入口，详细流程和参考资料按任务读取。原 `SKILL.md` 正文、`WORKFLOW.md` 路由及脚本结构保持；只在生成包中补齐市场字段，将指向仓库外层开发文档的链接转到源码提交地址。脚本、模板、CSL 与许可内容保持原字节。

`_shared` 和内部流程目录随包保留，不注册为技能。运行脚本时解析安装位置，保持工作目录为用户研究项目。Agent 延续原有用户确认、研究诚信、真实核验和留痕要求，不自动执行完整研究链路。没有团队或额外工具权限声明。

打包仅收录 Git 已跟踪的技能资源（读取当前工作区内容），外加 `packaging/workbuddy/` 中明确列举的专家资料和头像。新增技能资源需先纳入版本管理。缓存、私有配置、内部设计稿和测试输出不进入 ZIP。

## 生成与验证

```bash
python3 scripts/package_workbuddy_expert.py
python3 -m pytest tests/test_workbuddy_expert.py -q -p no:asyncio
python3 scripts/validate_commands.py
python3 -m pytest tests/ -q -p no:asyncio --ignore=tests/datasources/smoke_real_api.py
```

测试验证实际 ZIP：一个专家、五个技能、完整共享资源与许可、双语字段、头像规格、解压后的资源链接、版本一致性、关键脚本启动及真实公开文献题录解析。相同输入生成相同 SHA-256。题录解析不等于在线核验。

## 上传后核对

1. 使用已完成相应认证的账号，进入专家创建或版本更新页面，上传 ZIP 并等待解析。
2. 核对名称、作者邮箱、版本、分类、头像和中英文资料；已有同标识资产时走更新入口。
3. 在 WorkBuddy 中验证：建项目或导航；解析一份题录；从已有笔记做大纲；仅检查格式；探测导出工具链。确认技能发现、共享路径、任务路由及确认点正常。
4. 在线检索与核验需要网络；API 失败应明确降级。Python 3.9+、pandoc、XeLaTeX 与中文字体等条件已在包内说明，ZIP 不会替用户安装这些依赖。
5. 按后台流程提交审核并发布，记录资产 ID、版本及状态。本地测试与文件解析成功不代表平台审核或上线成功。

当前已准备本地附件；后台解析和 WorkBuddy 宿主执行仍需实际上传后验证。

## 官方依据与兼容说明

- [专家规范](https://open.workbuddy.cn/docs/expert)：单专家类型、技能目录与预加载名称、双语市场字段、分类和头像要求。
- [技能规范](https://open.workbuddy.cn/docs/skill)：包内五个 SKILL.md 的市场字段和资源组织。
- [开发者公约](https://open.workbuddy.cn/docs/developer-agreement)：如实说明功能、运行条件、数据用途和依赖，保留许可，避免重复资产。

核对了官方 `design-experts.zip` 示例的结构。示例缺少其配置引用的头像，且分类和简介与当前字段表不一致；本包遵循当前字段表，未复制示例提示词或代码。

旧的 `python3 scripts/package_workbuddy.py` 仍可生成五个独立技能包，供单技能分发验证；它不是当前专家的推荐上传方式。通用 skill-creator 校验器的字段白名单不适用于 WorkBuddy 市场字段，这里以平台规则和 ZIP 集成测试为准。
