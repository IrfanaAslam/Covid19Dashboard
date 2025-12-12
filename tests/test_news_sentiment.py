# Unit tests for news sentiment module
from src.news_sentiment import analyze_articles

def test_sentiment():
    articles = [{'title': 'Covid cases rising', 'description': 'Increase in cases'}]
    result = analyze_articles(articles)
    assert len(result) == 1
    assert 'score' in result[0]
