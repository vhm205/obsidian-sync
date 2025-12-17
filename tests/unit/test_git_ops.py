import pytest
from pathlib import Path
from obsidian_sync.logic.git_ops import GitOps
import git

@pytest.fixture
def git_repo(tmp_path):
    """Fixture to create a temporary git repository."""
    repo_path = tmp_path / "test_repo"
    repo_path.mkdir()
    repo = git.Repo.init(repo_path)
    # Initial commit is necessary to have a branch
    (repo_path / "README.md").write_text("initial commit")
    repo.index.add(["README.md"])
    repo.index.commit("Initial commit")
    return repo_path

def test_git_ops_init(git_repo):
    """Test that GitOps initializes correctly with an existing repo."""
    git_ops = GitOps(repo_path=git_repo)
    assert git_ops.repo is not None
    assert isinstance(git_ops.repo, git.Repo)

def test_git_ops_add_all(git_repo):
    """Test staging all changes."""
    git_ops = GitOps(repo_path=git_repo)
    (git_repo / "new_file.txt").write_text("some content")
    git_ops.add_all()
    # Check if the new file is in the index (staged)
    assert "new_file.txt" in [item.a_path for item in git_ops.repo.index.diff(git_ops.repo.head.commit)]

def test_git_ops_commit(git_repo):
    """Test committing changes."""
    git_ops = GitOps(repo_path=git_repo)
    (git_repo / "another_file.txt").write_text("more content")
    git_ops.repo.index.add(["another_file.txt"])
    commit_message = "Test commit"
    commit = git_ops.commit(commit_message)
    assert commit.message.strip() == commit_message
    assert git_ops.repo.head.commit == commit

def test_git_ops_set_remote(git_repo):
    """Test setting a remote."""
    git_ops = GitOps(repo_path=git_repo)
    remote_name = "test_origin"
    remote_url = "https://github.com/user/repo.git"
    git_ops.set_remote(remote_name, remote_url)
    assert remote_name in [r.name for r in git_ops.repo.remotes]
    assert git_ops.repo.remotes[remote_name].url == remote_url

# Note: Tests for push and pull would require a remote repository and are
# better suited for integration tests. We are only testing the wrapper logic here.
