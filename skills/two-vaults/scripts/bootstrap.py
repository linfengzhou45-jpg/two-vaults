#!/usr/bin/env python3
"""Create the two local Markdown vaults. Uses only the Python standard library."""
import argparse
import os
from pathlib import Path
import sys

SKILL = Path(__file__).resolve().parents[1]
STARTER = SKILL / "assets" / "starter"
# Only these files can be copied. Ignore OS metadata, .obsidian and stray user notes.
FILES = (
    "从这里开始.md",
    "个人知识库/首页.md",
    "个人知识库/AGENTS.md",
    "个人知识库/个人资料/当前概况.md",
    "个人知识库/个人资料/生活与通勤.md",
    "个人知识库/个人资料/工作情况.md",
    "个人知识库/日常/随手记.md",
    "个人知识库/项目/开发记录.md",
    "个人知识库/模板/项目模板.md",
    "自媒体库/首页.md",
    "自媒体库/AGENTS.md",
    "自媒体库/01 灵感库/灵感.md",
    "自媒体库/02 视频项目/视频项目.md",
    "自媒体库/03 参考视频/参考视频.md",
    "自媒体库/04 素材收藏/素材收藏.md",
    "自媒体库/05 作品集/作品集.md",
)


def path_components(path):
    return (*reversed(path.parents), path)


def ensure_direct(path):
    for part in path_components(path):
        if part.is_symlink() or getattr(part, "is_junction", lambda: False)():
            raise ValueError(f"路径包含链接，请改用实际目录 {part}")


def check_starter(path):
    ensure_direct(path)
    if not path.is_dir():
        raise ValueError(f"找不到目录 {path}")
    for name in FILES:
        item = path / name
        ensure_direct(item)
        if not item.is_file():
            raise ValueError(f"缺少模板文件 {name}")


def create(path, dry_run=False):
    ensure_direct(path)
    if path.exists():
        raise ValueError("目标已存在，不会合并或覆盖。请换一个新目录，或用 --check 检查。")
    if not path.parent.is_dir():
        raise ValueError(f"请把目标放在已有的父目录中 {path.parent}")
    if SKILL in path.parents or any(os.path.lexists(p / ".git") for p in path.parents):
        raise ValueError("请在 Skill 和 Git 仓库以外选择个人笔记的保存位置。")
    check_starter(STARTER)
    print(f"目标 {path}")
    print(f"将新建 2 个库，共 {len(FILES)} 份 Markdown 文件。")
    if dry_run:
        print("预览结束，没有写入。")
        return

    # A new private root and exclusive file opens also protect against concurrent runs.
    path.mkdir(mode=0o700)
    for name in FILES:
        out = path / name
        out.parent.mkdir(parents=True, exist_ok=True)
        ensure_direct(out.parent)
        with out.open("xb") as stream:
            stream.write((STARTER / name).read_bytes())
    check_starter(path)
    print("创建完成。请用 Obsidian 分别打开这两个目录，从各自的首页开始。")
    for folder in ("个人知识库", "自媒体库"):
        print(path / folder)


def main():
    parser = argparse.ArgumentParser(description="创建一对本地 Obsidian 仓库，或检查初始模板文件。")
    parser.add_argument("destination", type=Path, help="新目录，父目录须已存在")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--dry-run", action="store_true", help="预览目录，不写入")
    group.add_argument("--check", action="store_true", help="只检查初始文件是否存在，不读取笔记内容")
    args = parser.parse_args()
    try:
        original = args.destination.expanduser()
        if ".." in original.parts:
            raise ValueError("请用清晰的实际路径，不要包含上级目录符号 ..")
        path = original.absolute()
        if args.check:
            check_starter(path)
            print(f"已找到全部 {len(FILES)} 份初始文件，未检查笔记内容。")
        else:
            create(path, args.dry_run)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"未完成。{exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
