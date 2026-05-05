"""
Main entry point for passage analyzer.

Imports all functions from utils.py:
- count_words(): Count total words
- detect_emotion(): Detect emotion
- match_books(): Suggest likely books
- summarize_text(): Generate summary
- load_text(): Load passage
- print_results(): Print results
"""

import argparse
from utils import (
    count_words,
    detect_emotion,
    match_books,
    summarize_text,
    load_text,
    print_results
)


def run_tests():
    """Run simple tests to verify functionality."""
    print("\n" + "="*40)
    print("RUNNING TESTS")
    print("="*40)
    
    # Test 1: Sadness emotion
    test1_text = "He felt sad and lonely. Tears filled his eyes. Pain was everywhere."
    test1_emotion = detect_emotion(test1_text)
    print(f"\nTest 1 (Sadness): {test1_emotion}")
    assert test1_emotion == "sadness", f"Expected sadness, got {test1_emotion}"
    
    # Test 2: Joy emotion
    test2_text = "I am happy and full of hope. Life is wonderful and peaceful."
    test2_emotion = detect_emotion(test2_text)
    print(f"Test 2 (Joy): {test2_emotion}")
    assert test2_emotion == "joy", f"Expected joy, got {test2_emotion}"
    
    # Test 3: Word count
    test3_text = "This is a simple test."
    test3_count = count_words(test3_text)
    print(f"Test 3 (Word Count): {test3_count} (expected 5)")
    assert test3_count == 5, f"Expected 5 words, got {test3_count}"
    
    # Test 4: Book suggestion
    test4_text = "I searched for meaning and suffered through life trying to find purpose."
    test4_books = match_books(test4_text)
    print(f"Test 4 (Books): {test4_books[0][0]} with score {test4_books[0][1]}")
    
    print("\nAll tests PASSED!")
    print("="*40)


def main():
    """Main entry point - orchestrates all analysis."""
    # Parse command line arguments
    parser = argparse.ArgumentParser(description="Passage analysis tool")
    parser.add_argument("--file", type=str, default=None, help="Path to text file")
    parser.add_argument("--run-tests", action="store_true", help="Run tests")
    args = parser.parse_args()
    
    # Run tests if requested
    if args.run_tests:
        run_tests()
    
    # Load text
    text = load_text(args.file)
    
    # Analyze passage using all modules from utils
    word_count = count_words(text)
    emotion = detect_emotion(text)
    books = match_books(text)
    summary = summarize_text(text)
    
    # Print results
    print_results(word_count, emotion, books, summary)


if __name__ == "__main__":
    main()
