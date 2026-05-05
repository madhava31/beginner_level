# Installation & Usage Guide

## Installation

No installation needed! This project uses only Python standard library.

**Requirements:**
- Python 3.8+ (tested with Python 3.13.4)

Simply clone or download the project and you're ready to go.

## Usage

### 1. Run with Default Passage

```bash
python main.py
```

**Output:**
```
========================================
PASSAGE ANALYSIS RESULTS
========================================

1. Total number of words: 56

2. Predominant emotion: joy

3. Possible books:
   1. The Alchemist (score: 1)
   2. Man's Search for Meaning (score: 1)
   3. To Kill a Mockingbird (score: 0)

4. Summary (2-3 sentences):
   When he looked around, he realized that all those things were just part of one 
   larger story, a story where every setback was quietly shaping him for what was 
   ahead. He felt fear, but also an odd sense of hope, as if the world was gently 
   pointing him toward a purpose he could not yet name.

========================================
```

### 2. Run with Custom File

```bash
python main.py --file sample_passage.txt
```

Or with any text file:
```bash
python main.py --file my_passage.txt
```

### 3. Run Tests

```bash
python main.py --run-tests
```

**Expected output:**
```
Test 1 (Sadness emotion): PASS
Test 2 (Joy emotion): PASS
Test 3 (Word count): PASS
Test 4 (Book matching): PASS
```

### 4. Help

```bash
python main.py --help
```

## Command-Line Arguments

| Argument | Description |
|----------|---|
| `--file <path>` | Analyze text from file |
| `--run-tests` | Run built-in unit tests |
| (none) | Analyze default passage |

## Example: Analyze Custom Passage

**Step 1:** Create a file `my_passage.txt`:
```
I was terrified and filled with dread as I climbed the mountain.
The suffering was unbearable, but I found meaning in the struggle.
My dream pushed me forward toward my destiny.
```

**Step 2:** Run:
```bash
python main.py --file my_passage.txt
```

**Expected results:**
- **Words**: ~28
- **Emotion**: sadness or fear (both present)
- **Books**: "Man's Search for Meaning" (suffering, meaning), "The Alchemist" (dream, destiny)
- **Summary**: First 3 sentences

## Output Format

The script produces formatted output showing:

1. **Total words** - Integer count of all words
2. **Predominant emotion** - Single dominant emotion detected
3. **Possible books** - Top 3 book suggestions with scores
4. **Summary** - 2-3 sentence extractive summary

## Optional: Advanced Version

No experimental comparison scripts are included in this repository. The project contains only the simple, submission-ready implementation.

## Troubleshooting

### File not found error
```
[Info] Could not use file 'myfile.txt'. Using default passage.
```
Make sure the file exists and path is correct.

### Python not found
Ensure Python 3.8+ is installed and in your PATH.

Check version:
```bash
python --version
```

### Tests failing
Run individually to debug:
```bash
python main.py --run-tests
```

If individual tests fail, check the assertion messages for details.

## Running from Different Directories

To run from a different directory, provide full path:

```bash
cd C:\Users\YourName\Documents
python "C:\Users\Gunji Madhav\OneDrive\Desktop\assign\main.py" --file "path\to\passage.txt"
```

Or navigate to project folder first:
```bash
cd "C:\Users\Gunji Madhav\OneDrive\Desktop\assign"
python main.py --file "path\to\passage.txt"
```

## Tips

- Use `--run-tests` first to verify the installation works
- Test with `sample_passage.txt` before using custom files
- Ensure text files are plain text (.txt), not formatted documents
- For best results, use passages with clear emotional language
