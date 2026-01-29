def soma (a, b):
    return a + b

def sub (a, b):
    return a - b

def mult (a, b):
    return a * b

def div (a, b):
    return a / b


num1 = float(input('digite o numero 1:'))
num2 = float(input("digite o numero 2:"))

print("Soma: ", soma(num1, num2))
print("subtração: ", sub(num1, num2))
print("Multiplicação: ", mult(num1, num2))
print("Divião: ", div(num1, num2))