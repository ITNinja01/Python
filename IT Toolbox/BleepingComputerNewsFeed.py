import feedparser

# The BleepingComputer RSS feed URL used as the data source.
url = 'https://www.bleepingcomputer.com/feed/'

# Parse the remote feed into a feed object and a list of article entries.
feed = feedparser.parse(url)

# Display the feed name before listing its articles.
print(f"Feed: {feed.feed.title}")

# Show the five most recent entries returned by the feed.
for article in feed.entries[:5]:
    print()
    print(f"Title: {article.title}")
    print(f"Summary: {article.summary}")
    print(f"Published: {article.published}")
    print(f"Link: {article.link}")
    print()