import threading ,time,tkinter as tk,warnings
import numpy as np
from PIL import Image,ImageDraw
from sklearn.model_selection import train_test_split  
from sklearn.neural_network import MLPClassifier  
DATA_FILE="doodle_15.npz"
DOODLES_PER_KIND=2400
NEURONS=256
ROUNDS=20
USE_BAD_DATA=False
warnings.filterwarnings("ignore")
data=np.load(DATA_FILE)
pictures,labels=data["pictures"],data["labels"]
kinds=sorted(set(labels))
print(f"DOODLE 0 ({labels[0]}) is 28 x 28 numbers")
print("\n".join("".join("a" if n > 128 else"," for n in row ) for row in pictures[0] ))
window=tk.Tk()
window.title=("Doodle guesser")
window.geometry=("1280x720")
window.resizable=(False,False)
