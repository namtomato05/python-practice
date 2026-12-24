
# <3.1> ----------
print(100 > 200) #(1)
print(100 >= 200)
print(100 <200)
print(100 <=200)
print(100 ==200) #(5)
print(100 != 200)
print(200 == 200)
print(200 != 200)
print(True or True)
print(True or False) #(10)
print(True and False)
print(True and True)
print(True or True and False)
print(True and True or False)
print('Morning' < 'morning') #(15)
print('A' > 'B')

# <3.2> ----------
name = input('이름을 입력하시오 : ')
height = int(input('키를 입력하시오(단위 cm) : '))
if height >= 140:
    print(name, '님은 놀이기구를 탈 수 있습니다.')
else:
    print(name, '님은 놀이기구를 탈 수 없습니다.')

# <3.3> ----------
age = int(input('나이를 입력하시오 : '))
height = int(input('키를 입력하시오(단위 cm) : '))
if (age >= 19 and height >= 150):
    print('입장할 수 있습니다.')
else:
    print('입장할 수 없습니다.')

# <3.4> ----------
age = int(input('나이를 입력하시오 : '))
if age >= 20:
    print('Adult')
elif age >= 10:
    print('Youth')
else:
    print('Kid')

# <3.5> ----------
num1, num2 = input('두 정수를 입력하시오 : ').split()
num1, num2 = int(num1), int(num2)
if num1 < num2:
    print(num1, num2)
else:
    print(num2, num1)

# <3.6> ----------
num1, num2, num3 = input('세 정수를 입력하시오 : ').split()
num1, num2, num3 = int(num1), int(num2), int(num3)
if num1 < num2 :
    if num2 < num3:
        print(num1, num2, num3)
    elif num1 < num3:
        print(num1, num3, num2)
    else:
        print(num3, num1, num2)
else:
    if num1 < num3:
        print(num2, num1, num3)
    elif num2 < num3:
        print(num2, num3, num1)
    else:
        print(num3, num2, num1)

# <3.7> ----------
game_score = int(input('게임점수를 입력하시오 : '))
if game_score >=1000:
    print('고수입니다.')
else:
    print('입문자입니다.')

# <3.8> ----------
x, y = input('점의 좌표 x, y를 입력하시오 : ').split()
x, y = int(x), int(y)
if x > 0 :
    if y > 0:
        print('1사분면에 있음')
    else:
        print('4사분면에 있음')
else:
    if y > 0:
        print('2사분면에 있음')
    else:
        print('3사분면에 있음')

# <3.9> ----------
n = int(input('정수를 입력하시오 : '))
if n % 2 != 0:
    print(f'{n}는(은) 2(으)로 나누어지지 않습니다.')
else:
    print(f'{n}는(은) 2(으)로 나누어집니다.')
    
if n % 3 != 0:
    print(f'{n}는(은) 3(으)로 나누어지지 않습니다.')
else:
    print(f'{n}는(은) 3(으)로 나누어집니다.')

if n % 2 == 0 and n % 3 == 0:
    print(f'{n}는(은) 2와(과) 3 모두에게 동시에 나누어집니다.')
else:
    print(f'{n}는(은) 2와(과) 3 모두에 대해 동시에 나누어지지는 않습니다.')

# <3.10> ----------
a, b = input('두 정수를 입력하시오 : ').split()
a, b = int(a), int(b)
if a % b == 0:
    print(f'{a}는(은) {b}의 배수입니다.')
else:
    print(f'{a}는(은) {b}의 배수가 아닙니다.')

# <3.11> ----------
a, b, c = input('세 복권번호를 입력하시오 : ').split()
a, b, c = int(a), int(b), int(c)

count = 0

if a == 2 or a == 3 or a == 9:
    count += 1
if b == 2 or b == 3 or b == 9:
    count += 1
if c == 2 or c == 3 or c == 9:
    count += 1

if count == 3:
    print('상금 1억 원')
elif count == 2:
    print('상금 1천만 원')
elif count == 1:
    print('상금 1만 원')
else:
    print('다음 기회에...')

# <3.12> ----------
x, y = input('점의 좌표 x, y를 입력하시오 : ').split()
x, y = int(x), int(y)

r = ((x**2 + y**2)**0.5)

if r <= 5:
    print('원의 내부에 있음')
else:
    print('원의 외부에 있음')

# <3.13> ----------
x, y = input('점의 좌표 x, y를 입력하시오 : ').split()
x, y = int(x), int(y)

r = (((x-3)**2 + (y-4)**2)**0.5)

if r <= 10:
    print('원의 내부에 있음')
else:
    print('원의 외부에 있음')

# <3.14> ----------
ch = input('알파벳을 입력하시오 : ')
if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u':
    print(ch, '(은)는 모음입니다.')
else:
    print(ch, '(은)는 자음입니다.')















