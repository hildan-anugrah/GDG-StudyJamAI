import random
import math

# X = Durasi Waktu Mining (Menit)
# Y = Diamond Didapat di level Y - 50

dataset = [
    (12, 5), (15, 10), (18, 8), (20, 10), (25, 9), (27, 14), (28, 15), (30, 15),
    (32, 18), (35, 15), (36, 21), (38, 20), (40, 24), (44, 25), (46, 28), (50, 31)
]

print("Time (X) | Diamond (Y)")
for x, y in dataset:
    print(f"{x} | {y}")
    
random.shuffle(dataset)

# Train Test Split
split_ratio = 0.7
split_index = int(len(dataset) * split_ratio)

train_data = dataset[:split_index]
test_data = dataset[split_index:]

# y = mx + b
# m = slope
# b = intercept

m = b = random.random()

def LinReg_Predict(x):
    return m * x + b

# Loss Function = MSE
# L = MSE = 1/n Sigma (y - y_pred)^2

def LossMSE(train_data):
    sigma = 0
    for x, y in train_data:
        sigma += (y- LinReg_Predict(x))**2
        
    return sigma / len(train_data)

learningRate = lr = 0.00001

def gradient_descent():
    global m, b
    
    dm = 0
    db = 0
    n = len(train_data)
    
    for x, y in train_data:
        dm += (y - LinReg_Predict(x)) * x
        db += (y - LinReg_Predict(x))
        
    dm = - (2 / n) * dm
    db = - (2 / n) * db
    
    m -= lr * dm
    b -= lr * db
    
for epoch in range(10000):
    gradient_descent()
    train_loss = LossMSE(train_data)
    test_loss = LossMSE(test_data)
    
    if epoch % 1000 == 0:
        print(f"Epoch: {epoch} | Train Loss: {train_loss:.4f} | Test Loss: {test_loss:.4f}") 

print(f"m = {m}")
print(f"b = {b}")

print("Testing...")

print(int(LinReg_Predict(60)))
print(int(LinReg_Predict(120)))
print(int(LinReg_Predict(10)))