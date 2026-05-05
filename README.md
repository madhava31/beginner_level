# Passage Analyzer

A Python script that analyzes book passages and provides comprehensive insights.

## Overview

This project fulfills a Python internship assignment to analyze passages and provide:
1. **Total word count** - Number of words in the passage
2. **Predominant emotion** - Primary emotion detected (joy, sadness, anger, fear, surprise, or neutral)
3. **Possible books** - 2-3 book recommendations based on keyword matching
4. **Summary** - 2-3 sentence extractive summary

## Features

- 📊 **Word Count**: Accurate tokenization and counting
- 😊 **Emotion Detection**: Lexicon-based matching with 5 emotion categories (65+ keywords)
- 📚 **Book Matching**: Keyword scoring against 3 reference books
- 📝 **Text Summarization**: Extractive summary selection
- 🖥️ **CLI Interface**: Command-line arguments for flexibility
- ✅ **Test Suite**: 4 built-in unit tests
- 🔧 **No Dependencies**: Uses only Python standard library

## Project Structure

```
assign/
├── main.py                      # Entry point and orchestrator
├── utils.py                     # Core utility functions (SUBMIT THIS)
├── sample_passage.txt           # Example input file
├── requirements.txt             # Dependencies (none needed!)
├── README.md                    # This file
├── USAGE.md                     # Installation & usage instructions
└── .venv/                       # Python virtual environment
```

## File Descriptions

### `main.py` (Entry Point)
- Orchestrates the analysis pipeline
- Parses command-line arguments (`--file`, `--run-tests`)
- Calls functions from `utils.py` in sequence
- Displays formatted results

### `utils.py` (Core Library)
Contains 6 functions:

1. **`count_words(text)`** - Returns integer word count
2. **`detect_emotion(text)`** - Returns dominant emotion as string
3. **`match_books(text)`** - Returns list of (book, score) tuples
4. **`summarize_text(text)`** - Returns 2-3 sentence summary string
5. **`load_text(file_path)`** - Loads file or returns default passage
6. **`print_results(...)`** - Formats and prints all results

### `sample_passage.txt`
Example passage for testing file input mode.

### `requirements.txt`
Project dependencies (empty - uses only standard library).

See **USAGE.md** for installation and usage instructions.

## How It Works

### Emotion Detection
Matches words against `EMOTION_WORDS` dictionary with 5 categories:
- **joy**: happy, joy, love, hope, hopeful, grateful, peace, smile, relief, inspired, purpose, wonder, calm
- **sadness**: sad, sorrow, grief, lonely, alone, tears, cry, pain, loss, empty, regret, hopeless, dark, broken
- **anger**: anger, angry, furious, rage, hate, resent, bitter, blame, violent, frustrated
- **fear**: fear, afraid, anxious, worry, worried, panic, nervous, uncertain, doubt, scared, terror
- **surprise**: surprised, suddenly, unexpected, shocked, amazed, startled, unbelievable

Returns the emotion with highest match count (or "neutral" if no matches).

### Book Matching
Scores each book based on keyword overlap:
- **The Alchemist**: dream, journey, destiny, hope, purpose, spiritual, self-discovery, treasure
- **Man's Search for Meaning**: meaning, suffering, purpose, resilience, hope, choice, dignity, survival
- **To Kill a Mockingbird**: justice, empathy, childhood, moral, courage, innocence, truth, compassion

Returns top 3 books by score.

### Text Summarization
Extractive approach:
1. Splits text by sentence delimiters (`.`, `!`, `?`)
2. Returns first 2-3 sentences if text is short
3. Otherwise selects first 2-3 sentences in order

## Notes on Versions

This repository now contains the simple, assignment-ready implementation. The previous "improved" reference and comparison files have been removed to keep the project minimal and focused on the required deliverables.

What remains:
- `utils.py` — Simple, clear functions using only Python standard library.
- `main.py` — Orchestrates analysis and contains the CLI and tests.

This repository no longer includes experimental or comparison scripts; it contains only the assignment-ready implementation.

## Code Quality

✅ **Well-commented** - Each function has clear docstrings  
✅ **Modular** - Single responsibility per function  
✅ **Clear naming** - Function and variable names are self-explanatory  
✅ **No external dependencies** - Uses only Python standard library  
✅ **Tested** - 4 unit tests included  

## Libraries Used

All libraries are from the Python standard library (no external packages required):

- `pathlib`: Used in `utils.py` (`load_text`) for robust file path handling and reading text files.
- `argparse`: Used in `main.py` to parse command-line arguments (`--file`, `--run-tests`).
- Built-in string methods (`str.split`, `str.lower`): Used across `utils.py` for tokenization and normalization.

These choices keep the project dependency-free and easy to run.

## Submission

Submit these files:
- ✅ `main.py`
- ✅ `utils.py`
- ✅ `sample_passage.txt`
- ✅ `requirements.txt`
- ✅ `README.md`

Send to: **mridulverma@inventic.ai**

## Notes

- For the assignment, the standard version (`utils.py`) is recommended
- All functions handle edge cases (empty text, short passages, missing files)
- Emotion detection is case-insensitive
- Summary always has proper sentence punctuation

## Author

Created for Python internship assignment.  
Python Version: 3.13.4  
Last Updated: May 4, 2026
