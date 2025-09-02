#Mood Analysis & Recommendation

from textblob import TextBlob

def analyze_mood(user_input):
    # Simple sentiment analysis
    blob = TextBlob(user_input)
    polarity = blob.sentiment.polarity

    if polarity > 0.2:
        mood = "Happy"
        recommendation = "Keep it up! Maybe go for a walk or enjoy a hobby."
    elif polarity < -0.2:
        mood = "Sad"
        recommendation = "It’s okay to feel sad. Try talking to a friend or journaling."
    else:
        mood = "Neutral"
        recommendation = "How about listening to some music or meditating?"

    return mood, recommendation
