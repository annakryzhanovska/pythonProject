flat_number = 100;

entrance_number = (flat_number - 1) // 20 + 1
print(entrance_number)

floor_number = (flat_number -1) % 20 //4 +1
print(floor_number)


x = 10
y = 20
print(x != y)


if x>0:
    print('Hello')
elif x<0:
    print('not hello')
else: print('ikk')


if x > 0 and y > 0:
    print("x and y are positive")


message = ' HEllo WRLD'
if message:
    print('message is not empty')


num = 11 # if there is 0, we wont see the printed string
if num:
    print('okay num')

big_integer = 2 ** 1000
print(len(str(big_integer)))

try:
    import requests
    print("Библиотека requests установлена и доступна.")
except ImportError:
    print("Библиотека requests НЕ установлена.")
