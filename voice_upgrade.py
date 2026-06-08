import pyttsx3

engine = pyttsx3.init()

voices = engine.getProperty('voices')

# Change voice (0 = male, 1 = female usually)
engine.setProperty('voice', voices[0].id)

# Speed of speech
engine.setProperty('rate', 150)

text = input("Enter text: ")

engine.say(text)
engine.runAndWait()