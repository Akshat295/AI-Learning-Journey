import re

def remove_extra_spaces(text):
    return " ".join(text.split())



def clean_text(text):
    # Convert to lowercase
    text = text.lower()
    # Remove anything that is not a letter, number, or whitespace
    text = re.sub(r"[^a-z0-9\s]", "", text)
    # Remove extra spaces
    return " ".join(text.split())


def count_words(text):
    words = text.split()
    return len(words)