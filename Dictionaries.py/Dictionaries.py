# Using Dictionaries to change scores to grading.
student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}

student_grades = {}
for student_names in student_scores:
    score = student_scores[student_names]
    if score >= 91 :
        student_grades[student_names] = "Outstanding"
    elif score >= 81 and score <= 90:
        student_grades[student_names] = "Exceeds Expectation"
    elif score >= 71 and score <= 80:
        student_grades[student_names] = "Acceptable"
    else:   
        student_grades[student_names] = "Fail"

print(student_grades)            
