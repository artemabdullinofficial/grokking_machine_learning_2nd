# Grokking Machine Learning (2nd Edition) - Chapter 4 Exercises

# ==============================================================================
# EXERCISE 4.1
# Task: We trained four models on the same dataset with different hyperparameters
# and recorded their training and testing errors:
#   Model 1: Training error = 0.1, Testing error = 1.8
#   Model 2: Training error = 0.4, Testing error = 1.2
#   Model 3: Training error = 0.6, Testing error = 0.8
#   Model 4: Training error = 1.9, Testing error = 2.3
# a. Which model would you select for this dataset?
# b. Which model looks like it's underfitting the data?
# c. Which model looks like it's overfitting the data?
# ==============================================================================

# a. Model 3.
#    Why: It has the lowest testing error (0.8), meaning it generalizes best to
#    new, unseen data.

# b. Model 4.
#    Why: Both its training error (1.9) and testing error (2.3) are high—the
#    model is too simple to capture the pattern even in the training data.

# c. Model 1.
#    Why: It has an extremely low training error (0.1) but a high testing error
#    (1.8)—it memorized the training data instead of learning the general trend.

# ==============================================================================
# EXERCISE 4.2
# Task: Dataset:
#   (x=1, y=2), (x=2, y=2.5), (x=3, y=6), (x=4, y=14.5), (x=5, y=34)
# Polynomial regression model: y_hat = 0.25x^3 - 0.5x^2 + 0.25x + 2
# Regularization parameter: lambda = 0.1 | Base error function: MAE
# a. Calculate the lasso regression error (MAE + lambda * L1 norm).
# b. Calculate the ridge regression error (MAE + lambda * L2 norm).
# ==============================================================================

# Step 1: Predictions (y_hat) and absolute errors |y - y_hat|:
#   x=1 -> y_hat = 0.25(1) - 0.5(1) + 0.25(1) + 2 = 2.0      -> |2 - 2.0| = 0
#   x=2 -> y_hat = 0.25(8) - 0.5(4) + 0.25(2) + 2 = 2.5      -> |2.5 - 2.5| = 0
#   x=3 -> y_hat = 0.25(27) - 0.5(9) + 0.25(3) + 2 = 5.0     -> |6 - 5.0| = 1.0
#   x=4 -> y_hat = 0.25(64) - 0.5(16) + 0.25(4) + 2 = 11.0   -> |14.5 - 11.0| = 3.5
#   x=5 -> y_hat = 0.25(125) - 0.5(25) + 0.25(5) + 2 = 22.0  -> |34 - 22.0| = 12.0
#   MAE = (0 + 0 + 1.0 + 3.5 + 12.0) / 5 = 16.5 / 5 = 3.3

# Step 2: Regularization norms (using weights w = [0.25, -0.5, 0.25], excluding bias 2):
#   L1 norm = |0.25| + |-0.5| + |0.25| = 1.0
#   L2 norm = (0.25)^2 + (-0.5)^2 + (0.25)^2 = 0.0625 + 0.25 + 0.0625 = 0.375

# a. Lasso regression error (MAE + lambda * L1):
#    Answer: 3.3 + 0.1 * 1.0 = 3.4

# b. Ridge regression error (MAE + lambda * L2):
#    Answer: 3.3 + 0.1 * 0.375 = 3.3375
