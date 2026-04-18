from rich.console import Console
from rich.table import Table
import feedparser

def fetch_feed(url):
    feed = feedparser.parse(url)
    if feed.bozo:  # Check if the feed is malformed
        return None
    return feed

def display_entries(feed):
    console = Console()
    table = Table(title=feed.feed.title)

    table.add_column("Date", style="green", no_wrap=True)
    table.add_column("Title", style="magenta")
    table.add_column("Link", style="blue")

    for entry in feed.entries[:10]: # Display top 10
        date = entry.get("published", "N/A")
        table.add_row(date, entry.title, entry.link)

    console.print(table)

def main():
    while True:
        url = input("\nEnter RSS URL (or 'q' to quit): ").strip()
        if url.lower() == 'q':
            break
        
        feed = fetch_feed(url)
        if feed:
            display_entries(feed)
        else:
            print("❌ Invalid feed URL. Please try again.")

if __name__ == "__main__":
    main()
