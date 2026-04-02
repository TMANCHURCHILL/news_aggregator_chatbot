# scripts/nlp_engine.py
# This script handles natural language processing for news articles

import json
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
import string
import pickle
import os

# Download NLTK resources
print("Downloading NLTK resources...")
nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)

# Initialize lemmatizer
lemmatizer = WordNetLemmatizer()

# Create directories
os.makedirs('data', exist_ok=True)
os.makedirs('models', exist_ok=True)

def preprocess_text(text):
    """
    Preprocess text by:
    - Converting to lowercase
    - Tokenizing
    - Removing punctuation and stopwords
    - Lemmatizing words
    
    Args:
        text (str): Input text to preprocess
        
    Returns:
        str: Preprocessed text
    """
    if not text:
        return ""
    
    # Convert to lowercase
    text = text.lower()
    
    # Tokenize text
    tokens = nltk.word_tokenize(text)
    
    # Remove punctuation and stop words
    tokens = [word for word in tokens if word not in string.punctuation 
              and word not in stopwords.words('english')]
    
    # Lemmatize tokens
    tokens = [lemmatizer.lemmatize(word) for word in tokens]
    
    return ' '.join(tokens)

def preprocess_articles():
    """
    Load articles from articles.json, preprocess them, and save to file
    """
    print("="*60)
    print("Preprocessing News Articles...")
    print("="*60)
    
    # Check if articles.json exists
    if not os.path.exists('data/articles.json'):
        print("❌ articles.json not found. Run news_fetcher.py first.")
        return None
    
    # Load news articles
    with open('data/articles.json', 'r', encoding='utf-8') as file:
        articles = json.load(file)
    
    print(f"Loaded {len(articles)} articles")
    
    # Preprocess articles
    preprocessed_articles = []
    
    for i, article in enumerate(articles):
        # Use content if available, otherwise use description
        content = article.get("content") if article.get("content") else article.get("description")
        
        if content:
            preprocessed_content = preprocess_text(content)
            
            preprocessed_articles.append({
                "source": article.get("source", ""),
                "title": article.get("title", ""),
                "content": preprocessed_content,
                "original_content": content[:500],  # Store first 500 chars of original
                "url": article.get("url", ""),
                "publishedAt": article.get("publishedAt", ""),
                "fetchedAt": article.get("fetchedAt", "")
            })
        
        # Show progress every 50 articles
        if (i + 1) % 50 == 0:
            print(f"  Processed {i + 1}/{len(articles)} articles...")
    
    # Save preprocessed articles to file
    with open('data/preprocessed_articles.json', 'w', encoding='utf-8') as file:
        json.dump(preprocessed_articles, file, indent=4, ensure_ascii=False)
    
    print(f"\n✅ Preprocessed {len(preprocessed_articles)} articles")
    print(f"✅ Saved to: data/preprocessed_articles.json")
    
    return preprocessed_articles

def vectorize_articles():
    """
    Vectorize preprocessed articles using TF-IDF
    """
    print("\n" + "="*60)
    print("Vectorizing Articles...")
    print("="*60)
    
    # Check if preprocessed_articles.json exists
    if not os.path.exists('data/preprocessed_articles.json'):
        print("❌ preprocessed_articles.json not found. Run preprocessing first.")
        return None, None
    
    # Load preprocessed articles
    with open('data/preprocessed_articles.json', 'r', encoding='utf-8') as file:
        preprocessed_articles = json.load(file)
    
    print(f"Loaded {len(preprocessed_articles)} preprocessed articles")
    
    # Extract content from articles
    contents = [article.get("content", "") for article in preprocessed_articles]
    contents = [c for c in contents if c]  # Filter empty content
    
    if not contents:
        print("❌ No valid content found for vectorization")
        return None, None
    
    # Vectorize the preprocessed content
    vectorizer = TfidfVectorizer(max_features=5000)
    X = vectorizer.fit_transform(contents)
    
    print(f"✅ Vectorization complete: {X.shape[0]} documents, {X.shape[1]} features")
    
    # Save the vectorizer and vectorized data
    with open('models/vectorizer.pickle', 'wb') as file:
        pickle.dump(vectorizer, file)
    
    with open('data/vectorized_articles.pickle', 'wb') as file:
        pickle.dump(X, file)
    
    print(f"✅ Vectorizer saved to: models/vectorizer.pickle")
    print(f"✅ Vectorized data saved to: data/vectorized_articles.pickle")
    
    return vectorizer, X

def run_nlp_pipeline():
    """
    Run the complete NLP pipeline: preprocessing and vectorization
    """
    print("\n" + "="*60)
    print("RUNNING NLP PIPELINE")
    print("="*60)
    
    # Step 1: Preprocess articles
    preprocessed = preprocess_articles()
    
    # Step 2: Vectorize articles
    if preprocessed:
        vectorizer, X = vectorize_articles()
    
    print("\n" + "="*60)
    print("✅ NLP Pipeline Complete!")
    print("="*60)

# For testing
if __name__ == "__main__":
    run_nlp_pipeline()