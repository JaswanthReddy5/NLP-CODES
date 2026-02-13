from nltk.util import ngrams
from nltk.tokenize import word_tokenize

text = "I love natural language processing"
tokens = word_tokenize(text)

# Bigrams
bigrams = list(ngrams(tokens, 2))

print("Bigrams:", bigrams)
