from openai import OpenAI
import win32com.client as wincl


client = OpenAI(
    # using gemini because it provide free api key 
    api_key="Your-Gemini-APi-KEY",  
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

speaker = wincl.Dispatch("SAPI.SpVoice")
messages=[
            {
                "role": "system",
                "content": "You are a helpful assitant ,Answer in short and clearly."
            }
        ]


print("Type 'exit' to quit \n")

while True :
    inp = input("Enter your message !. ")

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