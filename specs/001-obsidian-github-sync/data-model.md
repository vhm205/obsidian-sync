# Data Model for Obsidian GitHub Sync

This document defines the key data entities for the application.

## 1. Sync Configuration

Represents the mapping between a local Obsidian vault and a remote GitHub repository. This configuration will be stored in a JSON file on the user's local machine (e.g., `~/.config/obsidian-sync/config.json`).

**Attributes**:

-   `vault_path` (string, required): The absolute path to the local Obsidian vault directory.
-   `repo_url` (string, required): The SSH or HTTPS URL of the remote GitHub repository.
-   `last_sync_time` (string, optional): An ISO 8601 timestamp of the last successful sync.

**Example JSON**:
```json
{
  "vaults": [
    {
      "vault_path": "/Users/jane/Documents/ObsidianVault",
      "repo_url": "git@github.com:jane/obsidian-sync.git",
      "last_sync_time": "2025-12-17T10:00:00Z"
    }
  ]
}
```

## 2. Vault

Represents the user's collection of notes, settings, and plugins on the local filesystem. This is not a data model that the application creates, but rather one that it interacts with. The application logic will need to be aware of the typical structure of an Obsidian vault.

**Key Directories/Files to Sync**:
-   `*.md` (Markdown notes)
-   `.obsidian/` (Core Obsidian settings and workspace layouts)
    -   `plugins/`
    -   `workspace.json`
    -   `hotkeys.json`
    -   `config`
-   Attachment files (images, PDFs, etc., typically in a user-defined folder)
