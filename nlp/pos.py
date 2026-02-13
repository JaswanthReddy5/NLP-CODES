import nltk
from nltk.tokenize import word_tokenize
from nltk import pos_tag

nltk.download('averaged_perceptron_tagger_eng')

text = "Kanna is learning Natural Language Processing"
tokens = word_tokenize(text)

pos = pos_tag(tokens)

print("POS Tags:", pos)
