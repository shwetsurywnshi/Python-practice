# Random Quiz Generator Use the random module to: • Generate a random question number from 1–20. • Select a random question from a list. • Display the selected question.  Appointment Reminder Use the datetime module to: • Accept today's date. • Calculate an appointment date after 15 days. • Display both dates.
import random

# List of questions
questions = [
    "What is Python?",
    "What is a list?",
    "What is a tuple?",
    "What is a dictionary?",
    "What is a set?",
    "What is a loop?",
    "What is a function?",
    "What is a variable?",
    "What is a string?",
    "What is a class?"
]

# Generate random question number from 1 to 20
num = random.randint(1, 20)

# Select a random question from the list
question = random.choice(questions)

# Display question
print("Random Question Number:", num)
print("Selected Question:", question)