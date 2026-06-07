
from datetime import datetime
import random

print("Welcome to DecodeBot")

name = input("Enter your name: ")

facts = [
    "Honey never spoils.",
    "Octopuses have three hearts.",
    "Bananas are berries.",
    "The Eiffel Tower gets taller in summer.",
    "A day on Venus is longer than a year on Venus."
]

print("Hello", name)

while True:

    user = input("You: ").lower()

    if user == "hi" or user == "hello":
        print("Bot: Hello", name)

    elif user == "how are you":
        print("Bot: I am fine. Thank you for asking.")

    elif user == "my name":
        print("Bot: Your name is", name)

    elif user == "your name":
        print("Bot: My name is DecodeBot.")

    elif user == "college":
        print("Bot: You study at Apeejay Stya University.")

    elif user == "hometown":
        print("Bot: Your hometown is Varanasi.")

    elif user == "time":
        print("Bot:", datetime.now().strftime("%H:%M:%S"))

    elif user == "date":
        print("Bot:", datetime.now().strftime("%d-%m-%Y"))

    elif user == "day":
        print("Bot:", datetime.now().strftime("%A"))

    elif user == "fun fact":
        print("Bot:", random.choice(facts))

    elif user == "what is ai":
        print("Bot: AI stands for Artificial Intelligence.")

    elif user == "who created you":
        print("Bot: I was created by Rudra Kumar Pandey.")

    elif user == "help":
        print("Try these commands:")
        print("hi")
        print("how are you")
        print("my name")
        print("your name")
        print("college")
        print("hometown")
        print("time")
        print("date")
        print("day")
        print("fun fact")
        print("what is ai")
        print("who created you")
        print("exit")

    elif user == "exit":
        print("Bot: Goodbye", name)
        break

    else:
        print("Bot: Sorry, I don't understand.")
