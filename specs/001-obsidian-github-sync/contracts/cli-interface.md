# CLI Interface for Obsidian GitHub Sync

This document defines the command-line interface for the `obsidian-sync` tool.

The main command is `obsidian-sync`.

## Commands

### `obsidian-sync init`

Initializes a new sync configuration.

-   **Arguments**:
    -   `--vault-path` (string, optional): Absolute path to the Obsidian vault. If not provided, the tool will attempt to auto-detect it.
    -   `--repo-url` (string, required): The SSH or HTTPS URL of the remote GitHub repository to sync with.
-   **Behavior**:
    -   Creates the configuration file (`~/.config/obsidian-sync/config.json`).
    -   Adds the vault and repository mapping.
    -   Performs an initial commit and push of the vault's contents to the remote repository.

### `obsidian-sync push`

Manually pushes local changes to the remote repository.

-   **Arguments**:
    -   `--vault-path` (string, optional): The path to the vault to sync. If not provided, it will sync the vault from the config file in the current directory, or the only configured vault.
-   **Behavior**:
    -   Commits all new and changed files in the local vault.
    -   Pushes the commits to the corresponding remote GitHub repository.

### `obsidian-sync pull`

Manually pulls remote changes from the repository.

-   **Arguments**:
    -   `--vault-path` (string, optional): The path to the vault to sync. If not provided, it will sync the vault from the config file in the current directory, or the only configured vault.
-   **Behavior**:
    -   Fetches and merges changes from the remote GitHub repository into the local vault.

### `obsidian-sync cron-setup`

Helps the user set up a scheduled task to run the sync automatically.

-   **Arguments**:
    -   `--schedule` (string, required): The schedule in cron format (e.g., `"*/15 * * * *"` for every 15 minutes).
-   **Behavior**:
    -   Detects the user's OS.
    -   Generates and displays the appropriate command to add a new job to the system's scheduler (`cron` for Linux/macOS, Task Scheduler for Windows).
    -   May attempt to add the job automatically if it has the necessary permissions.
