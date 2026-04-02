# app.py
# This script runs the main Flask web application for the News Aggregator

from flask import Flask, request, jsonify, render_template
import json
import os
from datetime import datetime
import sys

# Add scripts directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'scripts'))

from scripts.chatbot_interface import chatbot_response, get_news_by_category

# Initialize Flask app
app = Flask(__name__)

# Configure logging
import logging

logging.basicConfig(
    filename='news_aggregator.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


@app.route('/')
def home():
    """Render the main chat interface"""
    return render_template('index.html')


@app.route('/chat', methods=['POST'])
def chat():
    """
    Handle chat messages and return responses
    """
    try:
        data = request.get_json()
        user_input = data.get('message', '')

        if not user_input:
            return jsonify({'response': 'Please enter a message.'})

        # Log user input
        logging.info(f"User Input: {user_input}")

        # Get chatbot response
        response = chatbot_response(user_input)

        # Log bot response
        logging.info(f"Bot Response: {response[:200]}...")

        return jsonify({'response': response})

    except Exception as e:
        logging.error(f"Error processing message: {str(e)}")
        return jsonify({'response': f'Sorry, I encountered an error: {str(e)}'})


@app.route('/api/news', methods=['GET'])
def get_news_api():
    """
    API endpoint to fetch news by category
    """
    category = request.args.get('category', 'general')
    limit = int(request.args.get('limit', 5))

    articles = get_news_by_category(category, limit)

    if not articles:
        return jsonify({'error': 'No articles found', 'articles': []})

    return jsonify({'category': category, 'articles': articles})


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })


if __name__ == '__main__':
    print("=" * 60)
    print("📰 News Aggregator Chatbot Server")
    print("=" * 60)
    print("Open your browser and go to: http://127.0.0.1:5000")
    print("Press Ctrl+C to stop the server")
    print("=" * 60)

    app.run(debug=True, host='0.0.0.0', port=5000)