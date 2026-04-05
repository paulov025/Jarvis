import pyttsx3
import datetime
import webbrowser

engine = pyttsx3.init()

def falar(texto):
    print(texto)
    engine.say(texto)
    engine.runAndWait()

def hora_atual():
    return datetime.datatime.now().strftme("%h:%M")

def pesquisar():
    webbrowser.open("https://www.google.com")
    
def tocar(musica):
    webbrowser.open(f"https://www.youtube.com/results?search_query={musica}")    