from indian_stopwords import (
    get_stopwords,
    remove_stopwords,
    count_stopwords,
    highlight_stopwords
)

text = "I am going to the school and I will meet you there"

print("=== Stopwords ===")
print(get_stopwords("english"))

print("\n=== Filtered Text ===")
print(remove_stopwords(text, "english"))

print("\n=== Stopword Count ===")
print(count_stopwords(text, "english"))

print("\n=== Highlighted Text ===")
print(highlight_stopwords(text, "english"))