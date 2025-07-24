import requests
import random

def get_indian_stock_news():
    # URL to fetch top headlines
    url = 'https://newsapi.org/v2/everything'
    
    # API key
    api_key = 'YOUR-API-KEY'
    
    # Parameters for the request
    parameters = {
        'q': 'Indian stock market',  # Keywords for stock market news
        'language': 'en',  # Language for the news
        'sortBy': 'publishedAt',  # Sorting by latest news
        'apiKey': api_key
    }
    
    # Making a request to the NewsAPI
    response = requests.get(url, params=parameters)
    
    # Checking the status of the request
    if response.status_code == 200:
        # Parsing the response
        data = response.json()
        
        # Extracting articles
        articles = data['articles']
        
        # Shuffling the articles
        random.shuffle(articles)
        
        # Formatting the output
        stock_news_updates = "Here are the latest Indian stock market news updates:<br><br>"
        for i, article in enumerate(articles[:5], start=1):
            stock_news_updates += f"{i}. {article['title']}<br>"
        
        return stock_news_updates
    else:
        return f"Failed to fetch news: {response.status_code}"

# Fetch and return the news
# stock_news = get_indian_stock_news()
# print(stock_news)