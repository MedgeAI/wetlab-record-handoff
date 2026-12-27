# 湿实验记录交接

把现有的实验记录、表格、图片或扫描件整理成可交接的标准包。原件能直接定位时无需重抄。缺少关键依据时，先交工作稿和缺口说明。

**[下载最新版供方 Skill](https://github.com/MedgeAI/wetlab-record-handoff/releases/latest/download/wetlab-record-handoff.zip)** · [使用说明](SKILL.md) · [字段说明](references/schema.md)

## 快速开始

下载 ZIP 并解压。将 `wetlab-record-handoff` 文件夹放入支持 Skill 的助手的技能目录，或在助手可访问的工作区指定该目录下的 `SKILL.md`。脚本使用 Python 3.9 或更高版本的标准库。请把实验原件留在本地授权工作区，避免上传到公开仓库。

复制下面的提示词，将括号中的路径替换成实际位置。

> 请使用 `$wetlab-record-handoff` 整理【原始资料文件夹路径】里的实验记录。先核对编号、样品、批次和原始结果，再按真实记录划分交件。保留原件，只写有依据的事实，标明关键结果在原件中的位置。多份记录共用附件时注明各自范围。每份完成后输出一个单例 ZIP 和同目录的 `handoff.json`。关键证据不足时，保留工作稿并列出缺口，不猜填。最后列出交接目录和待补项，到此停止，不上传。

## 交给收件人

每份一个文件夹，保留以下两项。

- `<记录编号>.zip`，内含 `meta.json` 和实际引用的附件。
- `handoff.json`，用于核对编号、原件路径、文件摘要和已知缺口。

只有工作稿的记录请单独标注。按双方约定的授权渠道交接。脚本不登录平台，也不向外发送材料。

## 版本

本仓库由 [供方源目录](https://github.com/MedgeAI/wetlab-record-audit/tree/main/skills/wetlab-record-handoff) 单向同步。维护者在源目录更新，自动任务在核对文件清单后发布。相同内容沿用同一下载包。
