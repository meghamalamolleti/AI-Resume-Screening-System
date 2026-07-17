import re
import nltk

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

def preprocess_text(text):

    text = text.lower()

    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)

    words = word_tokenize(text)

    stop_words = set(stopwords.words('english'))

    words = [
        word
        for word in words
        if word not in stop_words
    ]

    clean_text = " ".join(words)

    return clean_text