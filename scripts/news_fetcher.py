# scripts/news_fetcher.py
# This script handles fetching news articles from various sources using NewsAPI

import json
import requests
import os
from datetime import datetime

# Create data directory if it doesn't exist
os.makedirs('data', exist_ok=True)

def fetch_news():
    """
    Fetch news articles from all sources listed in news_sources.json
    and save them to articles.json
    """
    # Load news sources
    with open('data/news_sources.json', 'r') as file:
        news_sources = json.load(file)["sources"]
    
    all_articles = []
    
    print("="*60)
    print("Fetching news articles...")
    print("="*60)
    
    for source in news_sources:
        print(f"\nFetching from {source['name']}...")
        
        try:
            response = requests.get(source["url"], timeout=10)
            
            if response.status_code == 200:
                news_data = response.json()
                
                if news_data.get("status") == "ok":
                    articles = news_data.get("articles", [])
                    
                    for article in articles:
                        all_articles.append({
                            "source": source["name"],
                            "title": article.get("title", ""),
                            "description": article.get("description", ""),
                            "content": article.get("content", ""),
                            "url": article.get("url", ""),
                            "publishedAt": article.get("publishedAt", ""),
                            "fetchedAt": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        })
                    
                    print(f"  ✅ Fetched {len(articles)} articles from {source['name']}")
                else:
                    print(f"  ❌ API error from {source['name']}: {news_data.get('message', 'Unknown error')}")
            else:
                print(f"  ❌ Failed to fetch from {source['name']}: HTTP {response.status_code}")
                
        except requests.exceptions.RequestException as e:
            print(f"  ❌ Error fetching from {source['name']}: {e}")
        except json.JSONDecodeError as e:
            print(f"  ❌ JSON decode error from {source['name']}: {e}")
    
    # Save articles to file
    with open('data/articles.json', 'w', encoding='utf-8') as file:
        json.dump(all_articles, file, indent=4, ensure_ascii=False)
    
    print("\n" + "-"*40)
    print(f"✅ Total articles fetched: {len(all_articles)}")
    print(f"✅ Saved to: data/articles.json")
    print("="*60)
    
    return all_articles

def fetch_news_by_category(category="general", api_key=None):
    """
    Fetch news articles by category using NewsAPI
    
    Args:
        category (str): News category (general, business, technology, sports, entertainment)
        api_key (str): NewsAPI key (optional)
        
    Returns:
        list: List of articles
    """
    if api_key is None:
        # Try to get from environment or use placeholder
        api_key = os.environ.get('NEWS_API_KEY', 'your_newsapi_api_key')
    
    url = f"https://newsapi.org/v2/top-headlines?country=us&category={category}&apiKey={api_key}"
    
    try:
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            news_data = response.json()
            
            if news_data.get("status") == "ok":
                articles = []
                for article in news_data.get("articles", []):
                    articles.append({
                        "source": article.get("source", {}).get("name", "Unknown"),
                        "title": article.get("title", ""),
                        "description": article.get("description", ""),
                        "content": article.get("content", ""),
                        "url": article.get("url", ""),
                        "publishedAt": article.get("publishedAt", ""),
                        "category": category
                    })
                return articles
            else:
                print(f"API Error: {news_data.get('message', 'Unknown error')}")
                return []
        else:
            print(f"HTTP Error: {response.status_code}")
            return []
            
    except Exception as e:
        print(f"Error fetching news: {e}")
        return []

# For testing
if __name__ == "__main__":
    print("Testing News Fetcher...")
    fetch_news()
    
    print("\nTesting category fetch...")
    tech_news = fetch_news_by_category("technology")
    print(f"Fetched {len(tech_news)} technology articles")