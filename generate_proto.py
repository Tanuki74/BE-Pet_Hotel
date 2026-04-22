"""Generate Python gRPC files from all proto definitions in this repository."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent
PROTO_DIR = ROOT_DIR / "proto"
GENERATED_DIR = ROOT_DIR / "generated"


def generate_proto() -> int:
    GENERATED_DIR.mkdir(exist_ok=True)
    (GENERATED_DIR / "__init__.py").touch()

    proto_files = sorted(PROTO_DIR.glob("*.proto"))
    if not proto_files:
        print("No .proto files found in proto/")
        return 1

    cmd = [
        sys.executable,
        "-m",
        "grpc_tools.protoc",
        f"-I{PROTO_DIR}",
        f"--python_out={GENERATED_DIR}",
        f"--pyi_out={GENERATED_DIR}",
        f"--grpc_python_out={GENERATED_DIR}",
        *[str(proto_file) for proto_file in proto_files],
    ]

    result = subprocess.run(cmd, cwd=ROOT_DIR, capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stderr.strip() or "Failed to generate proto files")
        return result.returncode

    fix_generated_imports(GENERATED_DIR)
    print(f"Generated {len(proto_files)} proto file set(s) into {GENERATED_DIR.name}/")
    return 0


def fix_generated_imports(generated_dir: Path) -> None:
    for grpc_file in generated_dir.glob("*_pb2_grpc.py"):
        content = grpc_file.read_text(encoding="utf-8")
        updated = re.sub(
            r"^import (\w+_pb2) as",
            r"from generated import \1 as",
            content,
            flags=re.MULTILINE,
        )
        if updated != content:
            grpc_file.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    raise SystemExit(generate_proto())