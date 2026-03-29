from textblob import TextBlob
import tweepy

# 🔑 Load keys
mykeys = open('twitterkeys.txt', 'r').read().splitlines()

bearer_token = mykeys[0]  # ONLY need bearer token for v2

# 🔌 Connect to Twitter API v2
client = tweepy.Client(bearer_token=bearer_token)

search_term = 'stocks'
tweet_amount = 100  # v2 max per request is 100

# 📡 Fetch tweets
response = client.search_recent_tweets(
    query=search_term,
    max_results=tweet_amount,
    tweet_fields=['lang']
)

positive = 0
negative = 0
nuetral = 0
polarity = 0

# 🧠 Process tweets
if response.data is not None:
    for tweet in response.data:
        final_text = tweet.text.replace('RT', '')

        if final_text.startswith('@'):
            if ':' in final_text:
                position = final_text.index(':')
                final_text = final_text[position+2:]

        if final_text.startswith('@'):
            if ' ' in final_text:
                position = final_text.index(' ')
                final_text = final_text[position+2:]

        analysis = TextBlob(final_text)
        tweet_polarity = analysis.sentiment.polarity  # ✅ FIXED

        if tweet_polarity > 0:
            positive += 1
        elif tweet_polarity < 0:
            negative += 1
        else:
            nuetral += 1

        polarity += tweet_polarity
        print(final_text)

# 📊 Results
print(polarity)
print(f'Amount of positive tweets is {positive}')
print(f'Amount of negative tweets is {negative}')
print(f'Amount of nuetral tweets is {nuetral}')