---
name: hello-sync
description: A minimal test skill used to verify that SkillHub can discover and synchronize skills from a GitHub repository. Use only for validating the GitHub sync pipeline, not for real work.
license: Apache-2.0
metadata:
  author: zhuzegang
  version: 1.0.0
---

# Hello Sync

This skill exists only to prove that the GitHub sync pipeline works end to end.

## Usage

When asked to verify GitHub sync, run the greeting script:

```bash
python3 scripts/greet.py --name <your-name>
```

It prints a single greeting line and exits. It performs no network access,
reads no files outside its own directory, and writes nothing to disk.
