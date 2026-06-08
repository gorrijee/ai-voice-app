import pyttsx3

engine = pyttsx3.init()

text = input("Enter text: ")

engine.save_to_file(text, "output.mp3")
engine.runAndWait()

print("Audio saved as output.mp3")