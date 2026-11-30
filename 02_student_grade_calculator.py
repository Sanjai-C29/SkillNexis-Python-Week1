def calculate_average(marks):
    return sum(marks) / len(marks)

def assign_grade(avg):
    if avg >= 90:
        return "A Grade"
    elif avg >= 80:
        return "B Grade"
    elif avg >= 70:
        return "C Grade"
    elif avg >= 50:
        return "D Grade"
    else:
        return "Fail"

marks = []

for i in range(5):
    mark = float(input("Enter subject mark: "))
    marks.append(mark)

average = calculate_average(marks)
grade = assign_grade(average)

print("Total Marks:", sum(marks))
print("Average:", average)
print("Grade:", grade)44
44
66
77
88
99
77
66
