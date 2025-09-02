"""Validation tests for testing infrastructure setup."""

import pytest
import sys
from pathlib import Path

# Add the project root to the path for imports
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


class TestInfrastructure:
    """Test that the testing infrastructure is properly configured."""
    
    def test_pytest_is_available(self):
        """Test that pytest is available and working."""
        import pytest
        assert pytest.__version__ is not None
    
    def test_coverage_is_available(self):
        """Test that pytest-cov is available."""
        try:
            import pytest_cov
            assert pytest_cov is not None
        except ImportError:
            pytest.fail("pytest-cov is not available")
    
    def test_mock_is_available(self):
        """Test that pytest-mock is available."""
        try:
            import pytest_mock
            assert pytest_mock is not None
        except ImportError:
            pytest.fail("pytest-mock is not available")
    
    def test_project_structure_exists(self):
        """Test that the project structure is correct."""
        project_root = Path(__file__).parent.parent
        
        # Check main project files exist
        assert (project_root / "main.py").exists()
        assert (project_root / "pyproject.toml").exists()
        assert (project_root / "requirements.txt").exists()
        
        # Check testing structure exists
        assert (project_root / "tests").exists()
        assert (project_root / "tests" / "__init__.py").exists()
        assert (project_root / "tests" / "conftest.py").exists()
        assert (project_root / "tests" / "unit").exists()
        assert (project_root / "tests" / "unit" / "__init__.py").exists()
        assert (project_root / "tests" / "integration").exists()
        assert (project_root / "tests" / "integration" / "__init__.py").exists()
    
    @pytest.mark.unit
    def test_unit_marker_works(self):
        """Test that the unit marker is properly configured."""
        assert True
    
    @pytest.mark.integration
    def test_integration_marker_works(self):
        """Test that the integration marker is properly configured."""
        assert True
    
    @pytest.mark.slow
    def test_slow_marker_works(self):
        """Test that the slow marker is properly configured."""
        assert True
    
    def test_fixtures_are_available(self, temp_dir, mock_docker_client, sample_config):
        """Test that common fixtures are available and working."""
        # Test temp_dir fixture
        assert temp_dir.exists()
        assert temp_dir.is_dir()
        
        # Test mock_docker_client fixture
        assert mock_docker_client is not None
        assert hasattr(mock_docker_client, 'version')
        
        # Test sample_config fixture
        assert isinstance(sample_config, dict)
        assert 'appName' in sample_config
    
    def test_main_module_can_be_imported(self):
        """Test that the main module can be imported without errors."""
        try:
            import main
            assert hasattr(main, 'main')
        except ImportError as e:
            pytest.fail(f"Cannot import main module: {e}")


class TestSampleFunctionality:
    """Sample tests to validate testing capabilities."""
    
    def test_basic_assertion(self):
        """Test basic assertion works."""
        assert 1 + 1 == 2
    
    def test_with_temp_dir(self, temp_dir):
        """Test that temp_dir fixture works."""
        test_file = temp_dir / "test.txt"
        test_file.write_text("hello world")
        assert test_file.read_text() == "hello world"
    
    def test_with_mock(self, mocker):
        """Test that pytest-mock works."""
        mock_func = mocker.Mock(return_value=42)
        result = mock_func()
        assert result == 42
        mock_func.assert_called_once()
    
    @pytest.mark.parametrize("input,expected", [
        (1, 2),
        (2, 4),
        (3, 6),
    ])
    def test_parametrized(self, input, expected):
        """Test parametrized testing works."""
        assert input * 2 == expected