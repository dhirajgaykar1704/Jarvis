import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests 
from openai import OpenAI

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "2b37efb024e84b588f081b310f5b818a"

def speak(text):
    engine.say(text)
    engine.runAndWait()

def aiProcess(command):
    client = OpenAI(
        base_url="https://api.aimlapi.com/v1",  # Ensure this is the correct API base
        api_key="04b1b3afdeff474299de9d0a77296342"  # Use a secure method for storing API keys in production
    )

    completion = client.chat.completions.create(
        model="gpt-4o",  # Updated to GPT-4o as per documentation
        messages=[
            {"role": "system", "content": "You are a virtual assistant named Jarvis, skilled in general tasks like Alexa and Google Assistant."},
            {"role": "user", "content": command}
        ]
    )

    # Return the response instead of just printing it
    return completion.choices[0].message.content

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")

    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")  
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com") 
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)

    elif "news" in c.lower():
        r = requests.get("https://newsapi.org/v2/top-headlines?country=in&apiKey= {newsapi}")
        if r.status_code == 200:
        #parse the JSON response
            data = r.json()
            
            #Extract the articles
            articles = data.get('articles', [])

            #print the headlines
            for article in articles:
                speak(article['title'])

    else:
        # Let OpenAI handle the requests
        output = aiProcess(c)
        speak(output)
    


if __name__ == "__main__":
    speak("Initializing Jarvis....")
    while True:
        #Listen for the wake word "Jarvis"
        #Obtain audio from the microphon

        r = sr.Recognizer()
        
        print("Recognizing....")
        try:
            with sr.Microphone() as source:
                print("Listening....")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)
            if (word.lower() == "jarvis"):
                speak("Ya")
                #Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active....")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)
        
        except Exception as e:
            print("Error; {0}".format(e))

