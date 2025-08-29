import re

def count_characters(filename):
    with open(filename, 'r') as f:
        contents = f.read()

        words_pattern = r""