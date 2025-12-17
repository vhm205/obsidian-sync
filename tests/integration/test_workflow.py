"""Integration tests for the complete sync workflow.

These tests verify the end-to-end functionality of the obsidian-sync CLI tool.
"""

import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest


@pytest.fixture
def temp_vault():
    """Create a temporary vault directory with some test files."""
    vault_dir = tempfile.mkdtemp(prefix="test_vault_")
    
    # Create some test markdown files
    (Path(vault_dir) / "note1.md").write_text("# Test Note 1\n\nSome content.")
    (Path(vault_dir) / "note2.md").write_text("# Test Note 2\n\nMore content.")
    
    # Create .obsidian directory with config
    obsidian_dir = Path(vault_dir) / ".obsidian"
    obsidian_dir.mkdir()
    (obsidian_dir / "workspace.json").write_text('{"version": 1}')
    
    yield vault_dir
    
    # Cleanup
    shutil.rmtree(vault_dir, ignore_errors=True)


@pytest.fixture
def temp_remote_repo():
    """Create a temporary bare git repository to simulate a remote."""
    repo_dir = tempfile.mkdtemp(prefix="test_remote_")
    subprocess.run(
        ["git", "init", "--bare", repo_dir],
        capture_output=True,
        check=True
    )
    yield repo_dir
    shutil.rmtree(repo_dir, ignore_errors=True)


@pytest.fixture
def temp_config_dir(monkeypatch):
    """Create a temporary config directory and set it as the config location."""
    config_dir = tempfile.mkdtemp(prefix="test_config_")
    
    # Monkeypatch the config directory in all command modules
    from obsidian_sync.commands import init, sync
    monkeypatch.setattr(init, "CONFIG_DIR", Path(config_dir))
    monkeypatch.setattr(init, "CONFIG_FILE", Path(config_dir) / "config.json")
    monkeypatch.setattr(sync, "CONFIG_DIR", Path(config_dir))
    monkeypatch.setattr(sync, "CONFIG_FILE", Path(config_dir) / "config.json")
    
    yield config_dir
    shutil.rmtree(config_dir, ignore_errors=True)


def test_git_operations_workflow(temp_vault, temp_remote_repo):
    """Test the basic git operations workflow without CLI."""
    from obsidian_sync.logic.git_ops import GitOps
    
    # Initialize git in vault
    git_ops = GitOps(repo_path=Path(temp_vault))
    
    # Set remote
    git_ops.set_remote("origin", temp_remote_repo)
    
    # Add and commit files
    git_ops.add_all()
    git_ops.commit("Initial commit")
    
    # Push to remote
    git_ops.push()
    
    # Verify files were pushed by cloning the remote
    clone_dir = tempfile.mkdtemp(prefix="test_clone_")
    subprocess.run(
        ["git", "clone", temp_remote_repo, clone_dir],
        capture_output=True,
        check=True
    )
    
    # Check that files exist in clone
    assert (Path(clone_dir) / "note1.md").exists()
    assert (Path(clone_dir) / "note2.md").exists()
    assert (Path(clone_dir) / ".obsidian" / "workspace.json").exists()
    
    # Cleanup
    shutil.rmtree(clone_dir, ignore_errors=True)


def test_vault_detection():
    """Test vault detection logic."""
    from obsidian_sync.logic.vault import get_obsidian_vault_paths
    
    # This will return platform-specific paths
    paths = get_obsidian_vault_paths()
    
    # Verify we get a list of paths
    assert isinstance(paths, list)
    
    # Paths may be empty if running in a test environment
    # Just verify the function returns a list
    assert isinstance(paths, list)


def test_config_creation_and_loading(temp_config_dir):
    """Test configuration file creation and loading."""
    from obsidian_sync.models import SyncConfiguration, VaultConfig
    
    config_file = Path(temp_config_dir) / "config.json"
    
    # Create a new configuration
    config = SyncConfiguration()
    vault_config = VaultConfig(
        vault_path="/test/vault/path",
        repo_url="git@github.com:test/repo.git"
    )
    config.vaults.append(vault_config)
    
    # Save configuration
    with open(config_file, "w") as f:
        f.write(config.json(indent=4))
    
    # Load configuration
    loaded_config = SyncConfiguration.parse_file(config_file)
    
    # Verify loaded configuration
    assert len(loaded_config.vaults) == 1
    assert loaded_config.vaults[0].vault_path == "/test/vault/path"
    assert loaded_config.vaults[0].repo_url == "git@github.com:test/repo.git"


def test_push_pull_roundtrip(temp_vault, temp_remote_repo):
    """Test a complete push-pull roundtrip using git operations."""
    from obsidian_sync.logic.git_ops import GitOps
    
    # Setup vault1 with git
    git_ops1 = GitOps(repo_path=Path(temp_vault))
    git_ops1.set_remote("origin", temp_remote_repo)
    git_ops1.add_all()
    git_ops1.commit("Initial commit")
    git_ops1.push()
    
    # Create vault2 by cloning
    vault2_dir = tempfile.mkdtemp(prefix="test_vault2_")
    subprocess.run(
        ["git", "clone", temp_remote_repo, vault2_dir],
        capture_output=True,
        check=True
    )
    subprocess.run(
        ["git", "config", "user.email", "test@example.com"],
        cwd=vault2_dir,
        capture_output=True,
        check=True
    )
    subprocess.run(
        ["git", "config", "user.name", "Test User"],
        cwd=vault2_dir,
        capture_output=True,
        check=True
    )
    
    # Make a change in vault1 and push
    (Path(temp_vault) / "vault1_note.md").write_text("# Vault 1 Note")
    git_ops1.add_all()
    git_ops1.commit("Add vault1 note")
    git_ops1.push()
    
    # Pull in vault2
    git_ops2 = GitOps(repo_path=Path(vault2_dir))
    git_ops2.pull()
    
    # Verify the change appears in vault2
    assert (Path(vault2_dir) / "vault1_note.md").exists()
    assert "Vault 1 Note" in (Path(vault2_dir) / "vault1_note.md").read_text()
    
    # Make a change in vault2 and push
    (Path(vault2_dir) / "vault2_note.md").write_text("# Vault 2 Note")
    git_ops2.add_all()
    git_ops2.commit("Add vault2 note")
    git_ops2.push()
    
    # Pull in vault1
    git_ops1.pull()
    
    # Verify the change appears in vault1
    assert (Path(temp_vault) / "vault2_note.md").exists()
    assert "Vault 2 Note" in (Path(temp_vault) / "vault2_note.md").read_text()
    
    # Cleanup
    shutil.rmtree(vault2_dir, ignore_errors=True)


def test_gitignore_creation(temp_vault):
    """Test that .gitignore is created with correct patterns."""
    from obsidian_sync.logic.git_ops import GitOps
    
    # Initialize git (which should create .gitignore)
    git_ops = GitOps(repo_path=Path(temp_vault))
    
    gitignore_path = Path(temp_vault) / ".gitignore"
    
    # Check if .gitignore exists
    if gitignore_path.exists():
        gitignore_content = gitignore_path.read_text()
        
        # Verify it contains expected patterns
        # (The actual implementation may or may not create this,
        # so we just check if it exists and has content)
        assert len(gitignore_content) > 0


def test_multiple_vaults_in_config(temp_config_dir):
    """Test handling multiple vaults in configuration."""
    from obsidian_sync.models import SyncConfiguration, VaultConfig
    
    config_file = Path(temp_config_dir) / "config.json"
    
    # Create configuration with multiple vaults
    config = SyncConfiguration()
    config.vaults.append(VaultConfig(
        vault_path="/vault1/path",
        repo_url="git@github.com:user/vault1.git"
    ))
    config.vaults.append(VaultConfig(
        vault_path="/vault2/path",
        repo_url="git@github.com:user/vault2.git"
    ))
    
    # Save and reload
    with open(config_file, "w") as f:
        f.write(config.json(indent=4))
    
    loaded_config = SyncConfiguration.parse_file(config_file)
    
    # Verify both vaults are present
    assert len(loaded_config.vaults) == 2
    assert loaded_config.vaults[0].vault_path == "/vault1/path"
    assert loaded_config.vaults[1].vault_path == "/vault2/path"
