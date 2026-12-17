import math
import random
x = random.uniform(-1.5,1.8)
match x:
    case x if x < 0:
        y = 1+(3+x)/(1+x**2)
    case x if 0 <= x <= 1:
        y = (1+(1-x)**2)**(1/2)
    case _:
        y = (1+x)/(1+(math.cos(x))**2)
print('Уравнение равно', y, 'при x равном', x)