# Grokking Machine Learning (2nd Edition) - Chapter 5 Exercises

# ==============================================================================
# EXERCISE 5.1
# Task: Dataset of patients tested for COVID-19 with symptoms:
#   Cough (C), Fever (F), Difficulty breathing (B), Tiredness (T)
#   Patient 1: C=1, F=1, B=1, T=0 -> Sick (1)
#   Patient 2: C=1, F=1, B=0, T=1 -> Sick (1)
#   Patient 3: C=1, F=0, B=1, T=1 -> Sick (1)
#   Patient 4: C=0, F=1, B=1, T=1 -> Sick (1)
#   Patient 5: C=1, F=1, B=0, T=0 -> Healthy (0)
#   Patient 6: C=0, F=0, B=1, T=1 -> Healthy (0)
#   Patient 7: C=1, F=0, B=0, T=0 -> Healthy (0)
#   Patient 8: C=0, F=0, B=0, T=1 -> Healthy (0)
# Question: Build a perceptron model that classifies this dataset.
# ==============================================================================

# Answer: y_hat = step(C + F + B + T - 2.5)
# Why: Every Sick patient has 3 symptoms (score = 3 - 2.5 = 0.5 >= 0 -> 1).
#      Every Healthy patient has 1 or 2 symptoms (score <= 2 - 2.5 = -0.5 < 0 -> 0).

# ==============================================================================
# EXERCISE 5.2
# Task: Perceptron model y_hat = step(2x1 + 3x2 - 4), boundary 2x1 + 3x2 - 4 = 0.
# Point p = (1, 1) with actual label y = 0. Learning rate h = 0.01.
# a. Verify that the point p is misclassified by the model.
# b. Calculate the perceptron error that the model produces at the point p.
# c. Use the perceptron trick to obtain a new model (with h = 0.01).
# d. Find the prediction at p with the new model and verify the error is smaller.
# ==============================================================================

# a. Score at (1, 1): 2(1) + 3(1) - 4 = 1. Since 1 >= 0, y_hat = step(1) = 1.
#    Actual label is y = 0, so p is misclassified (1 != 0).

# b. Perceptron error at p: |2(1) + 3(1) - 4| = 1.

# c. Perceptron trick (since y=0 and y_hat=1, subtract h*x1, h*x2, and h):
#    New w1 = 2 - 0.01(1) = 1.99
#    New w2 = 3 - 0.01(1) = 2.99
#    New bias = -4 - 0.01 = -4.01
#    Answer: y_hat = step(1.99x1 + 2.99x2 - 4.01)

# d. New score at (1, 1): 1.99(1) + 2.99(1) - 4.01 = 0.97 >= 0 -> y_hat = 1.
#    New error: |0.97| = 0.97, which is smaller than the original error (1).

# ==============================================================================
# EXERCISE 5.3
# Task: Build perceptrons for logical gates (inputs x1, x2 in {0, 1}):
# a. AND gate: (0,0)->0, (0,1)->0, (1,0)->0, (1,1)->1
# b. OR gate:  (0,0)->0, (0,1)->1, (1,0)->1, (1,1)->1
# c. Show that there is no perceptron that models the XOR gate:
#    (0,0)->0, (0,1)->1, (1,0)->1, (1,1)->0
# ==============================================================================

# a. AND gate:
#    Answer: y_hat = step(x1 + x2 - 1.5)
#    Check: Only (1, 1) gives 1 + 1 - 1.5 = 0.5 >= 0 -> 1; all others give < 0 -> 0.

# b. OR gate:
#    Answer: y_hat = step(x1 + x2 - 0.5)
#    Check: (0, 0) gives -0.5 < 0 -> 0; (0,1), (1,0), and (1,1) all give >= 0.5 -> 1.

# c. XOR gate (proof no single perceptron exists):
#    Suppose a perceptron step(w1*x1 + w2*x2 + b) exists:
#    1) From (0, 0) -> 0:  b < 0
#    2) From (0, 1) -> 1:  w2 + b >= 0
#    3) From (1, 0) -> 1:  w1 + b >= 0
#    4) From (1, 1) -> 0:  w1 + w2 + b < 0
#    Adding inequalities (2) and (3) gives: w1 + w2 + 2b >= 0.
#    Since b < 0, w1 + w2 + b must be strictly greater than w1 + w2 + 2b >= 0,
#    which contradicts inequality (4) (w1 + w2 + b < 0). Thus, XOR is not linearly separable.
