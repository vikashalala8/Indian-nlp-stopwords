from indian_stopwords import (
    get_stopwords,
    remove_stopwords,
    count_stopwords,
    highlight_stopwords
)

text = "నేను హైదరాబాద్ కి వెళ్తున్నాను"

print("=== Stopwords ===")
print(get_stopwords("telugu"))

print("\n=== Filtered Text ===")
print(remove_stopwords(text, "telugu"))

print("\n=== Stopword Count ===")
print(count_stopwords(text, "telugu"))

print("\n=== Highlighted Text ===")
print(highlight_stopwords(text, "telugu"))