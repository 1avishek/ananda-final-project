# src/data_manager.py
"""
Data manager module for file operations.
"""
import json

def load_data():
    """
    Load data from JSON file.
    
    Returns:
        list: List of book dictionaries.
    """
    try:
        with open('./resources/library.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_data(data):
    """
    Save data to JSON file.
    
    Args:
        data (list): List of book dictionaries.
    """
    with open('./resources/library.json', 'w') as file:
        json.dump(data, file, indent=4)