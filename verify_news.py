
import os
import sys
import json
import time

# Ensure backend directory is in python path
sys.path.append(os.path.join(os.getcwd(), "backend"))

from backend.news.news_scraper import scrape_ipo_news
from backend.news.sentiment_scoring import score_news_articles

def verify_news_stages():
    print("🧪 Verifying Stage 8 (News) & Stage 9 (Sentiment)...")
    
    # Configuration
    COMPANY_NAME = "Swiggy"
    COMPANY_SLUG = "swiggy_test"
    BASE_DIR = f"data/{COMPANY_SLUG}/extracted"
    os.makedirs(BASE_DIR, exist_ok=True)
    
    NEWS_JSON = os.path.join(BASE_DIR, "news.json")
    SENTIMENT_JSON = os.path.join(BASE_DIR, "news_sentiment.json")

    try:
        # ===================== STAGE 8 — NEWS SCRAPING =====================
        print(f"\n📰 STAGE 8 — Scraping News for: {COMPANY_NAME}")
        start_time = time.time()
        
        # Scrape news
        news = scrape_ipo_news(COMPANY_NAME, sector="Food Delivery")
        
        duration = time.time() - start_time
        print(f"✅ Scraping complete in {duration:.2f}s")
        print(f"   🗞️  Found {len(news)} articles")
        
        # Save news
        with open(NEWS_JSON, "w", encoding="utf-8") as f:
            json.dump(news, f, indent=2)
        print(f"   💾 Saved to: {NEWS_JSON}")

        if not news:
            print("❌ No news found! Cannot proceed to sentiment scoring.")
            return

        # ===================== STAGE 9 — SENTIMENT SCORING =====================
        print(f"\n🧠 STAGE 9 — Scoring Sentiment")
        start_time = time.time()
        
        # Score sentiment
        sentiment_output = score_news_articles(news)
        
        duration = time.time() - start_time
        print(f"✅ Scoring complete in {duration:.2f}s")
        
        # Display results
        overall = sentiment_output.get('overall_sentiment', {})
        print(f"   📊 Overall Label: {overall.get('label')}")
        print(f"   💯 Overall Score: {overall.get('score')}")
        
        # Save sentiment
        with open(SENTIMENT_JSON, "w", encoding="utf-8") as f:
            json.dump(sentiment_output, f, indent=2)
        print(f"   💾 Saved to: {SENTIMENT_JSON}")
        
        print("\n🎉 Verification Successful!")

    except Exception as e:
        print(f"\n❌ Verification Failed:")
        print(str(e))
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    verify_news_stages()
