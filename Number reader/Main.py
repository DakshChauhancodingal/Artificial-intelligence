
import warnings
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
warnings.filterwarnings("ignore")

digits = load_digits()    
pictures, labels = digits.images, digits.target
print(f"Loaded {len(pictures)} handwritten digits")

print("\nPART 1: Digit 0")

print("\nPART 2: Ready")

print("\nPART 3: Train and test")

print("\nPART 4: More data")
for amount in (20, 100, 1437):
   
    pass
