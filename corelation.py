import numpy as np



hours_studied = [2, 4, 6, 8, 10]
exam_scores = [50, 55, 65, 70, 85]
corr1 = np.corrcoef(hours_studied, exam_scores)[0, 1]
print("Positive Correlation (Study vs Scores):", corr1)



tv_hours = [1, 2, 3, 4, 5]
grades = [90, 85, 80, 75, 70]
corr2 = np.corrcoef(tv_hours, grades)[0, 1]
print("Negative Correlation (TV vs Grades):", corr2)



shoe_size = [6, 7, 8, 9, 10]
exam_scores2 = [55, 60, 65, 70, 75]
corr3 = np.corrcoef(shoe_size, exam_scores2)[0, 1]
print("Zero/Weak Correlation (Shoe size vs Scores):", corr3)
