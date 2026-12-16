# Grokking Machine Learning (2nd Edition) - Chapter 2 Exercises

# ==============================================================================
# EXERCISE 2.1: Supervised vs. Unsupervised Learning
# ==============================================================================

# a. Friend recommendations on a social network
#    Answer: Unsupervised learning. No labels exist; it groups users with mutual friends.

# b. Dividing news into topics on a news site
#    Answer: Unsupervised learning. No predefined labels; it clusters articles by similar words.

# c. Google autocomplete for sentences
#    Answer: Supervised learning. Uses real sentences where the actual next word is the label.

# d. Product recommendations based on past purchases
#    Answer: Unsupervised learning. No labels; it spots patterns in items bought together.

# e. Catching fraudulent credit card transactions
#    Answer: Supervised learning. Trained on past transactions labeled "fraud" or "normal".


# ==============================================================================
# EXERCISE 2.2: Regression vs. Classification
# ==============================================================================

# a. Predicting how much money a user will spend on a site
#    Answer: Regression. The output is a continuous number (dollar amount).

# b. Voice assistant turning voice into text
#    Answer: Classification. Matches sounds to discrete words from a dictionary.

# c. Buying or selling stock from a company
#    Answer: Classification. Chooses a discrete action: "Buy", "Sell", or "Hold".

# d. YouTube recommending a video to a user
#    Answer: Classification. Predicts a discrete "Yes" or "No" click outcome.


# ==============================================================================
# EXERCISE 2.3: Self-Driving Car ML Problems
# ==============================================================================

# 1. Spotting pedestrians, traffic lights, and cars
#    Answer: Supervised learning (Classification). Labels objects in camera photos
#    into categories like "person", "car", or "stop sign".

# 2. Setting steering angle and speed
#    Answer: Supervised learning (Regression). Predicts exact numbers like steering
#    degrees and speed.

# 3. Merging and navigating in traffic
#    Answer: Reinforcement learning. Learns in a simulator through rewards for safe
#    driving and penalties for crashes.