import feedparser
from bs4 import BeautifulSoup

# The Windows Latest RSS feed URL used as the data source.
url = 'https://www.windowslatest.com/feed/'

# Parse the remote feed into a feed object and a list of article entries.
feed = feedparser.parse(url)

# Display the feed name before listing its articles.
print(f"Feed: {feed.feed.title}")

# Show the five most recent entries returned by the feed.
for article in feed.entries[:5]:

    # Convert the HTML summary into plain text for readable terminal output.
    soup = BeautifulSoup(article.summary, "html.parser")
    print()
    print(f"Title: {article.title}")
    print(f"Summary: {soup.get_text(separator=' ', strip=True)}")
    print(f"Published: {article.published}")
    print(f"Link: {article.link}")
    print()