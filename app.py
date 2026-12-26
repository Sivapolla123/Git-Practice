name = input("Enter your name: ")
score = int(input("Enter your test score (0-100): "))

if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
else:
    grade = "C"

print(f"Hello {name}, your grade is {grade}.")
