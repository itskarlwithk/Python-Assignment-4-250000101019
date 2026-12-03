def total_marks(marks):
    return sum(marks)

def percentage(marks, max_per_subject=100):
    total_max = len(marks) * max_per_subject
    return (sum(marks) / total_max) * 100