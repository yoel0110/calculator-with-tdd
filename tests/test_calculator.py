from src import calculator as calc 

def test_sum():
  suma = calc.sumar(3, 2)
  assert suma == 5

def test_rest():
  dif = calc.dif(5, 2)
  assert dif == 3

def test_multiply():
  multi = calc.multiply(4, 5)
  assert multi == 20

def test_division():
  div = calc.division(10, 2)
  assert div == 5 

def test_cuadrado():
  square = calc.square(2)
  assert square == 4

def test_factorial():
  fact = calc.factorial(5)
  assert fact == 120

def test_pow():
  pow = calc.pow(3, 3)
  assert pow == 27

