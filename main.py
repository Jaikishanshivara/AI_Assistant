import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import os
from openai import OpenAI

#pip install pocketsphinx

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def aiprocess(command):
    client = OpenAI(api_key = os.getenv("OPEN_API_KEY"))
    completion = client.chat.completions.create(
    model = "gpt-3.5-turbo",
    messages = [
        {"role":"system","content":"you are a virtual assistant,skilled in explaining concepts and tasks like alexa and google cloud."},
        {"role":"user","content":command}
            ]
)

    return completion.choices[0].message.content

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif "open github" in c.lower():
        webbrowser.open("https://github.com")
    elif c.lower().startswith("play"):
        songs = c.lower().split(" ")[1]
        link = musicLibrary.music[songs]
        webbrowser.open(link)

    else:
        #let OpenAI handels the request
        output = aiprocess(c)
        speak(output)


if __name__ == "__main__":
    speak("Initializing Zara....")
    while True:
        try:
            r = sr.Recognizer()

            print("recognizing....")
    #recognize speech using google
            with sr.Microphone() as source:
                print("listening..")
                audio = r.listen(source,timeout=10,phrase_time_limit=10)
            word = r.recognize_google(audio)
            if(word.lower() == "zara"):
                speak("Yes Boss")
                #listen for the command
                with sr.Microphone() as source:
                    print("zara active..")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                processCommand(command)

            
        except Exception as e:
            print("error:(0)".format(e))   
