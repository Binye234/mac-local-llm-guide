# AGENTS.md

This is a Chinese-language educational guide (markdown book) about running LLMs locally on Mac.

## Repository structure

- `00-前言.md` — preface: audience, prerequisites, how to use
- `01-LLM基础.md` through `14-LLM安全、对齐与攻击.md` — sequential chapters
- `15-项目实验.md` — capstone project: build a complete local LLM system
- `附录A-术语表.md` — glossary of terms
- `附录B-推荐资源.md` — recommended reading and resources
- `附录C-习题参考答案.md` — answer key for exercises
- `images/` — embedded screenshots/figures

## No build / no tooling

This repo contains **only markdown files and images**. There is no build system, package manager, test runner, linter, formatter, typechecker, CI, or config files of any kind. Treat all edits as plain markdown modifications.

## Key conventions

- All content is in **Simplified Chinese** — keep language consistent.
- Chapters are designed to be read sequentially; cross-references between chapters use relative markdown links.
- Code blocks use `bash`, `python`, `yaml` or plain labels — match existing style.
- Each chapter has a consistent structure: `## 本章目标` → content → `## 本章习题` → `## 本章总结`.
- The capstone project (`15-项目实验.md`) uses FastAPI + llama.cpp + RAG + Agent patterns.

## What an agent should know

- There is nothing to install, build, or run. No commands to remember.
- No tests exist. No test framework. No verification step beyond visual review.
- Images live in `images/` and are referenced by relative path from the chapter markdown files.
- If asked to add content, reference the existing chapter structure and Chinese-language prose style.
