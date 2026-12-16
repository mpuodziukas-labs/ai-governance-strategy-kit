#!/bin/bash
# Planted-failure demo for the README first screen: runs on a scratch copy or a temp file,
# never edits the tree. Expected exit code: 1.
s=$(mktemp -d "${TMPDIR:-/tmp}/it.XXXXXX") && cp -R govkit data "$s"/ && cd "$s" && sed '3s/human_oversight: [^}]*}/human_oversight: ""}/' data/inventory.yaml > data/inv.new && cat data/inv.new > data/inventory.yaml && PYTHONDONTWRITEBYTECODE=1 python3 -m govkit.generate out
