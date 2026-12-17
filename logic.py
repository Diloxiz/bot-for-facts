import pyttsx3
import requests

def facts():
    link='https://uselessfacts.jsph.pl/api/v2/facts/random'
    result=requests.get(link)
    if result.status_code==200:
        text=result.json()
        return text['text']
    else:
        return 'Ошибка:Ответ не был получен'

    
def tFacts(text):
    
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    
tFacts(facts()) 