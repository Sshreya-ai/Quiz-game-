score = 0

print("Python Quiz")

q1 = input("1. Python is a programming language? (yes/no): ")
if q1.lower() == "yes":
    score += 1

q2 = input("2. 5 + 3 = 8 ? (yes/no): ")
if q2.lower() == "yes":
    score += 1

q3 = input("3. Python supports OOP? (yes/no): ")
if q3.lower() == "yes":
    score += 1

print("Your Score:", score)
