import re,random
from colorama import Fore,init
init(autoreset=True)
destination={"beaches":["Bali","Maldives","Phuket"],
             "mountains":["SwissAlps","Himalyas","Rocky mountains"],
             "cities":["Tokyo","Paris","New york"]}
jokes=["Why don't programmers like nature? Too many     bugs!",
       "Why do computer go to doctor?Beacause it had a virus",
      "why do travelers always feel warm? Beacause of all hot spots!"]
def normalize_input(text):
    return re.sub(r"\s+"," ",text.strip().lower())
def recommend():
    print(Fore.CYAN + "TravelBot:Beaches,mountains, or cities")
    preference=input(Fore.YELLOW + "You:")
    preference=normalize_input(preference)

    if preference in destination:
        suggestion=random.choice(destination[preference])
        print(Fore.GREEN + "TravelBot:How about {suggestion}?")
        print(Fore.GREEN + "TravelBot:Do you like it(yes/no)?")
        answer=input(Fore.YELLOW + "You:").lower()

        if answer=="yes":
            print(Fore.GREEN + f"TravelBot:Awesome!Enjoy{suggestion}!")
        elif answer=="no":
            print(Fore.RED + f"TravelBot:Let try another one.") 
            recommend()
        else:
            print(Fore.RED + "TravelBot:Iwil suggest another one")
            recommend()
            
    else:
        print(Fore.RED + f"TravelBot:Sorry i dont have that destination. ")
        recommend()
def packing_tips():
    print(Fore.CYAN + "TravelBot:Where to?")
    location=normalize_input(input(Fore.YELLOW + "You:"))
    print(Fore.CYAN + "TravelBot:how many days?")
    days=input(Fore.YELLOW + "You:")
    print(Fore.GREEN + f"TravelBot:Packing tips for{days}in{location}:")
    print(Fore.GREEN + "-Pack versatile clothes.")
    print(Fore.GREEN + "-Bring chargers.")
    print(Fore.GREEN + "-Check weather forecast.")
def tell_joke():
    print(Fore.YELLOW + f"TravelBot: {random.choice(jokes)}")
def show_help():
    print(Fore.MAGENTA + "\nI can.")
    print(Fore.GREEN + "-Suggest travel spots(say'recommendation')")
    print(Fore.GREEN + "Offer packing tips(say'packing')")
    print(Fore.GREEN + "Tell joke(say'joke')")
    (Fore.CYAN + "Type 'exit' or 'bye' to end.\n ")
def chat():
    print(Fore.CYAN + "Hello! Iam TravelBot")
    name=input(Fore.YELLOW + "Your name? ")
    print(Fore.GREEN + f"Nice to meet you,{name}")
    show_help()

    while True:
        user_input=input(Fore.YELLOW + f"{name}:")
        user_input=normalize_input(user_input)

        if "recommend" in user_input or "suggest" in user_input:
            recommend()
        elif "pack" in user_input or "packing" in user_input:
           packing_tips()
        elif "joke" in user_input or "funny" in user_input:
            tell_joke()
        elif "help" in user_input :
            show_help()
        elif "exit" in user_input or "bye" in user_input:
            print(Fore.CYAN + "TravelBot:Safe travel!Godbye")
            break
        else:
            print(Fore.RED + "TravelBot:Could you rephrase")
if __name__=="__main__":
    chat()        