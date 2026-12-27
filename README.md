# 双库 · Two Vaults

把日常生活和创作各放进一个 Obsidian 仓库，让 AI 在知道你最近忙什么之外，也能找回你差点忘了的兴趣。

[![两个笔记本，一条共同的线索](docs/two-vaults.svg)](skills/two-vaults/references/example.md)

**[下载 Skill](https://github.com/linfengzhou45-jpg/two-vaults/releases/latest/download/two-vaults-skill.zip)**　·　**[下载空白双库](https://github.com/linfengzhou45-jpg/two-vaults/releases/latest/download/two-vaults-blank.zip)**　·　[看一个完整示例](skills/two-vaults/references/example.md)　·　[版本和校验值](https://github.com/linfengzhou45-jpg/two-vaults/releases/latest)

> 我们不知道自己不知道什么。
>
> 如果一个对话窗口只见过我问模型评测，它会想到我还想学剪辑吗？

比如，有位创作者在生活笔记中写「搬家后上班多走十分钟」，又在灵感库里留下「想做城市地图，没时间画」。把两条笔记放在一起，他可以试着用早市、冰桶和公交车的声音，做一张**不用画的地图**。这个例子是虚构的，你可以换成自己的两条笔记。

## 第一次用，选一种方式

### 直接拿模板

1. 下载上面的 **空白双库**，解压到自己选择的私人目录。先看 `从这里开始.md`。模板是 Markdown，使用模板无需 Python、插件或 AI 账号。
2. 按 [Obsidian 打开已有文件夹的说明](https://help.obsidian.md/manage-vaults)，分别打开 `个人知识库` 和 `自媒体库` 两个子文件夹。各自从 `首页.md` 开始。
3. 在「当前概况」写下一件最近发生的变化，在「灵感」记一个搁置的点子。其他页面可以空着。

### 让 Codex 搭建

1. 下载 **Skill**，解压后把整个 `two-vaults` 文件夹放在用户目录下的 `.agents/skills/`。最终路径应为 `~/.agents/skills/two-vaults/SKILL.md`。如果已经安装过，请先检查本地修改。详见 [Codex Skills 说明](https://developers.openai.com/codex/skills/)。
2. 在有权限访问目标目录的 Codex 会话中输入下面这句话，把书名号内的文字换成自己的新路径。

   > 请用 $two-vaults 在《本机新目录的完整路径》建一对空白笔记库。先检查路径。完成后告诉我在 Obsidian 里打开哪两个文件夹。

3. 如果已经有库，直接告诉助手现有目录和本次范围。例如「我已经有生活库和创作库。这次只看两个首页，帮我理清结构，不改文件」。不需要迁移旧笔记。

<details>
<summary>想在终端里亲自运行</summary>

在下载的源码根目录执行。需要 Python 3.9 或更新版本，只用标准库。macOS 和 Linux 示例使用主目录下的全新文件夹。Windows 可将 `python3` 换成 `py -3`，并使用自己的完整路径。

```bash
python3 skills/two-vaults/scripts/bootstrap.py "$HOME/我的双库" --dry-run
python3 skills/two-vaults/scripts/bootstrap.py "$HOME/我的双库"
python3 skills/two-vaults/scripts/bootstrap.py "$HOME/我的双库" --check
```

如果下载的是 Skill 单独压缩包，打开解压得到的 `two-vaults` 文件夹，把上面的脚本路径改成 `scripts/bootstrap.py`。父目录需要已存在。脚本拒绝覆盖现有目标、向 Git 工作区内建库或穿过符号链接。路径包含链接时请使用真实路径。`--check` 只确认初始文件是否齐全，改过文件名后可能会提示缺少模板，不会写回文件。

源码测试命令为 `python3 -B -m unittest discover -s tests -v`。

</details>

## 搭完以后怎么用

| 放在哪里 | 可以从哪件小事开始 |
| --- | --- |
| [个人知识库](skills/two-vaults/assets/starter/个人知识库/首页.md) | 近况、生活与通勤、工作、项目进度、日常观察。写清最近确认的日期。 |
| [自媒体库](skills/two-vaults/assets/starter/自媒体库/首页.md) | 灵感、视频项目、想学习的镜头、可用素材、愿意展示的作品。也可以记录网站和游戏。 |

给助手指出两个目录，再试一试这几个请求。

- **先存下灵感**　「帮我记一下，夏天想做一张可以听的地图。如果有同一个点子就补在原文里。先别策划。」
- **接着上次做**　「找一下声音地图的进度。区分哪些是我提过的、哪些已经做完，只告诉我下一步。」
- **跳出熟悉的范围**　「看我最近的生活变化和一个被搁置的点子，找一条我不太会主动去搜的线索。说清依据、猜测和今天能试的动作。只讨论。」

## 数据放在哪里

建库脚本只向指定的新目录复制本仓库里的空白文件，不联网、不扫描个人笔记，也不保存路径。示例在 Skill 里单独存放，建库时不会混进笔记。你可以只使用其中一个库。

让 AI 阅读笔记时，内容的处理方式取决于所用助手及其设置。只开放这次需要的文件。请把真实笔记放在源码仓库外，留意系统备份和同步设置，不要把私人资料贴进公开 Issue。不要用它存密码、密钥或验证码。

[阅读 Skill](skills/two-vaults/SKILL.md) · [查看脚本](skills/two-vaults/scripts/bootstrap.py) · [MIT 许可证](LICENSE)

如果这两个库帮你发现了一个意外的联系，欢迎点一颗 Star。
