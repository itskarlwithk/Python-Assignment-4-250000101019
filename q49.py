import marks_module

marks = [85, 90, 78, 92, 88]
print("Marks:", marks)
print("Total Marks:", marks_module.total_marks(marks))
print("Percentage:", round(marks_module.percentage(marks), 2), "%")