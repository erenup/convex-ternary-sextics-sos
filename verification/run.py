#!/usr/bin/env python3
"""Fail-closed entry point for the exact verification checks."""
import sys

sys.dont_write_bytecode = True

import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LABEL = "convex-ternary-sextics exact verification"

CHILDREN = [
    (
        "core/checkers/check_q2_convex_sextic.py",
        "core/checkers/check_q2_convex_sextic.out",
        "ccd2dddc1f61040ef89b6ebf1ef6493f2d5db24610c947c75ab78df91b703ad5",
        "1c584f1c5b3daa0cbf0a4c70e6a5a7045ae83c501184f02708c20872cd78c967",
    ),
    (
        "core/checkers/check_conj73_counterexample.py",
        "core/checkers/check_conj73_counterexample.out",
        "185ab06013aa8e8901ed9ae85b0fb2ed1fcd4a360470a2db6b7dcd07c853c0ea",
        "55c254fbee45f73d3bca25a52b2039f9074fe264cc3d450b9cbfc5471ed696df",
    ),
    (
        "core/checkers/check_rank_one_pencils.py",
        "core/checkers/check_rank_one_pencils.out",
        "d868542f9dac74cd0ec99152c2c9b26cd1f1930c85448fc17b15c11091c2f0df",
        "faed0f2bedf48ff90fd3251203c3dbf9080994d94de1193dc7d48b7eba1de72b",
    ),
]


def fail(message):
    raise SystemExit("FAIL: " + message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inventory(root=HERE):
    result = {}
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root).as_posix()
        if any(part.startswith("__pycache__") for part in path.parts):
            fail("bytecode cache: " + relative)
        if path.is_symlink():
            fail("symbolic link: " + relative)
        if path.is_file():
            result[relative] = path.read_bytes()
    return result


def manifest_bytes(files):
    return "".join(
        digest(data) + "  " + name + "\n"
        for name, data in sorted(files.items())
        if name != "SHA256SUMS"
    ).encode()


def validate(files):
    if "SHA256SUMS" not in files:
        fail("missing manifest")
    records = {}
    for line in files["SHA256SUMS"].decode().splitlines():
        parts = line.split("  ", 1)
        if len(parts) != 2 or len(parts[0]) != 64:
            fail("manifest syntax")
        if parts[1] in records:
            fail("duplicate manifest entry")
        records[parts[1]] = parts[0]
    if set(records) != set(files) - {"SHA256SUMS"}:
        fail("manifest coverage")
    for name, expected in sorted(records.items()):
        if digest(files[name]) != expected:
            fail("manifest mismatch: " + name)
    for checker, output, checker_sha, output_sha in CHILDREN:
        if digest(files.get(checker, b"")) != checker_sha:
            fail("checker binding: " + checker)
        if digest(files.get(output, b"")) != output_sha:
            fail("recorded output binding: " + output)


def negative_control(files):
    with tempfile.TemporaryDirectory(prefix="cts-negative-") as directory:
        copy_root = Path(directory) / "verification"
        shutil.copytree(HERE, copy_root, ignore=shutil.ignore_patterns("__pycache__"))
        changed = copy_root / CHILDREN[0][0]
        changed.chmod(0o644)
        changed.write_bytes(changed.read_bytes() + b"\n# negative control\n")
        try:
            validate(inventory(copy_root))
        except SystemExit:
            pass
        else:
            fail("negative control accepted")
        if not copy_root.exists():
            fail("negative control copy disappeared unexpectedly")


def run_checker(relative, optimized, seed):
    command = [sys.executable, "-I"]
    if optimized:
        command.append("-O")
    command.append(str(HERE / relative))
    environment = {
        "PATH": os.defpath,
        "LC_ALL": "C.UTF-8",
        "PYTHONHASHSEED": seed,
    }
    completed = subprocess.run(
        command,
        cwd=ROOT,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=environment,
        timeout=3600,
        check=False,
    )
    if completed.returncode != 0:
        fail("checker exit status: " + relative)
    if completed.stderr:
        fail("checker standard error: " + relative)
    return completed.stdout


def main():
    files = inventory()
    validate(files)
    negative_control(files)
    for checker, _, _, output_sha in CHILDREN:
        outputs = {
            run_checker(checker, False, "1"),
            run_checker(checker, True, "1"),
            run_checker(checker, False, "8675309"),
        }
        if len(outputs) != 1:
            fail("checker output differs across modes: " + checker)
        output = outputs.pop()
        if digest(output) != output_sha:
            fail("checker output hash: " + checker)
        sys.stdout.write(output.decode())
        print("PASS: " + checker + " (normal, optimized, hash-seed)")
    print("PASS: negative control rejected")
    print("PASS: verification manifest authenticated")
    print("RESULT: PASS " + LABEL)


if __name__ == "__main__":
    main()
