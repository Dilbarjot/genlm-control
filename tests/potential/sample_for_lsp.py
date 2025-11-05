import os
import sys

class FileHandler:
    """A simple class to handle files."""
    def __init__(self, filepath: str):
        self.filepath = filepath

    def read_file(self) -> str:
        """Reads the content of the file."""
        with open(self.filepath, 'r') as f:
            return f.read()

    def get_size(self) -> int:
        """Gets the size of the file in bytes."""
        return os.path.getsize(self.filepath)

def process_data(data: dict):
    """Processes some data, but has an error."""
    # This line contains an error: 'sys' has no attribute 'non_existent_function'
    sys.non_existent_function(data)
    return True