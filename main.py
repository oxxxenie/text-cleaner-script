import json
import re
def clean_and_tokenize(text: str) -> list[str]:
    """
    Lowercase text, remove punctuation (preserving French diacritics and apostrophes),
    and split into clean word tokens.
    """
    text = text.lower()
    # Replace punctuation with spaces while keeping letters (incl. accents) and internal apostrophes/hyphens
    cleaned = re.sub(r"[^\w\s'’-]|_", " ", text)
    tokens = [word.strip("'’-") for word in cleaned.split() if word.strip("'’-")]
    return tokens
def get_word_frequencies(tokens: list[str]) -> dict[str, int]:
    """Count word occurrences and sort from most to least frequent."""
    freq: dict[str, int] = {}
    for word in tokens:
        freq[word] = freq.get(word, 0) + 1
    sorted_freq = dict(sorted(freq.items(), key=lambda item: item[1], reverse=True))
    return sorted_freq
def analyze_file(input_path: str, output_path: str = "output_stats.json") -> dict:
    """Read input text file, run preprocessing, and save stats to JSON."""
    with open(input_path, "r", encoding="utf-8") as file:
        raw_text = file.read()
    tokens = clean_and_tokenize(raw_text)
    frequencies = get_word_frequencies(tokens)
    result = {
        "total_tokens": len(tokens),
        "unique_words": len(frequencies),
        "top_10_words": dict(list(frequencies.items())[:10]),
        "all_frequencies": frequencies,
    }
    with open(output_path, "w", encoding="utf-8") as out_file:
        json.dump(result, out_file, ensure_ascii=False, indent=2)
    return result
if __name__ == "__main__":
    stats = analyze_file("sample_fr.txt")
    print(f"Total words: {stats['total_tokens']} | Unique words: {stats['unique_words']}")
    print("Top 10 words:", stats["top_10_words"])
