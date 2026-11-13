from pathlib import Path

def load_stop_words():
    """
    Load common words from the stop-words file.

    Returns:
        Set of common words.
    """

    # Locate the stop_words.txt file
    stop_words_path = Path(__file__).parent / "data" / "stop_words.txt"

    # Open and read the file
    with open(stop_words_path, "r") as f:
        stop_words = {word.strip().lower() for word in f if word.strip()}

    # Return the set
    return stop_words

def clean_text(text):
    """
    Clean the input text by removing punctuation and converting to lowercase.
    Preserve important technical terms and keywords like "C++", "C#", "CI/CD", etc.

    Parameters:
        text: The input text string.

    Returns:
        List of cleaned words.
    """

    # Convert to lowercase
    text = text.lower()

    # Split into individual words
    words = text.split()

    cleaned_words = []

    punctuation = "!\"$%&'()*,-./:;<=>?@[\\]^_`{|}~"

    for word in words:
        # Remove punctuation from the end of each word
        word = word.rstrip(punctuation)

        # Remove punctuation from the beginning, except periods
        word = word.lstrip(punctuation.replace(".", ""))

        if word and word != ".":
            cleaned_words.append(word)

    return cleaned_words


def extract_keywords(text):
    """
    Extract useful keywords from resume text.

    Parameters:
        text: Raw resume text.

    Returns:
        Dictionary of keywords and their frequencies, sorted highest to lowest.
    """

    # Clean and tokenize the text
    words = clean_text(text)

    # Load the stop words
    stop_words = load_stop_words()

    # Create a collection of keywords
    keywords = {}

    # Loop through the cleaned words
    for word in words:
        # Add words that are not stop words
        if word not in stop_words:
            keywords[word] = keywords.get(word, 0) + 1

    keywords_sorted = dict(sorted(keywords.items(), key=lambda x: x[1], reverse=True))

    return keywords_sorted