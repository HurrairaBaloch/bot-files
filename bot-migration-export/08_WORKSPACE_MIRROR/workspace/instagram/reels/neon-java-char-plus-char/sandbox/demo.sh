#!/bin/bash
set -e; cd "$(dirname "$0")"; J=/workspace/.tools/jdk-17.0.20.1+1/bin
$J/java -version 2>&1 | head -1
$J/javac CharDemo.java && $J/java CharDemo
