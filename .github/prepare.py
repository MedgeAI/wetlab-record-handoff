"""Create a reproducible supplier export from a single public upstream revision."""
import argparse
import ast
import hashlib
import json
import subprocess
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = "wetlab-record-handoff"
PREFIX = "skills/" + SKILL + "/"
ENTRY = ("SKILL.md", "agents/openai.yaml")
SHARED = (
    "scripts/start.py", "scripts/finish.py", "scripts/record_format.py", "scripts/delivery_fields.py",
    "scripts/preflight.py", "references/meta.schema.json", "references/schema.md",
)
FILES = sorted(ENTRY + SHARED)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def load_files(revision):
    records = git("ls-tree", "-rz", revision, "--", PREFIX).decode().split("\0")
    modes = {}
    for rec in filter(None, records):
        info, path = rec.split("\t", 1)
        mode, kind, oid = info.split()
        if not path.startswith(PREFIX) or (mode, kind) != ("100644", "blob"):
            raise ValueError("Unexpected entry type in supplier subtree")
        modes[path[len(PREFIX):]] = oid
    if sorted(modes) != FILES:
        raise ValueError("Supplier manifest changed. Review the allowlist before publishing.")
    files = {}
    for path, oid in modes.items():
        if int(git("cat-file", "-s", oid)) > 1024 * 1024:
            raise ValueError("Unexpected source size")
        data = git("cat-file", "blob", oid).decode("utf-8").replace("\r\n", "\n")
        if path in SHARED and git("show", revision + ":" + path).decode("utf-8").replace("\r\n", "\n") != data:
            raise ValueError("Upstream source and export differ: " + path)
        if path.endswith(".py"):
            ast.parse(data, filename=path)
        if path.endswith(".json"):
            json.loads(data)
        if path == "SKILL.md" and "\nname: " + SKILL + "\n" not in data:
            raise ValueError("Wrong skill name")
        files[path] = data.encode("utf-8")
    return files


def prepare(source, directory):
    revision = git("rev-parse", "--verify", source + "^{commit}").decode().strip()
    files = load_files(revision)
    # Never run upstream code here. Only the explicitly listed regular files can be staged.
    for path in FILES:
        dest = ROOT / path
        if dest.is_symlink() or dest.parent.is_symlink() or not dest.resolve().is_relative_to(ROOT):
            raise ValueError("Unexpected destination")
        dest.parent.mkdir(exist_ok=True)
        dest.write_bytes(files[path])
    git("add", "--", *FILES)
    staged = set(git("diff", "--cached", "--name-only", "-z").decode().split("\0")) - {""}
    if not staged.issubset(FILES):
        raise ValueError("Unexpected staged files")
    for name, data in files.items():
        if git("show", ":" + name) != data:
            raise ValueError("Staged bytes differ: " + name)
    directory.mkdir(parents=True, exist_ok=True)
    output = directory / (SKILL + ".zip")
    with ZipFile(output, "x") as bundle:
        for name in FILES:
            entry = ZipInfo(SKILL + "/" + name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            bundle.writestr(entry, files[name])
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    print("source=" + revision)
    print("sha256=" + digest)
    print("tag=handoff-" + digest[:16])
    print("changed=" + ("true" if staged else "false"))


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("source")
    cli.add_argument("directory", type=Path)
    args = cli.parse_args()
    prepare(args.source, args.directory)
