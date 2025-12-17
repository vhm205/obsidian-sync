# Tasks: Obsidian GitHub Sync

**Input**: Design documents from `/specs/001-obsidian-github-sync/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: Tests are included in the final "Polish" phase, as they were not explicitly requested as a TDD prerequisite.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure.

- [X] T001 Create project directories: `src/obsidian_sync/commands`, `src/obsidian_sync/logic`, `tests/integration`, `tests/unit`
- [X] T002 Create `pyproject.toml` and add dependencies: `typer`, `gitpython`, `pytest`, `python-crontab`
- [X] T003 [P] Create empty `__init__.py` files in `src/obsidian_sync`, `src/obsidian_sync/commands`, and `src/obsidian_sync/logic`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented.

- [X] T004 Define data models for `SyncConfiguration` in `src/obsidian_sync/models.py`
- [X] T005 [P] Create the main CLI application skeleton using Typer in `src/obsidian_sync/main.py`
- [X] T006 Implement the core Git operations wrapper (status, add, commit, push, pull) in `src/obsidian_sync/logic/git_ops.py`

**Checkpoint**: Foundation ready - user story implementation can now begin.

---

## Phase 3: User Story 1 - First-Time Sync (Priority: P1) 🎯 MVP

**Goal**: A user can initialize a new sync configuration and perform an initial push of their vault.

**Independent Test**: Run `obsidian-sync init --repo-url <URL>` and verify the vault contents appear in the remote repository.

### Implementation for User Story 1

- [X] T007 [US1] Implement Obsidian vault auto-detection logic for macOS, Windows, and Linux in `src/obsidian_sync/logic/vault.py`
- [X] T008 [US1] Implement the `init` command logic in `src/obsidian_sync/commands/init.py` to handle vault detection, config creation, and the initial Git push.
- [X] T009 [US1] Register the `init` command in the main Typer application in `src/obsidian_sync/main.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently.

---

## Phase 4: User Story 2 - Manual Sync (Priority: P1)

**Goal**: A user can manually push and pull changes between their local vault and the remote repository.

**Independent Test**: Make a local change, run `obsidian-sync push`, and verify it appears on GitHub. Make a remote change, run `obsidian-sync pull`, and verify it appears locally.

### Implementation for User Story 2

- [X] T010 [US2] Implement the `push` and `pull` command logic in `src/obsidian_sync/commands/sync.py`
- [X] T011 [US2] Register the `push` and `pull` commands in the main Typer application in `src/obsidian_sync/main.py`

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently.

---

## Phase 5: User Story 3 - Automated Sync Setup (Priority: P2)

**Goal**: A user can generate the necessary command to set up a scheduled task for automatic syncing.

**Independent Test**: Run `obsidian-sync cron-setup --schedule "..."` and verify the correct system-specific command is displayed.

### Implementation for User Story 3

- [X] T012 [US3] Implement the `cron-setup` command logic in `src/obsidian_sync/commands/schedule.py` to detect the OS and generate the appropriate scheduler command.
- [X] T013 [US3] Register the `cron-setup` command in the main Typer application in `src/obsidian_sync/main.py`

**Checkpoint**: All user stories should now be independently functional.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories.

- [X] T014 [P] Implement robust error handling and user-friendly messages across all commands.
- [X] T015 [P] Write unit tests for `vault.py` logic in `tests/unit/test_vault.py`
- [X] T016 [P] Write unit tests for `git_ops.py` logic in `tests/unit/test_git_ops.py`
- [X] T017 [P] Write integration tests for the `init`, `push`, and `pull` command flows in `tests/integration/`
- [X] T018 [P] Update `README.md` with full installation and usage instructions based on `quickstart.md`
- [X] T019 [P] Final validation of all commands and options.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Can start immediately.
- **Foundational (Phase 2)**: Depends on Setup completion. BLOCKS all user stories.
- **User Stories (Phase 3-5)**: All depend on Foundational phase completion.
- **Polish (Phase 6)**: Depends on all desired user stories being complete.

### User Story Dependencies

- All user stories are independent and can be implemented in any order after the Foundational phase, but following the priority order (US1 → US2 → US3) is recommended.

### Parallel Opportunities

- **T003** can run in parallel with T002.
- After the Foundational phase, **User Stories 1, 2, and 3 can be developed in parallel**.
- All Polish tasks (T014-T019) can be worked on in parallel.
- Within each story, the implementation can be done by one developer, but the tasks are granular enough for hand-off.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1.  Complete Phase 1: Setup
2.  Complete Phase 2: Foundational
3.  Complete Phase 3: User Story 1
4.  **STOP and VALIDATE**: Test the `init` command independently. This provides the core value of setting up the sync.

### Incremental Delivery

1.  Complete Setup + Foundational → Foundation ready.
2.  Add User Story 1 (`init`) → Test independently → **MVP is ready**.
3.  Add User Story 2 (`push`/`pull`) → Test independently → Core manual sync is ready.
4.  Add User Story 3 (`cron-setup`) → Test independently → Automation feature is ready.
5.  Complete Polish phase → Production-ready application.
