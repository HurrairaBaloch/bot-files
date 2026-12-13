#!/bin/bash
# 2026-10-29 sandbox for neon-skills-hired-faster (nothing listens on :3000 = what a recruiter's laptop sees)
echo '$ curl http://localhost:3000'; curl -sS http://localhost:3000 2>&1; echo "exit=$?"
echo '$ curl -sI https://example.com | head -1'; curl -sI https://example.com | head -1
curl --version | head -1
