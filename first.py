
from openai import OpenAI
import win32com.client as wincl
import speech_recognition as sr

r = sr.Recognizer()



client = OpenAI(
    # using gemini because it provide free api key 
    api_key="YOUR-GEMINI-API-KEY",  
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

speaker = wincl.Dispatch("SAPI.SpVoice")
messages=[
            {
                "role": "system",
                "content": "You are a helpful assitant ,Answer in short and clearly."
            }
        ]



print("Say 'exit' to quit \n")

with sr.Microphone() as source:
    r.adjust_for_ambient_noise(source)
    print("Voice assistant ready! Say 'exit' to stop.\n")

    while True :
        audio = r.listen(source)
        try:
            txt = r.recognize_google(audio)
            print("You:", txt)


        except:
            print("Didn't catch that, try again.")

        inp = txt

        if inp.lower() in ("exit", "quit", "q") :
            print("Bye !")
            speaker.Speak("Bye")
            break

        messages.append({"role": "user", "content": inp})

        response = client.chat.completions.create(
            model="gemini-2.5-flash",
            messages=messages
        )

        text = response.choices[0].message.content
        print("Bot : ",text)

        speaker.Speak(text) 
        messages.append({"role": "assistant", "content": text})