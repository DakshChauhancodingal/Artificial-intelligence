
import warnings
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
warnings.filterwarnings("ignore")

digits = load_digits()   
pictures, labels = digits.images, digits.target
print(f"Loaded {len(pictures)} handwritten digits")
print(" Digit 0")
print(" Ready")

print(" Train and test")

print(" More data")
for amount in (20, 100, 1437):
    
    pass
