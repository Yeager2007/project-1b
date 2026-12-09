import pytest
from keyword_extractor import load_stop_words, clean_text, extract_keywords


# Test that stop words are loaded correctly
def test_load_stop_words():
    stop_words = load_stop_words()
    assert isinstance(stop_words, set)
    assert len(stop_words) > 0


# Test that clean_text converts text to lowercase
def test_clean_text_lowercase():
    text = "This is a Test."
    cleaned = clean_text(text)
    assert all(word.islower() for word in cleaned.keys())


# Test that clean_text removes punctuation
def test_clean_text_removes_punctuation():
    text = "This is a Test!"
    cleaned = clean_text(text)
    assert "test" in cleaned


# Test that clean_text removes stop words
def test_clean_text_removes_stop_words():
    text = "This is a Test."
    cleaned = clean_text(text)
    stop_words = load_stop_words()
    assert not any(word in stop_words for word in cleaned)


# Test that clean_text counts repeated words
def test_clean_text_counts_frequencies():
    text = "This is a Test. This is only a Test."
    cleaned = clean_text(text)
    assert cleaned == {"test": 2}


# Test that technical terms are preserved
def test_clean_text_preserves_technical_terms():
    text = "I have experience with C++, C#, and CI/CD."
    cleaned = clean_text(text)
    assert "c++" in cleaned
    assert "c#" in cleaned
    assert "ci/cd" in cleaned


# Test that extract_keywords sorts keywords by frequency
def test_extract_keywords_sorts_by_frequency():
    text = "Python Python Java Java Java"
    keywords = extract_keywords(text)
    assert keywords == {"java": 3, "python": 2}


# Test that extract_keywords handles empty input
def test_extract_keywords_empty_text():
    text = ""
    keywords = extract_keywords(text)
    assert keywords == {}