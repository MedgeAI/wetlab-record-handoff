# 把实验原件整理成可核对的记录

把现有表格、图片、扫描件交给 AI 助手。它会把每份记录的结果和原件位置对应起来，接收人可以直接核对。无需重抄表格或手填模板。

**[下载整理工具 ZIP](https://github.com/MedgeAI/wetlab-record-handoff/releases/latest/download/wetlab-record-handoff.zip)** · [复制给资料提供人的完整消息](handoff.txt)

## 开始整理

1. 下载并解压，把含有 `SKILL.md` 的 `wetlab-record-handoff` 文件夹和原始资料文件夹放在同一目录下。
2. 用能读写本地文件、运行 Python 3.9 或更高版本的 AI 助手（如 Codex）打开这个目录。
3. 把下方「原始资料」换成实际文件夹名，将整段提示词发给助手。

```text
请先读取当前目录的 wetlab-record-handoff/SKILL.md，按其中的规则整理「原始资料」文件夹。
原件保持不变。每份写清做了什么、结果如何，标出能核对的页码、表格位置或图号。
把能核实的记录按编号分别打包，放进「交接」文件夹。
缺正式编号或关键资料的记录只留本地草稿，其余记录继续整理。
在「交接/待补清单.txt」里用编号或原文件名写明缺什么、影响哪项判断、请补哪份材料。
完成后告诉我交接文件夹的位置、已打包和待补的数量。只在本地整理，不上传。
```

## 发回材料

整理好后，请通过双方约定的渠道把整个「交接」文件夹发回。每份已完成的记录都有一个 ZIP 和一份文件清单（`handoff.json`）。如有待补清单，请一并发回，草稿留在本地。

例如，A01 已打包，A02 缺原始结果。A02 只列入待补清单。

```text
交接/
├── A01/
│   ├── A01.zip
│   └── handoff.json
└── 待补清单.txt
```

[助手操作说明](SKILL.md) · [记录字段和附件要求](references/schema.md) · [维护源目录](https://github.com/MedgeAI/wetlab-record-audit/tree/main/skills/wetlab-record-handoff)
