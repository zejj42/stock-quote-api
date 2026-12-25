import os


class Config:
    ADMIN_API_KEY = os.environ["ADMIN_API_KEY"]
    
    API_NAME = 'AlphaVantage'
    ALPHAVANTAGE_API_KEY = os.environ["ALPHAVANTAGE_API_KEY"]
    ALPHAVANTAGE_API_URL = "https://www.alphavantage.co/query"
    
    APP_HOST = "0.0.0.0"
    APP_PORT = 5001

    CACHE_NAME = "redis"
    CACHE_HOST = "redis"
    CACHE_PORT = 6379
    CACHE_DB = 0
