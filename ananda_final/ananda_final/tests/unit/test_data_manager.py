"""
Tests for the data_manager module.
"""
import pytest
import json
import os
from src.data_manager import load_data, save_data

# Test loading data
def test_load_data_file_exists(monkeypatch, tmp_path):
    """Test loading data when file exists."""
    # Create a temporary JSON file
    test_file = tmp_path / "test_library.json"
    test_data = [{"title": "Test Book", "author": "Test Author"}]
    with open(test_file, 'w') as f:
        json.dump(test_data, f)
    
    # Save original open function to avoid recursion
    original_open = open
    
    # Mock open to use our test file
    def mock_open(file_path, mode):
        return original_open(test_file, mode)
    
    monkeypatch.setattr('builtins.open', mock_open)
    
    # Test
    result = load_data()
    assert len(result) == 1
    assert result[0]["title"] == "Test Book"

def test_load_data_file_not_found(monkeypatch):
    """Test loading data when file doesn't exist."""
    # Mock open to raise FileNotFoundError
    def mock_open(file_path, mode):
        raise FileNotFoundError()
    
    monkeypatch.setattr('builtins.open', mock_open)
    
    # Test
    result = load_data()
    assert result == []

# Test saving data
def test_save_data(monkeypatch, tmp_path):
    """Test saving data."""
    # Set up a temporary file
    test_file = tmp_path / "test_library.json"
    
    # Save original open function to avoid recursion
    original_open = open
    
    # Mock open to use our test file
    def mock_open(file_path, mode):
        return original_open(test_file, mode)
    
    monkeypatch.setattr('builtins.open', mock_open)
    
    # Test data
    test_data = [{"title": "New Book", "author": "New Author"}]
    
    # Save data
    save_data(test_data)
    
    # Verify file was written correctly
    with original_open(test_file, 'r') as f:
        saved_data = json.load(f)
    
    assert len(saved_data) == 1
    assert saved_data[0]["title"] == "New Book"