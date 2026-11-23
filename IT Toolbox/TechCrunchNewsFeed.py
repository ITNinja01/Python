from dataclasses import dataclass
from typing import List, Optional
import xml.etree.ElementTree as ET

import requests

@dataclass
class TechCrunchArticle:
    title: Optional[str]
    link: Optional[str]
    description: Optional[str]
    published: Optional[str]


def _local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def _child_text(element: ET.Element, name: str) -> Optional[str]:
    for child in element:
        if _local_name(child.tag) == name:
            return child.text
    return None


def get_articles() -> List[TechCrunchArticle]:
    response = requests.get("https://techcrunch.com/feed/", timeout=30)
    response.raise_for_status()
    root = ET.fromstring(response.content)

    channel = next(
        (child for child in root if _local_name(child.tag) == "channel"),
        root,
    )
    return [
        TechCrunchArticle(
            title=_child_text(item, "title"),
            link=_child_text(item, "link"),
            description=_child_text(item, "description"),
            published=_child_text(item, "pubDate"),
        )
        for item in channel
        if _local_name(item.tag) == "item"
    ]

if __name__ == "__main__":
    for article in get_articles():
        print()
        print(article.title)
        print(article.description)
        print(article.published)
        print(article.link)
