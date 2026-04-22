print("Hello World")
print("My name is Arooj Javed")
print("I am learning Python")

age = 23
print("I am ", age)
height = 5.2
print("I am ", height, " feet tall")

color = input("What is your favorite color ")
print("thats amazing " + color + " is my favorite color too")

birth_year = input("What year were you born: ")
age = 2025 - int(birth_year)
print("You are ", age, " years old.")

difficulty = input(
    "What is your skill level: easy, medium, or hard? ").lower().strip()

if difficulty == "easy":
    print("Wow, you are off to a great start! Keep it up!")
elif difficulty == "medium":
    print("You are doing great, keep up the good work!")
elif difficulty == "hard":
    print("You've mastered learning python, you are a pro!")
else:
    print("Invalid choice. Please choose easy, medium, or hard.")
