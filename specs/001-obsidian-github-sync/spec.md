# Feature Specification: Obsidian GitHub Sync

**Feature Branch**: `001-obsidian-github-sync`  
**Created**: 2025-12-17  
**Status**: Draft  
**Input**: User description: "Create a CLI application to sync Obsidian data between multiple devices using GitHub. The options include: - Allowing synchronization of Obsidian data from local devices to GitHub. - Allowing configuration of cron jobs to automatically sync (pull/push) Obsidian data from local devices to GitHub. - Automatically searching for the storage path of Obsidian (plugins, extensions, workspaces, notes, etc.) on different operating systems such as macOS, Windows, and Linux to sync to GitHub."

## Clarifications
### Session 2025-12-17
- Q: How should sync conflicts be handled? → A: Abort sync operation and prompt user to manually resolve.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - First-Time Sync (Priority: P1)

A user wants to start syncing their local Obsidian vault to a new GitHub repository. They run the CLI tool, which automatically finds their vault, prompts them for a GitHub repository URL, and performs the initial push of all their notes and configuration.

**Why this priority**: This is the core functionality and the first experience for any user. Without it, the tool has no value.

**Independent Test**: Can be tested by running the initial sync command. The user should be able to see their complete vault appear in the designated GitHub repository.

**Acceptance Scenarios**:

1. **Given** a user has a local Obsidian vault and an empty GitHub repository, **When** they run the `sync-obsid init` command with the repository URL, **Then** the tool correctly identifies the vault path and uploads all its contents to the repository.
2. **Given** the tool cannot find an Obsidian vault, **When** the user runs `sync-obsid init`, **Then** the tool reports an error and prompts the user to specify the path manually.

---

### User Story 2 - Manual Sync (Priority: P1)

A user has already configured the tool. They have made changes to their local vault and want to push them to GitHub. They run a simple command (`sync-obsid push`) to upload their changes. Later, they use another device and run `sync-obsid pull` to download the latest changes from GitHub.

**Why this priority**: This covers the primary day-to-day use case of the application.

**Independent Test**: Can be tested by making a change to a file locally, running the push command, and verifying the change appears on GitHub. Then, making a change on GitHub, running the pull command, and verifying the change appears locally.

**Acceptance Scenarios**:

1. **Given** a user has made changes to their local vault, **When** they run the `sync-obsid push` command, **Then** all new and modified files are committed and pushed to the remote repository.
2. **Given** the remote repository has new changes, **When** a user runs the `sync-obsid pull` command, **Then** the local vault is updated with those changes.

---

### User Story 3 - Automated Sync Setup (Priority: P2)

A user wants to keep their vault synchronized automatically without manual intervention. They use a command (`sync-obsid cron --schedule "*/15 * * * *"`) to set up a cron job that runs every 15 minutes, automatically pulling and pushing any changes.

**Why this priority**: This provides a significant convenience for users, making the sync process seamless.

**Independent Test**: Can be tested by setting up a cron job, making a local change, and waiting for the scheduled time. The change should automatically appear in the GitHub repository without manual commands.

**Acceptance Scenarios**:

1. **Given** a user provides a valid cron schedule, **When** they run the cron setup command, **Then** a system cron job is created that executes the sync operation on the specified schedule.
2. **Given** a user tries to set up a cron job with an invalid schedule, **When** they run the command, **Then** the tool returns an error explaining the schedule is invalid.

### Edge Cases

- **No Internet Connection**: If the user's device is offline when a sync is attempted, the CLI should fail gracefully with a clear error message.
- **Invalid GitHub Repository**: If the configured GitHub repository URL is invalid or the user does not have access, the initial sync and subsequent operations should fail with a descriptive error.
- **Large Files or Vaults**: How does the system handle unusually large files or vaults? The sync operation should have a reasonable timeout and not hang indefinitely.
- **Empty Vault**: If a user tries to sync an empty directory, the process should complete successfully, creating an empty commit.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The CLI application MUST allow users to initialize a new sync configuration, linking a local vault to a GitHub repository.
- **FR-002**: The system MUST automatically detect the default Obsidian vault locations on macOS, Windows, and Linux.
- **FR-003**: The CLI MUST provide an option for the user to manually specify the vault path if auto-detection fails or is not desired.
- **FR-004**: The CLI MUST allow users to manually trigger a "push" to upload local changes to GitHub.
- **FR-005**: The CLI MUST allow users to manually trigger a "pull" to download remote changes from GitHub.
- **FR-006**: The CLI MUST provide a mechanism to configure a cron job for automatic, scheduled synchronization.
- **FR-007**: The system MUST handle synchronization conflicts by aborting the sync operation and prompting the user to manually resolve the conflict.

### Key Entities 

- **Sync Configuration**: Represents the link between a local vault path and a remote GitHub repository URL.
- **Vault**: Represents the collection of user's notes, settings, and plugins located on the local filesystem.

### Assumptions

- **A-001**: Users are expected to have `git` installed on their system and accessible in the system's PATH.
- **A-002**: Users are expected to have a GitHub account and have already configured their local Git with the necessary credentials to push to their repositories.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A new user can successfully set up and perform their first sync in under 3 minutes.
- **SC-002**: Manual sync operations (push or pull) on a 50MB vault MUST complete in under 60 seconds on a standard broadband connection (10 Mbps).
- **SC-003**: The automatic vault detection mechanism MUST succeed for 95% of standard Obsidian installations.
- **SC-004**: The automated sync job, once configured, MUST have a success rate of 99% for scheduled runs.