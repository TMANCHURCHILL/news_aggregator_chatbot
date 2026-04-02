# scripts/summarizer.py
# This script implements text summarization for news articles

import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from nltk.probability import FreqDist
import string

# Download NLTK resources
nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)

def summarize_text_extractive(text, num_sentences=3):
    """
    Extractive summarization using sentence scoring based on word frequencies
    
    Args:
        text (str): The text to summarize
        num_sentences (int): Number of sentences to include in summary
        
    Returns:
        str: Extractive summary
    """
    if not text or len(text) < 50:
        return text
    
    # Tokenize the text into sentences
    sentences = sent_tokenize(text)
    
    if len(sentences) <= num_sentences:
        return text
    
    # Tokenize the text into words
    words = word_tokenize(text.lower())
    
    # Remove punctuation and stop words
    words = [word for word in words 
             if word not in string.punctuation 
             and word not in stopwords.words('english')]
    
    # Calculate word frequencies
    freq_dist = FreqDist(words)
    
    # Score sentences based on word frequencies
    sentence_scores = {}
    
    for sentence in sentences:
        for word in word_tokenize(sentence.lower()):
            if word in freq_dist:
                if sentence not in sentence_scores:
                    sentence_scores[sentence] = freq_dist[word]
                else:
                    sentence_scores[sentence] += freq_dist[word]
    
    # Normalize scores by sentence length
    for sentence in sentence_scores:
        sentence_scores[sentence] = sentence_scores[sentence] / len(word_tokenize(sentence))
    
    # Select the top N sentences with the highest scores
    summarized_sentences = sorted(sentence_scores, 
                                  key=sentence_scores.get, 
                                  reverse=True)[:num_sentences]
    
    # Sort sentences in original order
    summarized_sentences.sort(key=lambda x: sentences.index(x))
    
    # Combine the selected sentences into a summary
    summary = ' '.join(summarized_sentences)
    
    return summary

def summarize_text_abstractive(text, max_length=100, min_length=30):
    """
    Abstractive summarization using Hugging Face Transformers
    
    Args:
        text (str): The text to summarize
        max_length (int): Maximum length of summary
        min_length (int): Minimum length of summary
        
    Returns:
        str: Abstractive summary
    """
    try:
        from transformers import pipeline
        
        # Initialize the summarization pipeline
        summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
        
        # Truncate text if too long
        if len(text) > 1000:
            text = text[:1000]
        
        # Generate summary
        summary = summarizer(text, 
                            max_length=max_length, 
                            min_length=min_length, 
                            do_sample=False)
        
        return summary[0]['summary_text']
        
    except ImportError:
        print("Transformers library not available. Falling back to extractive summarization.")
        return summarize_text_extractive(text, num_sentences=3)
    except Exception as e:
        print(f"Error in abstractive summarization: {e}")
        return summarize_text_extractive(text, num_sentences=3)

def summarize_text(text, method="extractive", num_sentences=3):
    """
    Main summarization function that routes to the appropriate method
    
    Args:
        text (str): The text to summarize
        method (str): "extractive" or "abstractive"
        num_sentences (int): Number of sentences for extractive method
        
    Returns:
        str: Summary of the text
    """
    if not text:
        return "No content available to summarize."
    
    if method == "extractive":
        return summarize_text_extractive(text, num_sentences)
    else:
        return summarize_text_abstractive(text)

# For testing
if __name__ == "__main__":
    print("="*60)
    print("Testing Summarizer")
    print("="*60)
    
    test_text = """
    Natural language processing (NLP) is a subfield of linguistics, computer science, 
    and artificial intelligence concerned with the interactions between computers and 
    human language. In particular, it is about how to program computers to process and 
    analyze large amounts of natural language data. The result is a computer capable 
    of "understanding" the contents of documents, including the contextual nuances of 
    the language within them. The technology can then accurately extract information 
    and insights contained in the documents as well as categorize and organize the 
    documents themselves. NLP enables computers to understand, interpret, and generate 
    human language, opening up a world of possibilities for applications ranging from 
    chatbots and translation services to sentiment analysis and beyond.
    """
    
    print("\nOriginal Text (first 200 chars):")
    print(test_text[:200] + "...")
    
    print("\nExtractive Summary:")
    extractive = summarize_text_extractive(test_text, num_sentences=2)
    print(extractive)
    
    print("\nAbstractive Summary:")
    abstractive = summarize_text_abstractive(test_text)
    print(abstractive)