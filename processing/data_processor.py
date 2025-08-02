import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

nltk.download('stopwords')
nltk.download('wordnet')

class DataProcessor:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
    def clean_text(self, text: str) -> str:
        if len(text.split()) < 2:  # Very short messages
            return "[SHORT]" + text
        text = text.lower()
        text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
        tokens = text.split()
        tokens = [self.lemmatizer.lemmatize(word)
                  for word in tokens if word not in self.stop_words]
        return ' '.join(tokens)