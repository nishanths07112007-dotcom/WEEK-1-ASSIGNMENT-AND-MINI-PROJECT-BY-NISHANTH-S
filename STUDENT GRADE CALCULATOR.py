def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"

n = int(input("Enter number of subjects: "))

total = 0

for i in range(n):
    marks = float(input("Enter marks: "))
    total += marks

average = total / n

print("Total Marks:", total)
print("Average:", average)
print("Grade:", calculate_grade(average))