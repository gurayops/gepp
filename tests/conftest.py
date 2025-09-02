"""Shared pytest fixtures for GEPP testing infrastructure."""

import os
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, MagicMock
import pytest


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path)


@pytest.fixture
def mock_cwd(temp_dir, monkeypatch):
    """Mock the current working directory to use a temp directory."""
    monkeypatch.chdir(temp_dir)
    yield temp_dir


@pytest.fixture
def mock_docker_client():
    """Mock Docker client for testing Docker operations."""
    mock_client = Mock()
    mock_client.version.return_value = {
        'Components': [{'Version': '20.10.0'}]
    }
    mock_client.images = Mock()
    mock_client.containers = Mock()
    return mock_client


@pytest.fixture
def mock_git_repo():
    """Mock Git repository for testing Git operations."""
    mock_repo = Mock()
    mock_repo.head.commit.hexsha = "abcdef1234567890"
    return mock_repo


@pytest.fixture
def sample_requirements():
    """Sample requirements.txt content for testing."""
    return [
        "docker==4.2",
        "GitPython==3.1",
        "Jinja2==2.11",
        "prompt-toolkit==3.0",
        "python-slugify==4.0",
        "cdktf==0.0.17",
        "diceware==0.9.6"
    ]


@pytest.fixture
def mock_subprocess():
    """Mock subprocess for testing system command execution."""
    mock_result = Mock()
    mock_result.stdout = b"mock stdout"
    mock_result.stderr = b""
    mock_result.returncode = 0
    return mock_result


@pytest.fixture
def mock_template_env():
    """Mock Jinja2 template environment for testing."""
    mock_env = Mock()
    mock_template = Mock()
    mock_template.render.return_value = "mocked template content"
    mock_env.get_template.return_value = mock_template
    return mock_env


@pytest.fixture
def sample_config():
    """Sample configuration dictionary for testing."""
    return {
        'appObject': 'app',
        'appName': 'test-app',
        'mainFile': 'main.py',
        'appPort': 80,
        'codeDir': '.',
        'dependencyFile': 'requirements.txt',
        'baseImage': 'python:3-alpine3.12',
        'currentCommit': 'abcdef12',
        'baseDir': 'test-project',
        'imageWorkDir': '/code',
        'userID': 0,
        'ports': [{'name': 'http', 'protocol': 'TCP', 'port': 80}],
        'dnsName': 'localhost'
    }


@pytest.fixture
def mock_file_exists(monkeypatch):
    """Mock file existence checking."""
    def mock_exists(filename):
        # By default, assume files don't exist unless specified
        existing_files = {'main.py', 'requirements.txt'}
        return filename in existing_files
    
    monkeypatch.setattr(os.path, 'exists', mock_exists)


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch):
    """Clean environment variables for consistent testing."""
    # Remove environment variables that might affect tests
    env_vars_to_remove = ['PROJECT_NAME', 'KUBECONFIG']
    for var in env_vars_to_remove:
        monkeypatch.delenv(var, raising=False)


@pytest.fixture
def mock_k3d_cluster():
    """Mock k3d cluster operations."""
    mock_cluster = {
        'name': 'test-cluster',
        'ports': {'80': '30080', '443': '30443', '6443': '30643'},
        'status': 'running'
    }
    return mock_cluster