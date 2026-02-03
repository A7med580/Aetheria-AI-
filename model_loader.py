import json
import random
import pickle
import nltk
from nltk.stem import WordNetLemmatizer

# Initialize
lemmatizer = WordNetLemmatizer()
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('punkt_tab')

# Load intent data for responses
with open('intents.json', 'r') as file:
    intents = json.load(file)

def get_responses_map():
    tags_to_responses = {}
    for intent in intents["intents"]:
        tags_to_responses[intent["tag"]] = intent["responses"]
    return tags_to_responses

responses_map = get_responses_map()

# --- Lightweight Model Logic ---
try:
    with open('chatbot_model_sklearn.pkl', 'rb') as f:
        model_sklearn = pickle.load(f)
except Exception as e:
    print(f"Error loading model: {e}")
    model_sklearn = None

def get_bot_response(msg, mode='sequential'):
    # In this lightweight version, we use the sklearn model for both modes 
    # but could extend if a stable generative model is found.
    if not model_sklearn:
        return "I'm sorry, I'm currently unavailable."
    
    # Preprocess message
    tokens = nltk.word_tokenize(msg)
    clean_msg = " ".join([lemmatizer.lemmatize(w.lower()) for w in tokens])
    
    # Predict tag
    try:
        tag = model_sklearn.predict([clean_msg])[0]
        if tag in responses_map:
            res = random.choice(responses_map[tag])
            
            # Handle list of items (pick one if it's a list)
            if isinstance(res, list) and len(res) > 0:
                res = random.choice(res)
                
            if isinstance(res, dict):
                return f"**Book:** {res.get('Book', 'N/A')}\n\n**Description:** {res.get('Feedback', 'N/A')}\n\n**Rating:** {res.get('Rate', 'N/A')}/5"
            return res
    except Exception as e:
        print(f"Error in prediction: {e}")
        
    return "I'm sorry, I don't understand that."
