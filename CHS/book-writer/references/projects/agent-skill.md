# 配置 Agent Skills 项目

## 目录与入口

- 根据实际触发任务确定技能范围。最小技能只有 `SKILL.md`。
- 按需增加文档、脚本和模板，从技能入口说明何时读取各资源。 [Agent Skills 规范](https://agentskills.io/specification)
- Codex 专用设置放在 `agents/openai.yaml`。 [Codex 技能文档](https://developers.openai.com/codex/skills)

```text
release-notes/
├── SKILL.md
└── references/
    └── inputs.md
```

`SKILL.md` 的 `name` 与根目录一致，版本可作为字符串放进 `metadata`。

```markdown
---
name: release-notes
description: 当用户要求根据指定版本的变更记录拟写或审校发布说明时使用。
metadata:
  version: "1.0.0"
---

# 发布说明

按照[输入要求](references/inputs.md)定位版本和变更记录。把已确认、影响用户的变更写成发布说明。遇到缺少来源的行为描述时标出需要确认的位置。
```

`references/inputs.md` 可以用两句说明所需材料。

```markdown
# 输入要求

从用户提供的资料确认发布版本和本版变更范围。每项行为影响应能定位到变更记录或已确认的设计说明。
```

## 校验和安装

1. 校验 YAML 前置区块、目录名和 Markdown 相对路径。环境中有 `skill-creator` 时，用装有 PyYAML 的解释器执行以下命令，并替换示例路径。

   `python path/to/skill-creator/scripts/quick_validate.py ./release-notes`

   辅助脚本若需要项目数据，用参数接收项目路径，分别检查正常与失败输入的输出。
2. 确认目标环境的技能目录。项目共享时可放入 `.agents/skills/`，用户级安装用实际识别的用户技能目录。
   - 复制完整技能目录，保持 `references/` 和可选 `scripts/` 的相对位置。
3. 用自然请求核对技能发现和执行流程，再用范围外或局部请求检查路由。
   - 升级后核对安装版版本和资源完整性。 [技能行为测试](https://developers.openai.com/blog/eval-skills)
