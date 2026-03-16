import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key-here'
    UPLOAD_FOLDER = 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # Adzuna API Configuration - GET THESE FROM https://developer.adzuna.com/
    ADZUNA_APP_ID = '87d232c6'
    ADZUNA_APP_KEY = '9af85da0752fbdba89667adea03dc547'
    
    # Reed API Configuration
    REED_API_KEY = 'your-reed-api-key'
    
    # Job scraping settings
    JOB_SEARCH_LOCATION = 'india'
    MAX_JOBS_PER_SKILL = 10