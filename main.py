import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from openai import OpenAI


recogniser = sr.Recognizer()
engine = pyttsx3.init()
newsap = "YOUR_API_KEY"

def speak(text):
    engine.say(text)
    engine.runAndWait()

def aiProcess(command):
    client = OpenAI(api_key = "YOUR_API_KEY",)

    completion = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role":"system","content":"You are a virtual assistant, skilled in general task like Alexa and Google Cloud."},
        {"role":"user","content":command}
    ]
    )

    return completion.choices[0].message


def processCommand(c):
    if 'open google' in c.lower():
        webbrowser.open("https://google.com")

    elif 'open facebook' in c.lower():
        webbrowser.open("https://facebook.com")

    elif 'open youtube' in c.lower():
        webbrowser.open("https://youtube.com")

    elif c.lower().startswith("open"):
        site = c.lower().split(" ")[1]
        webbrowser.open(f"https://{site}.com") 

    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)

    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsap}")
        if r.status_code == 200 :
            data = r.json()
            articles = data.get('articles',[])

            for article in articles:
                speak(article['title'])
    else:
        output=aiProcess(c)
        speak(output)


if __name__ == "__main__":
    speak("....Getting Denver sequence ready...")
    
    while True:
        r=sr.Recognizer()
        
        # recognize speech using Google

        print("Recognizing....")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source,timeout=2,phrase_time_limit=1)
            word = r.recognize_google(audio)
            
            if(word.lower() == "denver"):
                speak("Ya")

                with sr.Microphone() as source:
                    print("Denver Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    processCommand(command)



        except Exception as e:
            print("Error; {0}".format(e))
