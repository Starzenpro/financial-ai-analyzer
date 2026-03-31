import nltk
from nltk.tokenize import sent_tokenize
from collections import Counter

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

def summarize_text(text, n=3):
    sentences = sent_tokenize(text)
    return sentences[:n]

def extract_keywords(text):
    words = text.lower().split()
    return Counter(words).most_common(5)

def analyze_document(path):
    with open(path, 'r') as file:
        text = file.read()

    summary = summarize_text(text)
    keywords = extract_keywords(text)

    return summary, keywords

if __name__ == "__main__":
    summary, keywords = analyze_document("data/sample_10k.txt")

    print("\n--- SUMMARY ---")
    for s in summary:
        print(s)

    print("\n--- KEYWORDS ---")
    print(keywords)
