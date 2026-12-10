# Text Preprocessing & Frequency Analysis Script

A lightweight Python CLI utility for cleaning multilingual raw texts (**English & French**), tokenizing words using regular expressions (`re`), calculating lexical statistics, and exporting results to JSON.

Built as part of **Computational Linguistics** coursework to automate routine corpus preprocessing tasks.

## Key Features
- **Multilingual text normalization:** lowercasing and punctuation removal while preserving French diacritics (`é, è, à, ç`) and contractions (`l'intelligence`, `aujourd'hui`).
- **RegEx-based tokenization:** extracts clean word tokens without external heavy libraries.
- **Frequency dictionary:** counts total tokens, unique vocabulary size, and ranks words by frequency.
- **JSON export:** outputs structured data (`output_stats.json`) ready for further NLP or database import.

## Tech Stack
- **Python 3.10+** (standard library only: `re`, `json`)
- **RegEx** for pattern matching and text sanitization

## Project Structure
```text
├── main.py          # Core cleaning, tokenization, and JSON export functions
├── sample_fr.txt    # Sample multilingual (FR/EN) input text
└── README.md        # Project documentation
```

## How to Run
```bash
python main.py
```

## Example Output
Input (`sample_fr.txt`):
> *L'intelligence artificielle transforme aujourd'hui le traitement automatique des langues (TAL)...*

Console & JSON output (`output_stats.json`):
```json
{
  "total_tokens": 37,
  "unique_words": 34,
  "top_10_words": {
    "text": 2,
    "and": 2,
    "l'intelligence": 1,
    "artificielle": 1,
    "transforme": 1
  }
}
```
