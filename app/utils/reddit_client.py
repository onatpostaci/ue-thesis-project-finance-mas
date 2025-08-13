import praw
from app.config import REDDIT_CLIENT_ID, REDDIT_SECRET, REDDIT_USER_AGENT

def get_reddit_instance():
    return praw.Reddit(
        client_id=REDDIT_CLIENT_ID,
        client_secret=REDDIT_SECRET,
        user_agent=REDDIT_USER_AGENT
    )

def fetch_posts(symbol: str, limit: int = 25):
    reddit = get_reddit_instance()
    posts = []
    for submission in reddit.subreddit("stocks+wallstreetbets").search(symbol, limit=limit):
        posts.append({
            "id": submission.id,
            "title": submission.title,
            "selftext": submission.selftext,
            "score": submission.score,
            "url": submission.url,
            "created_utc": submission.created_utc,
            "num_comments": submission.num_comments
        })
    return posts
