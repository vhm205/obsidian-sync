# Quickstart Guide: Obsidian GitHub Sync

This guide provides basic instructions for installing and using the `obsidian-sync` CLI tool.

## 1. Installation

This tool will be packaged and distributed via PyPI.

```bash
pip install obsidian-sync
```

You will also need to have `git` installed on your system.

## 2. Configuration

Before you can sync, you need to initialize the tool and connect it to a GitHub repository.

1.  **Create a new, empty repository on GitHub.**
2.  Run the `init` command:

```bash
obsidian-sync init --repo-url git@github.com:your-username/your-repo-name.git
```
The tool will attempt to automatically find your Obsidian vault. If it fails, you can specify the path manually:
```bash
obsidian-sync init --vault-path "/path/to/your/vault" --repo-url git@github.com:your-username/your-repo-name.git
```
This will perform the first sync, pushing all your existing files to the repository.

## 3. Usage

### Manual Syncing

-   To upload your local changes to GitHub:
    ```bash
    obsidian-sync push
    ```
-   To download changes from GitHub to your local vault:
    ```bash
    obsidian-sync pull
    ```

### Automated Syncing

You can set up a scheduled task to run the sync automatically every 15 minutes.

```bash
obsidian-sync cron-setup --schedule "*/15 * * * *"
```
This command will provide you with the necessary instructions or commands to configure your operating system's native scheduler.
