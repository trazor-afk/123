#первое задание
text = '25'
number = int(text)
print((number) * 2)
#второе задание
a = '10'
b = 5
print(a + str(b)) #сложится как строки и получится 105
print(int(a) + b) #сложится как обычный пример и получится 15
#задание третье
a = input("введите первое число: ")
b = input("введите второе число: ")
print("сумма: ", float(a) + float(b))
#четвертое задание
x = 10
y = 3.14
z = 'Python'
print(type(x))
print(type(y))
print(type(z))
price = '199.0'
print("цена уменьшена на 10% и составляет:", float(price) * 0.9)

print(type(x))

if type(z) == str:
    print('z это str')
