# Grokking Machine Learning (2nd Edition) - Chapter 3 Exercises

# ==============================================================================
# EXERCISE 3.1
# Task: A website has trained a linear regression model to predict the amount of
# minutes that a user will spend on the site. The formula they have obtained is:
#   t_hat = 0.8d + 0.6m + 0.6y + 0.3a + 2.5
# Where t_hat is the predicted time in minutes, and d, m, y, and a are indicator
# variables (0 or 1):
#   d = user is on desktop
#   m = user is on mobile device
#   y = user is young (under 21 years old)
#   a = user is an adult (21 years old or older)
# Question: If a 45-year-old user looks at the website from their phone, what is
# the expected time they will spend on the site?
# ==============================================================================

# Answer: 3.4 minutes.
# Why: A 45-year-old on a phone has d=0, m=1, y=0, a=1.
#      t_hat = 0.8(0) + 0.6(1) + 0.6(0) + 0.3(1) + 2.5 = 3.4


# ==============================================================================
# EXERCISE 3.2
# Task: Imagine we trained a linear regression model on a medical dataset that
# predicts the expected life span of a patient.
# a) State if the weight attached to each feature is positive, negative, or zero:
#    1. Number of hours of exercise the patient gets per week
#    2. Number of cigarettes the patient smokes per week
#    3. Number of family members with heart problems
#    4. Number of siblings of the patient
#    5. Whether or not the patient has been hospitalized
# b) Do you think the bias is positive, negative, or zero?
# ==============================================================================

# a) Feature weights:
#    1. Hours of exercise per week -> Positive (exercise increases life span).
#    2. Cigarettes smoked per week -> Negative (smoking lowers life span).
#    3. Family members with heart problems -> Negative (family history lowers life span).
#    4. Number of siblings -> Zero (no meaningful impact on life span).
#    5. Whether the patient has been hospitalized -> Negative (indicates health issues).

# b) Bias:
#    Answer: Positive. Even when all feature values are 0, a person still has a
#    positive baseline expected life span.


# ==============================================================================
# EXERCISE 3.3
# Task: Dataset of houses with sizes (in sq ft) and prices (in dollars), using
# the trained model p_hat = 2s + 50:
#   House 1: s = 100, p = 200
#   House 2: s = 200, p = 475
#   House 3: s = 200, p = 400
#   House 4: s = 250, p = 520
#   House 5: s = 325, p = 735
# a. Calculate the predictions that this model makes on the dataset.
# b. Calculate the mean absolute error (MAE) of this model.
# c. Calculate the root mean square error (RMSE) of this model.
# ==============================================================================

# a. Predictions (p_hat = 2s + 50):
#    House 1: 2(100) + 50 = 250
#    House 2: 2(200) + 50 = 450
#    House 3: 2(200) + 50 = 450
#    House 4: 2(250) + 50 = 550
#    House 5: 2(325) + 50 = 700

# b. Mean Absolute Error (MAE):
#    Errors: |200-250|=50, |475-450|=25, |400-450|=50, |520-550|=30, |735-700|=35
#    Answer: (50 + 25 + 50 + 30 + 35) / 5 = 190 / 5 = 38.0

# c. Root Mean Square Error (RMSE):
#    Squared errors: 50^2=2500, 25^2=625, 50^2=2500, 30^2=900, 35^2=1225
#    MSE = (2500 + 625 + 2500 + 900 + 1225) / 5 = 7750 / 5 = 1550.0
#    Answer: sqrt(1550) ≈ 39.37


# ==============================================================================
# EXERCISE 3.4
# Task: Move the line y_hat = 2x + 3 closer to the point (x, y) = (5, 15) using
# learning rate h = 0.01.
# a. Apply the absolute trick to modify the line above to be closer to the point.
# b. Apply the square trick to modify the line above to be closer to the point.
# ==============================================================================

# Note: At x = 5, y_hat = 2(5) + 3 = 13. Since 15 > 13, the point is above the line.

# a. Absolute trick (slope + h*x, y-intercept + h):
#    New slope: 2 + 0.01(5) = 2.05
#    New y-intercept: 3 + 0.01 = 3.01
#    Answer: y_hat = 2.05x + 3.01

# b. Square trick (slope + h*x*(y - y_hat), y-intercept + h*(y - y_hat)):
#    Difference (y - y_hat) = 15 - 13 = 2
#    New slope: 2 + 0.01(5)(2) = 2.1
#    New y-intercept: 3 + 0.01(2) = 3.02
#    Answer: y_hat = 2.1x + 3.02
