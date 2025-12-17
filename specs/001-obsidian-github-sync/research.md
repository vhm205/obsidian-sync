# Research & Decisions for Obsidian GitHub Sync

This document outlines the technology choices and rationale for the "Obsidian GitHub Sync" CLI tool.

## 1. CLI Framework

**Decision**: `Typer`

**Rationale**: 
- `Typer` is a modern Python CLI library built on top of `Click`.
- It uses Python type hints to define commands and options, which leads to cleaner, more readable, and self-documenting code.
- It provides excellent developer experience with features like automatic help generation and shell autocompletion.
- While `argparse` is built-in, it is significantly more verbose. `Typer` offers the power of `Click` with a more elegant and modern API, making it ideal for a new project.

**Alternatives Considered**:
- **`argparse`**: The standard library option. Rejected due to verbosity and less intuitive handling of sub-commands.
- **`click`**: A powerful and popular choice. `Typer` was chosen over `Click` as it provides a simpler, more modern interface on top of `Click`'s robust foundation.

## 2. Git Interaction

**Decision**: `GitPython`

**Rationale**:
- `GitPython` provides a high-level, object-oriented API for interacting with Git repositories. This will result in more readable and maintainable code compared to manually calling `git` commands.
- It simplifies complex operations like checking repository status, handling branches, and iterating through commits.
- While it is in maintenance mode, it is stable and widely used, making it a reliable choice for this project's needs.

**Alternatives Considered**:
- **`subprocess` module**: Calling `git` directly via `subprocess` would work, but it would require manual parsing of `stdout` and `stderr`, more complex error handling, and would be less "Pythonic." This would increase development time and reduce code clarity.
- **`pygit2`**: Provides bindings for `libgit2`. It is known for being faster but can be more complex to use than `GitPython`. For this application's needs, the simplicity and readability of `GitPython` are more valuable than raw performance.

## 3. Cross-Platform Scheduled Tasks

**Decision**: The CLI will provide a command to help users configure their native OS scheduler (`cron` on Linux/macOS, Task Scheduler on Windows).

**Rationale**:
- A robust, system-level scheduling solution is required. Relying on a continuously running Python script with an in-process scheduler (like `schedule` or `APScheduler`) is brittle and not suitable for this use case.
- The CLI can detect the user's operating system and provide the exact commands to set up the scheduled task, or even attempt to configure it directly.
- For Linux/macOS, the `python-crontab` library can be used to programmatically manage cron jobs.
- For Windows, the native `schtasks.exe` command can be invoked using the `subprocess` module.

**Alternatives Considered**:
- **`APScheduler`**: A powerful in-process scheduler. Rejected because it would require the script to run as a long-running daemon, which is overly complex for this application and less reliable than using the OS's native scheduler.
- **`schedule`**: A simple in-process scheduler. Rejected for the same reasons as `APScheduler`.
