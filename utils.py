"""
Utility functions for passage analyzer.

Main functions:
- count_words(): Count total words in text
- detect_emotion(): Detect predominant emotion
- match_books(): Suggest 2-3 likely books
- summarize_text(): Generate 2-3 sentence summary

Helper functions:
- load_text(): Load passage from file or use fallback
- print_results(): Print analysis results
"""

from pathlib import Path


# ========================
# DEFAULT PASSAGE
# ========================

DEFAULT_PASSAGE = (
    "When he looked around, he realized that all those things were just part of one "
    "larger story, a story where every setback was quietly shaping him for what was "
    "ahead. He felt fear, but also an odd sense of hope, as if the world was gently "
    "pointing him toward a purpose he could not yet name."
)


# ========================
# EMOTION WORDS DICTIONARY
# ========================

EMOTION_WORDS = {
    "joy": ["happy", "joy", "love", "hope", "hopeful", "grateful", "peace", "smile", "relief", "inspired", "purpose", "wonder", "calm"],
    "sadness": ["sad", "sorrow", "grief", "lonely", "alone", "tears", "cry", "pain", "loss", "empty", "regret", "hopeless", "dark", "broken"],
    "anger": ["anger", "angry", "furious", "rage", "hate", "resent", "bitter", "blame", "violent", "frustrated"],
    "fear": ["fear", "afraid", "anxious", "worry", "worried", "panic", "nervous", "uncertain", "doubt", "scared", "terror"],
    "surprise": ["surprised", "suddenly", "unexpected", "shocked", "amazed", "startled", "unbelievable"],
}


# ========================
# BOOK DATABASE
# ========================

BOOKS = {
    "The Alchemist": ["dream", "journey", "destiny", "hope", "purpose", "spiritual", "self-discovery", "treasure"],
    "Man's Search for Meaning": ["meaning", "suffering", "purpose", "resilience", "hope", "choice", "dignity", "survival"],
    "To Kill a Mockingbird": ["justice", "empathy", "childhood", "moral", "courage", "innocence", "truth", "compassion"],
}


# ========================
# FUNCTION 1: COUNT WORDS
# ========================

def count_words(text):
    """
    Count total words in text.
    
    Args:
        text (str): Input text passage
        
    Returns:
        int: Total number of words
    """
    words = text.lower().split()
    return len(words)


# ========================
# FUNCTION 2: DETECT EMOTION
# ========================

def detect_emotion(text):
    """
    Detect predominant emotion from text using lexicon matching.
    
    Args:
        text (str): Input text passage
        
    Returns:
        str: Dominant emotion (joy, sadness, anger, fear, surprise, or neutral)
    """
    words = text.lower().split()
    
    # Count emotion word matches
    emotion_scores = {emotion: 0 for emotion in EMOTION_WORDS}
    
    for word in words:
        for emotion, word_list in EMOTION_WORDS.items():
            if word in word_list:
                emotion_scores[emotion] += 1
    
    # Find dominant emotion
    if max(emotion_scores.values()) == 0:
        return "neutral"
    
    dominant_emotion = max(emotion_scores, key=emotion_scores.get)
    return dominant_emotion


# ========================
# FUNCTION 3: MATCH BOOKS
# ========================

def match_books(text):
    """
    Suggest 2-3 likely books based on keyword matching.
    
    Args:
        text (str): Input text passage
        
    Returns:
        list: List of tuples (book_title, score)
    """
    words = text.lower().split()
    
    # Score each book
    book_scores = {}
    for book, keywords in BOOKS.items():
        score = 0
        for word in words:
            if word in keywords:
                score += 1
        book_scores[book] = score
    
    # Sort by score (highest first)
    sorted_books = sorted(book_scores.items(), key=lambda x: x[1], reverse=True)
    
    # Return top 3 books with their scores
    top_books = sorted_books[:3]
    return [(title, score) for title, score in top_books]


# ========================
# FUNCTION 4: SUMMARIZE TEXT
# ========================

def summarize_text(text):
    """
    Generate a 2-3 sentence summary using extractive method.
    
    Args:
        text (str): Input text passage
        
    Returns:
        str: Summary of 2-3 sentences
    """
    # Split text into sentences
    sentences = text.split(".")
    sentences = [s.strip() for s in sentences if s.strip()]
    
    # If text is short, return all sentences
    if len(sentences) <= 3:
        return ". ".join(sentences) + "."
    
    # Otherwise, return first 2-3 sentences
    num_sentences = min(3, len(sentences))
    summary_sentences = sentences[:num_sentences]
    
    return ". ".join(summary_sentences) + "."


# ========================
# FUNCTION 5: LOAD TEXT
# ========================

def load_text(file_path):
    """
    Load passage from file or use fallback text.
    
    Args:
        file_path (str): Optional path to text file
        
    Returns:
        str: Text passage
    """
    if file_path:
        path = Path(file_path)
        if path.exists() and path.is_file():
            data = path.read_text(encoding="utf-8").strip()
            if data:
                return data
        print(f"[Info] Could not use file '{file_path}'. Using default passage.\n")
    return DEFAULT_PASSAGE


# ========================
# FUNCTION 6: PRINT RESULTS
# ========================

def print_results(word_count, emotion, books, summary):
    """
    Print analysis results in clear format.
    
    Args:
        word_count (int): Total word count
        emotion (str): Detected emotion
        books (list): List of book suggestions with scores
        summary (str): Text summary
    """
    print("\n" + "="*40)
    print("PASSAGE ANALYSIS RESULTS")
    print("="*40)
    
    print(f"\n1. Total number of words: {word_count}")
    
    print(f"\n2. Predominant emotion: {emotion}")
    
    print("\n3. Possible books:")
    for i, (book_title, score) in enumerate(books, 1):
        print(f"   {i}. {book_title} (score: {score})")
    
    print("\n4. Summary (2-3 sentences):")
    print(f"   {summary}")
    
    print("\n" + "="*40)
