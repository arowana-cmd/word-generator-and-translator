import random

# A small multilingual dictionary
words = [
    {"word": "ciao", "lang": "Italian", "translation": "hi"},
    {"word": "hola", "lang": "Spanish", "translation": "hello"},
    {"word": "bonjour", "lang": "French", "translation": "good morning"},
    {"word": "hallo", "lang": "German", "translation": "hello"},
    {"word": "salut", "lang": "Romanian", "translation": "hi"},
    {"word": "namaste", "lang": "Hindi", "translation": "greetings"},
    {"word": "konnichiwa", "lang": "Japanese", "translation": "hello"},
    {"word": "annyeong", "lang": "Korean", "translation": "hi"},
    {"word": "olá", "lang": "Portuguese", "translation": "hello"},
    {"word": "zdravstvuyte", "lang": "Russian", "translation": "hello"},
]

# Pick a random word from the list
choice = random.choice(words)

# Print the result
print(f"{choice['word']} in {choice['lang']} means {choice['translation']} in English.")
