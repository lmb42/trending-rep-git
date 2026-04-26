import requests
import argparse
from datetime import datetime, timedelta

def fetch_trending(duration, limit):
    # 1. Map duration to days
    days_map = {
        'day': 1,
        'week': 7,
        'month': 30,
        'year': 365
    }
    days_back = days_map.get(duration, 7)
    
    # 2. Calculate date
    target_date = (datetime.now() - timedelta(days=days_back)).strftime('%Y-%m-%d')
    
    print(f"Fetching top {limit} repos since {duration} ({target_date})...")

    # 3. Build API URL
    url = f"https://api.github.com/search/repositories?q=created:>{target_date}&sort=stars&order=desc&per_page={limit}"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        print("\n" + "="*50)
        print(f"🔥 TRENDING REPOS - PAST {duration.upper()} 🔥")
        print("="*50)

        for i, repo in enumerate(data.get('items', []), 1):
            name = repo['full_name']
            stars = repo['stargazers_count']
            lang = repo['language'] or "N/A"
            
            print(f"{i}. {name}")
            print(f"   ⭐ Stars: {stars} | 💻 Language: {lang}")
            print(f"   🔗 Link: https://github.com/{name}")
            print("-" * 30)
            
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # This part handles the CLI arguments
    parser = argparse.ArgumentParser(description="GitHub Trending CLI Tool")
    
    parser.add_argument("--duration", 
                        choices=['day', 'week', 'month', 'year'], 
                        default='week', 
                        help="Time range (day, week, month, year)")
    
    parser.add_argument("--limit", 
                        type=int, 
                        default=10, 
                        help="Number of results to show")

    args = parser.parse_args()
    
    # Run the function with the user's input!
    fetch_trending(args.duration, args.limit)