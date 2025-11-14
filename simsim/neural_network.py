import math

x1=0.8
x2=-0.2
x3=0.5

w1=[0.3,-0.4]
w2=[-0.6, 0.1]
w3=[0.2, 0.7]
o1=[0.5, -0.3]

b=[0.1,-0.2,0.4]

def hidden_layer(x1, x2, x3):
    h1 = x1*w1[0] + x2*w2[0] + x3*w3[0] + b[0]
    h2 = x1*w1[1] + x2*w2[1] + x3*w3[1] + b[1]
    return h1, h2

def output_layer(h1, h2):
    result = h1*o1[0] + h2*o1[1] + b[2]
    return result

def Relu(h1, h2):
    h1=max(0,h1)
    h2=max(0,h2)
    return h1, h2

def sigmoid(result):
    return 1 / (1+math.exp(-result))

h1, h2 = hidden_layer(x1, x2, x3)
h1, h2= Relu(h1,h2)
result = output_layer(h1, h2)
result = sigmoid(result)
print(f"{result*100:.2f}%")

