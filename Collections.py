def getLetterGrade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"

studentName = input("Enter Student Name: ")

grade1 = float(input("Enter Grade: "))
grade2 = float(input("Enter Grade: "))
grade3 = float(input("Enter Grade: "))
grade4 = float(input("Enter Grade: "))
grade5 = float(input("Enter Grade: "))

average = (grade1 + grade2 + grade3 + grade4 + grade5) / 5

letterGrade = getLetterGrade(average)

print()
print(studentName)
print("average:", round(average, 1))
print("letterGrade:", letterGrade)
