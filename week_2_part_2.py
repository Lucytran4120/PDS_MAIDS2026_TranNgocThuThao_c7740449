import numpy as np

scores = np.array([
    [55, 62, 71, 68],
    [78, 85, 88, 90],
    [45, 50, 48, 52],
    [90, 92, 94, 96],
    [60, 65, 70, 75],
])


# Task 1: Understand the Data
print(scores.shape)
# How many students are there?
# Ans: 5 students (rows).
# How many assessments are there?
# Ans: 4 assessments (columns).


# Task 2: Average Performance
student_avg = scores.mean(axis=1)
assessment_avg = scores.mean(axis=0)
print(student_avg)
print(assessment_avg)


# Task 3: Pass / Fail Analysis
passed_all = np.all(scores >= 40, axis=1)
print(passed_all)
print(passed_all.sum())


# Task 4: High Performers
distinction_mask = student_avg >= 70
print(distinction_mask)
print(student_avg[distinction_mask])


# Task 5: Normalisation
scores_norm = (scores - scores.min()) / (scores.max() - scores.min())
print(scores_norm)


# Task 6: Data Filtering
overall_mean = scores.mean()
above_mean = scores[scores > overall_mean]
print(above_mean)
print(len(above_mean))


# Task 7: Reflection
# - Why is NumPy more suitable than Python lists here?
# Ans: NumPy supports 2D array operations, axis-based averages, broadcasting
# for normalisation, and boolean masking without nested loops.
#
# - Which task would be hardest without NumPy?
# Ans: Task 5 (normalisation) and Task 2/3 (axis-based averages and pass checks)
# would require nested loops with plain Python lists.
