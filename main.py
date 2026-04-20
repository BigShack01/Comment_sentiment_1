

#TO-DO: Now find way to input URL to given post, (or use API) to be fed into this as input

#import math
import nltk
#import numpy as np

nltk.download('vader_lexicon')
## only needs to be run once

from nltk.sentiment import SentimentIntensityAnalyzer

#Section below takes posts(tweets) and does sentiment analysis, outputs list of sentiments and average
sia = SentimentIntensityAnalyzer()

tweets = ["WOW this is amazing!", "I sent an email", "This is absolutely terrible",
          "I mean I like them but they're only okay"]
list = []

for tweet in tweets:
    scores = sia.polarity_scores(tweet)
    scores_list = [scores]
    scores_only = sia.polarity_scores(tweet)['compound']
    print(scores_only)
    list.append(scores_only)

#displays all scores in list-form
print("----")
print("list-style:", list)
print("----")

#average all scores
average = sum(list) / len(list)
print("Average score:", average)
print("----")

#To-Do: Separate to take all comments of a given URL as input
