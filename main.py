import colorama
from colorama import Fore, Style
from textblob import TextBlob


colorama.init()

print(f"{Fore.CYAN} 🐍 Welcome to Sentiment Spy! 🐍{Style.RESET_ALL}")

name = input(F"{Fore.BLUE}What is your name?")

print(f"{Fore.YELLOW}, Hi {name}........")
History=[]
while True:

    sentence = input(f"{Fore.RED} Give Me Something....")

    if sentence.strip() == "exit":
        print(f"\n{Fore.BLUE} Exiting Sentiment Spy. Farewell, Agent {name}! 😊")
        break
    elif sentence.strip() == "history":
        print(f"{Fore.CYAN} printing your chat history...")
        for i in History:
            print(f"{Fore.LIGHTMAGENTA_EX} {i}" )

    Blob = TextBlob(sentence)
    Sentiment = Blob.sentiment
    Polarity = Sentiment.polarity

    if Polarity > 0:
        sentiment_type= "POSTIVE"
        print(f"{Fore.GREEN} Positive sentiment detected 😊🥹")

    if Polarity < 0:
        sentiment_type= "NEGATIVE"
        print(f"{Fore.RED} Negative sentiment detected 😞 ")

    History.append([sentence,Polarity,sentiment_type])