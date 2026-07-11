
def sumar(a, b):
  return a + b

def dif(a, b):
  return a - b

def multiply(a, b):
  return a * b

def division(a, b):
  return a / b

def square(a):
  return a * a

def factorial(a):
  for i in range(1, a):
    a *= i
  return a

def pow(a, b):
  potencia = 1
  for i in range(0, b):
    potencia = a * potencia 
  return potencia
  