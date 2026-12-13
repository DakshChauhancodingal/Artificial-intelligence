import colorama
from colorama import Fore,Style
from textblob import TextBlob
POSITIVE,NEGATIVE=0.25,-0.25
LOOKS={"Positive":(Fore.GREEN,"😀"),"Negative":(Fore.RED,"😢"),"Neutral":(Fore.YELLOW,"😄")}
colorama.init()
print(f"{Fore.CYAN} Welcome to sentiment spy!{Style.RESET_ALL}")
user_name=input(f"{Fore.CYAN} Welcome to sentinent spy!{Style.RESET_ALL}").strip() or "Mystery Agent"
history=[]
print(f"\n{Fore.CYAN}Hello,AGENT{user_name}!")
print("I will analyse your sentence with TextBlob and show your Sentiment.")
print(f"positive means a score above {POSITIVE},Negative means a score below{NEGATIVE}.")
print(f"Type {Fore.YELLOW}'reset'{Fore.YELLOW}'history'{Fore.CYAN}, or {Fore.YELLOW}'exit'{Fore.CYAN}to quit.{Style.RESET_ALL}\n")
def analyse(text):
    blob=TextBlob(text)
    polarity=blob.sentiment.polarity
    if polarity > POSITIVE:
        sentiment_type="Positive"
    elif polarity < NEGATIVE:
        sentiment_type="Negative"
    else:
        sentiment_type="Neutral"
    
    clues=[f"{' '.join(words)} {score:+.2f}" for words,score,_,_ in blob.sentiment_assessments.assessments]
    return polarity,sentiment_type,clues
while True:
    user_input=input(f"{Fore.GREEN}>> {Style.RESET_ALL}").strip()
    command=user_input.lower()
    if not user_input:
        print(f"{Fore.RED}Please enter some text or a valid command.{Style.RESET_ALL}")
    elif command=="exit":
       print(f"{Fore.BLUE}Existing Sentiment Spy.Farewell,Agent{user_name}{Style.RESET_ALL}")
       break
    elif command=="reset":
        history.clear()
        print(f"{Fore.CYAN}All conservation history cleared!{Style.RESET_ALL}")
    elif command=="history":
        print(f"{Fore.CYAN}Conservation history:{Style.RESET_ALL}"if history else f"{Fore.YELLOW}No conservation history yet.{Style.RESET_ALL}")
        for number,(text,polarity,sentiment_type) in enumerate(history,start=1):
            color,emoji=LOOKS[sentiment_type]
            
            print(f"{number}.{color}{emoji} {text} (Polarity: {polarity:.2f}, {sentiment_type}){Style.RESET_ALL}")
    else:
        polarity,sentiment_type,clues=analyse(user_input)
        history.append((user_input,polarity,sentiment_type))
        color,emoji=LOOKS[sentiment_type]
        print(f"{color}{emoji} {sentiment_type} sentiment detected! (Polarity:{polarity:.2f}){Style.RESET_ALL}")
        print(f"Clues:{','.join(clues) or 'no words it knows'}")
