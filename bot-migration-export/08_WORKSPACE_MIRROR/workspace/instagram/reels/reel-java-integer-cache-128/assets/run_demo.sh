#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
JDK="${JDK_HOME:-/workspace/.tools/jdk-17.0.20.1+1}"
"$JDK/bin/javac" "$ROOT/CacheDemo.java" -d "$ROOT"
"$JDK/bin/java" -cp "$ROOT" CacheDemo
