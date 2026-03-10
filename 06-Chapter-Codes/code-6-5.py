# Required installation: pip install azure-ai-textanalytics
# Note: This code assumes a TextAnalyticsClient has been created as 'client'
# See code-6-2.py for client initialization example

result = client.analyze_sentiment(
    ["Shipping was late, but support was excellent."],
    show_opinion_mining=True
)

for doc in result:
    print(doc.sentiment, doc.confidence_scores)
    for s in doc.sentences:
        print("-", s.sentiment, s.confidence_scores)

# Note: This example demonstrates sentiment analysis with opinion mining using the Azure AI Text Analytics SDK.
# The analyze_sentiment method returns overall sentiment (positive, negative, neutral, mixed) with confidence scores.
# Setting show_opinion_mining=True enables aspect-based sentiment analysis to identify specific opinion targets.
# The result includes:
# - doc.sentiment: Overall document sentiment
# - doc.confidence_scores: Confidence for positive, negative, and neutral sentiments
# - s.sentiment: Sentiment for each sentence
# To access opinion targets (e.g., "shipping", "support") and their assessments, iterate through doc.sentences[i].mined_opinions.
