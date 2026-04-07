#task1_data_collection.py

import requests
import time
import json
import os
from datetime import datetime

TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"

headers = {"User-Agent": "TrendPulse/1.0"}

CATEGORIES = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

def get_category(title):
    if not title:
        return None
    
    title = title.lower()
    
    for category, keywords in CATEGORIES.items():
        if any(keyword in title for keyword in keywords):
            return category
    return None


def main():
    print("Fetching top stories...")

    try:
        res = requests.get(TOP_STORIES_URL, headers=headers)
        res.raise_for_status()
        story_ids = res.json()[:500]
    except Exception as e:
        print(f"Error fetching IDs: {e}")
        return

    # Store category-wise data
    category_data = {cat: [] for cat in CATEGORIES}

    for story_id in story_ids:
        # Stop early if all categories filled
        if all(len(v) >= 25 for v in category_data.values()):
            break

        try:
            response = requests.get(ITEM_URL.format(story_id), headers=headers)
            
            if response.status_code != 200:
                continue

            story = response.json()
            title = story.get("title", "")

            category = get_category(title)

            if category and len(category_data[category]) < 25:
                record = {
                    "post_id": story.get("id"),
                    "title": title,
                    "category": category,
                    "score": story.get("score", 0),
                    "num_comments": story.get("descendants", 0),
                    "author": story.get("by", "unknown"),
                    "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }

                category_data[category].append(record)

        except Exception as e:
            print(f"Error fetching {story_id}: {e}")
            continue

    # Sleep per category (as required)
    for _ in CATEGORIES:
        time.sleep(2)

    # Combine all data
    all_data = []
    for records in category_data.values():
        all_data.extend(records)

    # Save file
    os.makedirs("data", exist_ok=True)
    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(all_data, f, indent=4)

    print(f"\nCollected {len(all_data)} stories. Saved to {filename}")


if __name__ == "__main__":
    main()