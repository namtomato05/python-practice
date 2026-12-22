
# <2.1> ----------
print(100,'+',200,'=', 100+200)
print(200,'+',300,'+',400,'=', 200+300+400)

# <2.2> ----------
width = 30
height = 60
print(width)
print(height)

# <2.3> ----------
width = 30
height = 60
area = width*height
print(area)

# <2.4> ----------
width = 40
height = 20
area = int(width*height*0.5)
print(area)

# <2.5> ----------
width = int(input('정사각형의 밑변을 입력하시오 : '))
area = width*width
print(area)

# <2.6> ----------
sum1 = 1+2+3+4+5+6+7+8+9+10
print('1에서 10까지의 합 :', sum1)

# <2.7> ----------
prod1 = 1*2*3*4*5*6*7*8*9*10
print('10! =', prod1)

# <2.8> ----------
# (1)
n = 2
a = 2
print('a', 'n', 'a**n')
while ( a < 7):
    print(a, n, a**n)
    a+=1
    
# (2)
print('\n')
print('a', 'n', 'a**n')
print(2, 2, 2**2)
print(3, 2, 3**2)
print(4, 2, 4**2)
print(5, 2, 5**2)
print(6, 2, 6**2)

# <2.9> ----------
#(1)
celsius = 0
print('섭씨', '\t', '화씨')
while (celsius < 60):
    fahrenheit = (9/5) * celsius +32
    print(celsius, '\t', fahrenheit)
    celsius += 10
print('\n')

#(2)
print('섭씨', '\t', '화씨')
print(0, '\t', (9/5) * 0 + 32)
print(10, '\t', (9/5) * 10 + 32)
print(20, '\t', (9/5) * 20 + 32)
print(30, '\t', (9/5) * 30 + 32)
print(40, '\t', (9/5) * 40 + 32)
print(50, '\t', (9/5) * 50 + 32)

# <2.10> ----------
celsius = int(input('섭씨 온도를 입력하세요 : '))
fahrenheit = (9/5) * celsius +32
print('섭씨', celsius, '도는 화씨', fahrenheit, '도 입니다.')

# <2.11> ----------
fahrenheit = int(input('화씨 온도를 입력하세요 :'))
celsius = (fahrenheit - 32) * (5/9)
print('화씨', fahrenheit, '도는 섭씨', celsius, '도 입니다.')

# <2.12> ----------
radius = 11
pi = 3.141592
circum = 2*pi*radius
area = pi*radius**2
print('원의 반지름 =', radius, '원의 둘레 =', circum, '원의 면적 =', area)

# <2.13> ----------
pi = 3.141592
radius = int(input('원의 반지름을 입력하세요 : '))
circum = 2*pi*radius
area = pi*radius**2
print('원의 둘레 =', circum, '원의 면적 =', area)

# <2.14> ----------
#(1)
a = 2
while (a<11):
    root = a**0.5
    # print(a,'의 제곱근 =', root)
    print(f'{a}의 제곱근 = {root}')
    a+=1
print('\n')

#(2)
print(f'2의 제곱근 = {2**0.5}')
print(f'3의 제곱근 = {3**0.5}')
print(f'4의 제곱근 = {4**0.5}')
print(f'5의 제곱근 = {5**0.5}')
print(f'6의 제곱근 = {6**0.5}')
print(f'7의 제곱근 = {7**0.5}')
print(f'8의 제곱근 = {8**0.5}')
print(f'9의 제곱근 = {9**0.5}')
print(f'10의 제곱근 = {10**0.5}')

# <2.15> ----------
a = int(input('밑변을 입력하세요 : '))
b = int(input('높이를 입력하세요 : '))
c = (a**2 + b**2)**0.5
print('빗변 :', c)

# <2.16> ----------
#(1)
z = 1+2j
print('회전하기 전 :', z)
print('90도 회전한 후 :', 1j*z)
print('\n')

#(2)
print('회전하기 전 :', z)
print('30도 회전한 후 :', (3**0.5/2 + 0.5j)*z)

# <2.17> ----------
print(2<<0, 2<<1, 2<<2, 2<<3, 2<<4, 2<<5, 2<<6, 2<<7, 2<<8, 2<<9)

# <2.18> ----------
n = int(input('정수를 입력하세요 :'))
print('이 수가 짝수인가요?', n%2 == 0)

# <2.19> ----------
n = int(input('정수를 입력하세요 : '))
print('입력된 정수는 0에서 100의 범위 안에 있는 짝수인가요?', 0 <= n <= 100 and n % 2 == 0)

# <2.20> ----------
a = 5
b = 6
print(bin(5), '&', bin(6), '=', bin(a&b))
print(bin(5), '|', bin(6), '=', bin(a|b))
print(bin(5), '^', bin(6), '=', bin(a^b))

# <2.21> ----------
n = int(input('정수를 입력하시오 : '))
print(n, '의 2진수 값 :', bin(n))
print(n, '의 2진수 값에 대한 비트단위 부정값 :', bin(~n))

# <2.22> ----------
a = int(input('정수 a를 입력하시오 : '))
b = int(input('정수 b를 입력하시오 : '))
print('a / b의 몫 :', a//b)
print('a / b의 나머지 :', a%b)

# <2.23> ----------
n = int(input('세 자리 정수를 입력하시오 : '))
print('백의 자리 :', n//100)
print('십의 자리 :', n//10%10)
print('일의 자리 :', n%10)

# <2.24> ----------
n = int(input('세 자리 정수를 입력하시오 : '))
print(n%10)
print(n//10%10)
print(n//100)








