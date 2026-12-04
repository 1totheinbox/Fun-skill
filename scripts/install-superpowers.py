#!/usr/bin/env python3
"""Materialize the pinned Superpowers skill bundle in this repo. Does not run upstream code."""
import argparse
import filecmp
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import tarfile
import tempfile


def git(*args):
    result = subprocess.run(["git", "-c", "core.hooksPath=" + os.devnull, *map(str, args)],
                            check=True, stdout=subprocess.PIPE)
    return result.stdout


def source(repo, commit, temp, cache):
    if cache:
        dest = cache / repo.replace("/", "_")
    else:
        dest = temp / repo.replace("/", "_")
        git("init", "-q", dest)
        git("-C", dest, "fetch", "--no-tags", "--depth=1",
            "https://github.com/" + repo + ".git", commit)
    if git("-C", dest, "rev-parse", commit + "^{commit}").decode().strip() != commit:
        raise ValueError("Commit mismatch for " + repo)
    return dest


def copy_tree(repo, commit, prefix, target, tarpath):
    with tarpath.open("wb") as out:
        subprocess.run(["git", "-C", str(repo), "archive", "--format=tar", commit, prefix],
                       stdout=out, check=True)
    with tarfile.open(tarpath) as data:
        for entry in data:
            path = PurePosixPath(entry.name)
            if path.is_absolute() or ".." in path.parts or "\\" in entry.name:
                raise ValueError("Unsafe archive path: " + entry.name)
            if path == PurePosixPath(prefix):
                continue
            if PurePosixPath(prefix) not in path.parents:
                if entry.isdir() and path in PurePosixPath(prefix).parents:
                    continue
                raise ValueError("Path moved outside the selected skill: " + entry.name)
            dst = target / path.relative_to(prefix)
            if entry.isdir():
                dst.mkdir(parents=True, exist_ok=True)
            elif entry.isfile():
                dst.parent.mkdir(parents=True, exist_ok=True)
                with data.extractfile(entry) as src, dst.open("wb") as out:
                    shutil.copyfileobj(src, out)
                dst.chmod(0o755 if entry.mode & 0o111 else 0o644)
            else:
                raise ValueError("Archive contains a link or special file: " + entry.name)


def adjust(path, name):
    data = path.read_bytes().decode("utf-8")
    match = re.fullmatch(r"---\r?\n(.*?)\r?\n---\r?\n(.*)", data, re.DOTALL)
    if not match or not re.search(r"(?m)^name: ", match[1]):
        raise ValueError("Invalid upstream skill frontmatter: " + str(path))
    if not re.search(r"(?m)^description:", match[1]):
        raise ValueError("Missing skill description: " + str(path))
    front = re.sub(r"(?m)^name: [^\r\n]+", "name: " + name, match[1])
    edits = []
    if front != match[1]:
        edits.append("名稱調整為本機 Claude Code 專案名稱")
    front, count = re.subn(r"(?m)^hooks:[^\r\n]*(?:\r?\n[ \t][^\r\n]*)*", "", front)
    if count:
        edits.append("不啟用上游的自動 hooks")
    if name in {"clone-website", "scroll-world"}:
        if not re.search(r"(?m)^disable-model-invocation:", front):
            front += "\ndisable-model-invocation: true"
        guard = ("僅處理使用者有權重製的頁面，不繞過登入、付費牆或存取控制。"
                 if name == "clone-website" else
                 "使用第三方影片／檔案服務或上傳素材前，先取得使用者對該服務及資料的同意。")
        body = "> 專案安全限制：" + guard + "\n\n" + match[2]
        edits.append("僅手動叫用，並加上專案使用限制")
    else:
        body = match[2]
    if edits:
        path.write_bytes(("---\n" + front.rstrip() + "\n---\n" + body).encode())
    return "；".join(edits) or "未修改上游技能內容"


def same_dir(a, b):
    if a.is_symlink() or b.is_symlink():
        return False
    ap = {p.relative_to(a) for p in a.rglob("*")}
    bp = {p.relative_to(b) for p in b.rglob("*")}
    return ap == bp and all(not (b/p).is_symlink() and
                           ((a/p).is_dir() and (b/p).is_dir() or
                            (a/p).is_file() and (b/p).is_file() and
                            filecmp.cmp(a/p, b/p, shallow=False)) for p in ap)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-cache", type=Path, help="Optional pre-fetched test/cache repositories.")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    destination = root / ".claude" / "skills"
    licenses = "THIRD_PARTY_LICENSES"
    lock = json.loads((root / "superpowers.lock.json").read_text(encoding="utf-8"))
    names = set()
    with tempfile.TemporaryDirectory(prefix="fun-skill-superpowers-") as tmp:
        tmp = Path(tmp)
        stage = tmp / "skills"
        (stage / licenses).mkdir(parents=True)
        for entry in lock:
            repo, sha = entry["repo"], entry["commit"]
            if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo) or not re.fullmatch(r"[0-9a-f]{40}", sha):
                raise ValueError("Invalid pinned GitHub source")
            src = source(repo, sha, tmp, args.source_cache)
            label = repo.replace("/", "--")
            for license_name in entry["notices"]:
                if not re.fullmatch(r"[A-Z][A-Za-z_.-]+", license_name):
                    raise ValueError("Unexpected notice filename")
                (stage / licenses / f"{label}-{license_name}").write_bytes(
                    git("-C", src, "show", f"{sha}:{license_name}"))
            for prefix, name in entry["paths"]:
                if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name) or name in names:
                    raise ValueError("Duplicate or unsafe skill name: " + name)
                names.add(name)
                target = stage / name
                target.mkdir()
                copy_tree(src, sha, prefix, target, tmp / "skill.tar")
                note = adjust(target / "SKILL.md", name)
                (target / "SOURCE.md").write_text(
                    f"# 來源 / Source\n\n- 上游：https://github.com/{repo}\n"
                    f"- 固定 commit：`{sha}`（{entry['date']}）\n"
                    f"- 原始目錄：https://github.com/{repo}/tree/{sha}/{prefix}\n"
                    f"- 授權：`../{licenses}/{label}-LICENSE`\n"
                    f"- 處理：{note}。\n", encoding="utf-8")
        for component in (root / ".claude", destination, destination / licenses):
            if component.is_symlink() or component.exists() and not component.is_dir():
                raise ValueError(f"Unsafe project path: {component}")
        files = [(p, destination / licenses / p.name) for p in sorted((stage / licenses).iterdir())]
        dirs = [(stage / n, destination / n) for n in sorted(names)]
        file_exists = lambda p: p.exists() or p.is_symlink()
        conflicts = [str(b.relative_to(root)) for a,b in dirs
                     if file_exists(b) and (not b.is_dir() or not same_dir(a,b))]
        conflicts += [str(b.relative_to(root)) for a,b in files if file_exists(b)
                      and (b.is_symlink() or not b.is_file() or not filecmp.cmp(a,b,shallow=False))]
        if conflicts:
            raise SystemExit("Nothing overwritten. Conflicts:\n" + "\n".join(conflicts))
        (destination / licenses).mkdir(parents=True, exist_ok=True)
        created = 0
        for a,b in dirs:
            if not b.exists():
                shutil.copytree(a,b)
                created += 1
        for a,b in files:
            if not b.exists():
                with b.open("xb") as out, a.open("rb") as src:
                    shutil.copyfileobj(src,out)
        print(f"{len(names)} skills verified; {created} added, {len(names)-created} already present.")


if __name__ == "__main__":
    main()
