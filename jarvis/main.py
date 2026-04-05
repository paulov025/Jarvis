import serial
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import time
import os
from openai import OpenAI 
from flask import Flask, request, jsonify, send_from_directory


app = Flask(__name__)

client = OpenAI(api_key=os.getenv("API_KEY"))

def perguntar_ia(pergunta):
    resposta = client.chat.completions.create(
        model = "gpt-4o-mini",
        messages = [
            {"role": "system", "content": "Você é um assistente pessoal chamado Jarvis, que ajuda o usuário a controlar dispositivos, responder perguntas e realizar tarefas. Seja educado, útil e eficiente."},
            {"role": "user", "content": pergunta}
        ]
    )
    return resposta.choices[0].message.content.strip() 

#voz
r = sr.Recognizer()

#fala
engine = pyttsx3.init()

def falar(texto):
    print(texto)
    engine.say(texto)
    engine.runAndWait()
def ouvir():
    with sr.Microphone() as source:
        print("Ouvindo...")
        audio = r.listen(source)
    try:
        comando = r.recognize_google(audio, language="pt-BR").lower()
        print(f"Você disse: {comando}")
        return comando
       
    except:
        return ""
   
#arduino
arduino = serial.Serial('COM14', 9600)
time.sleep(2)

falar("Jarvis iniciando, senhor")

while True:
    comando = ouvir()
    
    if "sair" in comando:
        falar("Encerrando, senhor")
        break
    elif "jarvis" in comando:
        falar("Sim, senhor? O que deseja?")
        comando = ouvir()
    elif "desligar" in comando:
        falar("Desligando a luz , senhor ")
        arduino.write(b'0')   
    elif "ligar" in comando:
        falar("Ligando a luz, senhor")
        arduino.write(b'1')
    elif "hora" in comando:
        hora = datetime.datetime.now().strftime("%H:%M")
        falar(f"São {hora}, senhor")
    elif "pesquisar" in comando:
        falar("O que deseja pesquisar, senhor?")
        termo = ouvir()
        webbrowser.open(f"https://www.google.com/search?q={termo}")
    elif "tocar" in comando:
        falar("Qual música deseja ouvir, senhor?")
        musica = ouvir()
        webbrowser.open(f"https://www.youtube.com/results?search_query={musica}")
    elif "chrome" in comando:
          falar("Abrindo Google Chrome, senhor")
          os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
    elif "opera " in comando:
        falar("Abrindo Opera, senhor")
        os.startfile("C:\\Program Files\\Opera\\Application\\opera.exe")
    elif "vscode" in comando:
        falar("Abrindo Visual Studio Code, senhor")
        os.startfile("C:\\Users\\User\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe")
    elif "calculadora" in comando:
        falar("Abrindo Calculadora, senhor")
        os.startfile("C:\\Windows\\System32\\calc.exe")  
    elif "youtube" in comando:
        falar("Abrindo YouTube, senhor")
        webbrowser.open("https://www.youtube.com") 
    elif "como você está" in comando:
        falar("Estou bem, obrigado por perguntar, senhor")
    elif "seu nome" in comando:
        falar("Meu nome é Jarvis, senhor")
    elif "obrigado" in comando:
        falar("De nada, senhor")                 
    else:
        resposta = perguntar_ia(comando)
        falar(resposta)                    