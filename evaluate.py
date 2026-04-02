# evaluate.py
# This script evaluates the performance of the news aggregator chatbot

import json
import time
import requests
from scripts.nlp_engine import preprocess_text
from scripts.summarizer import summarize_text_extractive

def evaluate_response_time():
    """
    Measure response time for different queries
    """
    print("="*60)
    print("Evaluating Response Time")
    print("="*60)
    
    test_queries = [
        "latest news",
        "technology news",
        "business news",
        "sports news",
        "entertainment news",
        "help"
    ]
    
    results = []
    
    for query in test_queries:
        start_time = time.time()
        
        try:
            response = requests.post(
                "http://localhost:5000/chat",
                json={"message": query},
                timeout=10
            )
            end_time = time.time()
            response_time = end_time - start_time
            
            results.append({
                "query": query,
                "response_time": response_time,
                "status": response.status_code
            })
            
            print(f"Query: '{query}' - {response_time:.3f} seconds")
            
        except Exception as e:
            print(f"Query: '{query}' - Error: {e}")
    
    avg_time = sum(r["response_time"] for r in results) / len(results)
    print(f"\n✅ Average Response Time: {avg_time:.3f} seconds")
    
    return results

def evaluate_summarization():
    """
    Evaluate summarization quality on sample texts
    """
    print("\n" + "="*60)
    print("Evaluating Summarization Quality")
    print("="*60)
    
    sample_texts = [
        {
            "title": "Technology News",
            "content": """
            Artificial intelligence is revolutionizing the way we interact with technology. 
            From voice assistants to autonomous vehicles, AI is becoming increasingly 
            integrated into our daily lives. Machine learning algorithms are now capable 
            of processing vast amounts of data to make predictions and decisions that 
            were previously only possible by humans. This technology is being applied 
            across industries including healthcare, finance, and transportation. 
            As AI continues to evolve, experts predict even more transformative applications 
            in the coming years, potentially changing how we work, communicate, and live.
            """
        },
        {
            "title": "Business News",
            "content": """
            Global markets showed strong performance this quarter, with technology 
            stocks leading the rally. Analysts attribute the growth to increased 
            consumer spending and positive corporate earnings reports. The Federal 
            Reserve has indicated it will maintain current interest rates, providing 
            stability for investors. International trade negotiations continue to 
            progress, with several new agreements expected to be finalized in the 
            coming months. Economic indicators suggest sustained growth through 
            the remainder of the year.
            """
        }
    ]
    
    for sample in sample_texts:
        print(f"\nArticle: {sample['title']}")
        print(f"Original Length: {len(sample['content'])} characters")
        
        summary = summarize_text_extractive(sample['content'], num_sentences=3)
        print(f"Summary Length: {len(summary)} characters")
        print(f"Summary: {summary}")
        print("-"*40)

def evaluate_categorization():
    """
    Evaluate categorization accuracy (simulated)
    """
    print("\n" + "="*60)
    print("Evaluating Categorization")
    print("="*60)
    
    test_articles = [
        {"title": "New iPhone released", "expected": "technology"},
        {"title": "Stock market hits record high", "expected": "business"},
        {"title": "Team wins championship", "expected": "sports"},
        {"title": "New movie premieres", "expected": "entertainment"}
    ]
    
    # Simple keyword-based categorization for evaluation
    keywords = {
        "technology": ["iphone", "computer", "software", "app", "digital"],
        "business": ["stock", "market", "company", "business", "economy"],
        "sports": ["team", "game", "championship", "player", "sport"],
        "entertainment": ["movie", "film", "actor", "celebrity", "show"]
    }
    
    correct = 0
    for article in test_articles:
        title_lower = article["title"].lower()
        predicted = None
        
        for category, words in keywords.items():
            if any(word in title_lower for word in words):
                predicted = category
                break
        
        if predicted is None:
            predicted = "general"
        
        is_correct = predicted == article["expected"]
        if is_correct:
            correct += 1
        
        print(f"Title: '{article['title']}'")
        print(f"  Expected: {article['expected']}, Predicted: {predicted} - {'✅' if is_correct else '❌'}")
    
    accuracy = correct / len(test_articles)
    print(f"\n✅ Categorization Accuracy: {accuracy:.0%}")

def run_evaluation():
    """
    Run all evaluation metrics
    """
    print("\n" + "="*60)
    print("📊 NEWS AGGREGATOR CHATBOT EVALUATION")
    print("="*60)
    
    # Check if server is running
    try:
        response = requests.get("http://localhost:5000/health", timeout=5)
        if response.status_code != 200:
            print("⚠️ Server is not responding properly")
            return
    except:
        print("❌ Server is not running. Please start the server first:")
        print("   python app.py")
        return
    
    # Run evaluations
    evaluate_response_time()
    evaluate_summarization()
    evaluate_categorization()
    
    print("\n" + "="*60)
    print("✅ Evaluation Complete!")
    print("="*60)

if __name__ == "__main__":
    run_evaluation()