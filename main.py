
print("===== STUDENT GRADE CALCULATOR =====")

name = input("Enter Student Name: ")

subjects = ["Tamil", "English", "Maths",
            "Science", "Computer"]

marks = []

for subject in subjects:
    while True:
        try:
            mark = int(input("Enter " + subject + " Mark: "))

            if 0 <= mark <= 100:
                marks.append(mark)
                break
            else:
                print("Enter marks between 0 and 100.")

        except ValueError:
            print("Please enter numbers only.")

total = sum(marks)
average = total / len(subjects)

print("\n===== STUDENT RESULT =====")
print("Student Name:", name)

for i in range(len(subjects)):
    print(subjects[i], ":", marks[i])

    if marks[i] >= 90:
        print("Grade: A")
    elif marks[i] >= 75:
        print("Grade: B")
    elif marks[i] >= 60:
        print("Grade: C")
    elif marks[i] >= 50:
        print("Grade: D")
    else:
        print("Grade: F")

print("Total Marks:", total)
print("Average:", average)

if all(mark >= 35 for mark in marks):
    print("Final Result: PASS")
else:
    print("Final Result: FAIL")

print("============================")
