import nltk
from nltk.tokenize import sent_tokenize

def summarize_text(text):
    sentences = sent_tokenize(text)
    return sentences[:5]

if __name__ == "__main__":
    sample = "Revenue increased significantly. Risk factors include inflation. Profit margins improved."
    print(summarize_text(sample))
