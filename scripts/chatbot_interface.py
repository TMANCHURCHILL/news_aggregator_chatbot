# scripts/chatbot_interface.py
# This script defines the chatbot's frontend interface for the news aggregator

import json
import os
import random
from datetime import datetime

# Create data directory if it doesn't exist
os.makedirs('data', exist_ok=True)

# Simulated news data
SIMULATED_NEWS_FILE = 'data/simulated_news.json'


def load_simulated_news():
    """
    Load simulated news data from JSON file
    """
    # Create simulated news file if it doesn't exist
    if not os.path.exists(SIMULATED_NEWS_FILE):
        create_simulated_news_file()

    with open(SIMULATED_NEWS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def create_simulated_news_file():
    """
    Create simulated news data file
    """
    simulated_news = {
        "general": [
            {
                "title": "Global Climate Summit Reaches Historic Agreement",
                "source": "World News Network",
                "description": "World leaders have reached a landmark agreement to reduce carbon emissions by 50% by 2030.",
                "content": "In a historic moment for global climate action, leaders from nearly 200 countries have agreed to unprecedented emissions reduction targets. The agreement sets ambitious goals for renewable energy adoption and fossil fuel phase-out.",
                "url": "https://example.com/climate-summit",
                "publishedAt": "2024-01-15T10:30:00Z"
            },
            {
                "title": "Breakthrough in Quantum Computing Announced",
                "source": "Tech Times",
                "description": "Scientists have achieved a major breakthrough in quantum computing.",
                "content": "Researchers have successfully demonstrated a 100-qubit quantum processor that maintains coherence for unprecedented durations. This breakthrough could revolutionize drug discovery and artificial intelligence.",
                "url": "https://example.com/quantum-computing",
                "publishedAt": "2024-01-14T15:45:00Z"
            },
            {
                "title": "New Study Reveals Health Benefits of Mediterranean Diet",
                "source": "Health Daily",
                "description": "Long-term study confirms Mediterranean diet reduces heart disease risk.",
                "content": "A 10-year study has found that adherence to the Mediterranean diet reduces cardiovascular events by 40% and slows cognitive decline by 30%.",
                "url": "https://example.com/mediterranean-diet",
                "publishedAt": "2024-01-13T09:15:00Z"
            }
        ],
        "technology": [
            {
                "title": "Apple Unveils Revolutionary AI-Powered iPhone",
                "source": "TechCrunch",
                "description": "The new iPhone features on-device AI processing and 48MP camera.",
                "content": "Apple has announced its most advanced iPhone yet, featuring a custom AI chip that enables real-time language translation and advanced photo editing.",
                "url": "https://example.com/new-iphone",
                "publishedAt": "2024-01-15T08:00:00Z"
            },
            {
                "title": "Google Releases Gemini AI Model",
                "source": "The Verge",
                "description": "Google's most capable AI model outperforms GPT-4 on multiple benchmarks.",
                "content": "Google has released Gemini, its most advanced AI model to date. The multimodal system can understand and generate text, images, audio, and video.",
                "url": "https://example.com/google-gemini",
                "publishedAt": "2024-01-14T14:20:00Z"
            },
            {
                "title": "Tesla's Optimus Robot Begins Factory Trials",
                "source": "Wired",
                "description": "Tesla's humanoid robot is now performing simple tasks at Gigafactory Texas.",
                "content": "Tesla's Optimus robot has begun trial operations at the company's Texas factory, performing repetitive assembly tasks.",
                "url": "https://example.com/tesla-optimus",
                "publishedAt": "2024-01-13T11:00:00Z"
            }
        ],
        "business": [
            {
                "title": "Stock Markets Hit Record Highs",
                "source": "Financial Times",
                "description": "S&P 500 and Nasdaq reach all-time highs on AI optimism.",
                "content": "US stock markets closed at record highs today, driven by strong earnings from technology companies and optimism about artificial intelligence.",
                "url": "https://example.com/markets-record",
                "publishedAt": "2024-01-15T16:30:00Z"
            },
            {
                "title": "Federal Reserve Signals Rate Cuts in 2024",
                "source": "Bloomberg",
                "description": "Fed officials indicate three rate cuts possible this year.",
                "content": "Federal Reserve officials have signaled that interest rate cuts are likely in 2024 as inflation continues to moderate.",
                "url": "https://example.com/fed-rate-cuts",
                "publishedAt": "2024-01-14T13:45:00Z"
            }
        ],
        "sports": [
            {
                "title": "Champions League Quarterfinal Draw Revealed",
                "source": "ESPN",
                "description": "Real Madrid to face Manchester City in blockbuster quarterfinal.",
                "content": "The UEFA Champions League quarterfinal draw has set up several exciting ties, including Real Madrid vs Manchester City.",
                "url": "https://example.com/champions-league",
                "publishedAt": "2024-01-15T12:00:00Z"
            },
            {
                "title": "Super Bowl Sets New Viewership Record",
                "source": "Sports Illustrated",
                "description": "Over 120 million viewers tuned in for this year's Super Bowl.",
                "content": "This year's Super Bowl attracted a record-breaking 123.4 million viewers across all platforms.",
                "url": "https://example.com/super-bowl-record",
                "publishedAt": "2024-01-14T09:30:00Z"
            }
        ],
        "entertainment": [
            {
                "title": "Oscar Nominations Announced",
                "source": "Variety",
                "description": "Oppenheimer leads with 13 nominations.",
                "content": "The 96th Academy Award nominations have been announced, with 'Oppenheimer' leading with 13 nods.",
                "url": "https://example.com/oscar-nominations",
                "publishedAt": "2024-01-15T05:45:00Z"
            },
            {
                "title": "Taylor Swift Announces New Album",
                "source": "Billboard",
                "description": "Pop superstar reveals April release date for her 11th studio album.",
                "content": "Taylor Swift has announced her 11th studio album, 'The Tortured Poets Department,' set for release on April 19.",
                "url": "https://example.com/taylor-swift-album",
                "publishedAt": "2024-01-14T20:15:00Z"
            }
        ]
    }

    with open(SIMULATED_NEWS_FILE, 'w', encoding='utf-8') as f:
        json.dump(simulated_news, f, indent=4)

    print(f"✅ Created simulated news file: {SIMULATED_NEWS_FILE}")


def get_news_by_category(category="general", limit=5):
    """
    Get news articles by category from simulated data

    Args:
        category (str): News category (general, technology, business, sports, entertainment)
        limit (int): Maximum number of articles to return

    Returns:
        list: List of articles
    """
    news_data = load_simulated_news()

    # Map category to key in JSON
    category_map = {
        "general": "general",
        "technology": "technology",
        "tech": "technology",
        "business": "business",
        "sports": "sports",
        "entertainment": "entertainment",
        "entertain": "entertainment"
    }

    key = category_map.get(category.lower(), "general")
    articles = news_data.get(key, [])

    return articles[:limit]


def summarize_article(article, num_sentences=2):
    """
    Create a simple summary of an article

    Args:
        article (dict): Article dictionary
        num_sentences (int): Number of sentences for summary

    Returns:
        str: Article summary
    """
    content = article.get("content", article.get("description", ""))

    if not content:
        return "No content available."

    # Simple extractive summarization
    sentences = content.split('. ')
    if len(sentences) <= num_sentences:
        return content

    # Take first few sentences as summary
    summary = '. '.join(sentences[:num_sentences])
    if not summary.endswith('.'):
        summary += '.'

    return summary


def format_news_response(articles, category):
    """
    Format news articles for display

    Args:
        articles (list): List of articles
        category (str): News category

    Returns:
        str: Formatted response
    """
    if not articles:
        return f"📰 No news available for {category} at the moment. Please try another category."

    response = f"📰 **{category.upper()} NEWS** 📰\n\n"
    response += f"📅 {datetime.now().strftime('%B %d, %Y at %I:%M %p')}\n\n"
    response += "─" * 40 + "\n\n"

    for i, article in enumerate(articles, 1):
        title = article.get("title", "No title")
        source = article.get("source", "Unknown source")
        description = article.get("description", "")
        url = article.get("url", "")

        response += f"**{i}. {title}**\n"
        response += f"   📍 Source: {source}\n"
        response += f"   📝 {description}\n"
        if url:
            response += f"   🔗 Read more: {url}\n"
        response += "\n" + "─" * 30 + "\n\n"

    response += "💡 *Tip: Try 'technology news', 'business news', 'sports news', or 'entertainment news' for more categories!*"

    return response


def chatbot_response(user_input):
    """
    Generate response based on user input

    Args:
        user_input (str): User input text

    Returns:
        str: Chatbot response
    """
    user_input_lower = user_input.lower().strip()

    # Handle different commands
    if user_input_lower in ['help', 'commands', 'what can you do?']:
        return ("🤖 **News Aggregator Chatbot - Help**\n\n"
                "Here are the commands you can use:\n\n"
                "📰 **Get News by Category:**\n"
                "• `latest news` or `news` - Get general news\n"
                "• `technology news` or `tech news` - Technology news\n"
                "• `business news` - Business & finance news\n"
                "• `sports news` - Sports news\n"
                "• `entertainment news` - Entertainment news\n\n"
                "💡 **Other Commands:**\n"
                "• `help` - Show this help message\n"
                "• `exit` or `quit` - Exit the chatbot\n\n"
                "Try typing 'latest news' to get started!")

    elif user_input_lower in ['exit', 'quit', 'goodbye', 'bye']:
        return "👋 Goodbye! Have a great day! Come back anytime for the latest news updates!"

    # News category detection
    elif any(word in user_input_lower for word in ['technology', 'tech news']):
        articles = get_news_by_category("technology", limit=3)
        return format_news_response(articles, "Technology")

    elif 'business' in user_input_lower:
        articles = get_news_by_category("business", limit=3)
        return format_news_response(articles, "Business")

    elif 'sports' in user_input_lower:
        articles = get_news_by_category("sports", limit=3)
        return format_news_response(articles, "Sports")

    elif 'entertainment' in user_input_lower or 'entertain' in user_input_lower:
        articles = get_news_by_category("entertainment", limit=3)
        return format_news_response(articles, "Entertainment")

    elif any(word in user_input_lower for word in ['latest news', 'news', 'general', 'headlines']):
        articles = get_news_by_category("general", limit=5)
        return format_news_response(articles, "Latest Headlines")

    else:
        return ("🤖 I'm not sure I understand. Try one of these commands:\n\n"
                "• `latest news` - Get general news\n"
                "• `technology news` - Technology news\n"
                "• `business news` - Business news\n"
                "• `sports news` - Sports news\n"
                "• `entertainment news` - Entertainment news\n"
                "• `help` - Show all commands\n\n"
                "What would you like to know about?")


def run_console_chatbot():
    """
    Run the chatbot in console mode
    """
    print("\n" + "=" * 60)
    print("📰 NEWS AGGREGATOR CHATBOT")
    print("=" * 60)
    print("Your AI-powered news assistant")
    print("-" * 40)
    print("Type 'help' to see commands, or 'exit' to quit")
    print("-" * 40)

    while True:
        try:
            user_input = input("\n📱 You: ").strip()

            if not user_input:
                continue

            response = chatbot_response(user_input)
            print(f"\n🤖 ChatBot: {response}")

            if user_input.lower() in ['exit', 'quit']:
                break

        except KeyboardInterrupt:
            print("\n\n🤖 ChatBot: Goodbye! Have a great day!")
            break
        except Exception as e:
            print(f"\n🤖 ChatBot: Sorry, I encountered an error: {e}")


if __name__ == "__main__":
    run_console_chatbot()