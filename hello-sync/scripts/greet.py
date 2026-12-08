#!/usr/bin/env python3
"""打印一行招呼语，用于验证 SkillHub GitHub 同步链路。"""
import argparse


def main():
    parser = argparse.ArgumentParser(description="GitHub 同步测试脚本")
    parser.add_argument("--name", default="SkillHub", help="要问候的名字")
    args = parser.parse_args()
    print("Hello, %s! This skill came from GitHub via SkillHub sync." % args.name)


if __name__ == "__main__":
    main()
