# 交接实验资料

**选好原件，交给助手整理，最后只发回一个 `交接.zip`。** 收件人可以还原原始文件和目录，直接找到每份结果的出处，接着处理未完成的记录。

[下载最新版工具](https://github.com/MedgeAI/wetlab-record-handoff/releases/latest/download/wetlab-record-handoff.zip) · [复制整段微信消息](handoff.txt)

## 开始整理

用能读写本地文件、运行 Python 3.9 或更高版本的 AI 助手（如 Codex）选中一个文件夹。**里面的文件会全部随包发回**，请只放本次获准交接的资料。工具、工作稿和输出都放在该文件夹之外。

把下面这段话发给助手。若助手无法下载工具，请先解压上方的工具包，告诉它 `SKILL.md` 的位置。

```text
请使用以下最新版工具，按 SKILL.md 在本地整理我选定的文件夹。
https://github.com/MedgeAI/wetlab-record-handoff

保留原件、文件名和相对路径。合规的原包直接复用，其余记录标清结果出处。只有文稿或缺关键材料时，留下可编辑草稿，说明缺件和影响。不另写摘要，不上传。
运行 finish.py pack，校验成功后告诉我「交接.zip」的路径、原件数、已整理数和待补数。
```

## 核对交接内容

| 内容 | 收件人可以做什么 |
| --- | --- |
| 原件和交接索引 | 按原文件名和相对路径找回所有原件，包括原始 ZIP |
| 已整理的单例 ZIP 和对应清单 | 沿用 Schema 1.0，按原有 `meta.json` 和附件目录核对出处 |
| 待补的草稿 | 查看已有事实和具体缺口，取得材料后继续编辑 |

核对助手报告的原件数、已整理数和待补数。校验成功后，通过约定渠道发回 `交接.zip`。有待补记录时也可以交接。

## 收件人还原原件

先解压外层 `交接.zip`，保持里面的单例 ZIP 不动。在工具目录运行以下命令，把示例路径换成解压后的文件夹和一个新的输出目录。

```sh
python scripts/finish.py restore "../交接" --out "../还原原件"
```

工具核对文件是否齐全、内容是否与打包时一致。收件人再根据记录中的位置复核相应原件。

[助手操作说明](SKILL.md) · [记录字段和附件要求](references/schema.md) · [维护源目录](https://github.com/MedgeAI/wetlab-record-audit/tree/main/skills/wetlab-record-handoff)
