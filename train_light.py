import json
import random
import pickle
import nltk
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import SGDClassifier
from sklearn.pipeline import Pipeline

# Initialize
lemmatizer = WordNetLemmatizer()
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('punkt_tab')

# Load intents
with open('intents.json', 'r') as file:
    intents = json.load(file)

X = []
y = []

for intent in intents['intents']:
    for pattern in intent['patterns']:
        # Simple preprocessing: lemmatize and lowercase
        tokens = nltk.word_tokenize(pattern)
        clean_pattern = " ".join([lemmatizer.lemmatize(w.lower()) for w in tokens])
        X.append(clean_pattern)
        y.append(intent['tag'])

# Build a simple pipeline
pipeline = Pipeline([
    ('vectorizer', CountVectorizer()),
    ('clf', SGDClassifier(loss='log_loss', max_iter=1000, tol=1e-3, random_state=42))
])

# Train
pipeline.fit(X, y)

# Save the model
with open('chatbot_model_sklearn.pkl', 'wb') as f:
    pickle.dump(pipeline, f)

print("Scikit-learn model trained and saved as chatbot_model_sklearn.pkl")
