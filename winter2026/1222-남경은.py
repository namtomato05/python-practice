'''
print('hello')
print('오늘의 걸음 수', 8000, '걸음') #문자열과 숫자는 쉼표구분
print('hi ' * 10) #문자열 반복

print('나의 이름은 :', '남경은')
print('나의 나이는 :', 22)
print('나의 키는 :', 165, 'cm 입니다.')
print('10+20 =', 10 + 20, '10*20 =', 10*20)

# <코드 2-4>
radius = float(input('반지름을 입력하세요 ')) #실수형으로 받는
print('원의 반지름', radius)
print('원의 면적', 3.14*radius*radius)
print('원의 둘레', 2.0*3.14*radius)

# <LAB 2-3>
width = int(input('너비를 입력'))
height = int(input('높이를 입력'))
ractangle_area = width * height
print('너비', width, '높이', height ,'인 사각형의 면적: ', ractangle_area)
print(f'너비 {width} 높이 {height}인 사각형의 면적: {ractangle_area}')


print(2+4)
print(4.0-0.1)
print(20*30)
print(11/2)
print(11%2)
print(4**2)
print(4**0.5) #거듭제곱


# <LAB 2-7>
print(123*456)
print(1357+2468)
print(5**4)
print(20/4)
print(20//4)
print(20%5)


num = 100
print(type(num))

pi = 3.141592
print(type(pi))

message = "I love python"
print(type(message)) #객체가 어떤 자료형인지 type()


print(str(100))
print(str(123.5))
x = ['A', 'B', 'C']
print(str(x)) #['A', 'B', 'C']
x = ["A", "B", "C"]
print(str(x)) #['A', 'B', 'C']


print("친구가 \"미미가 좋아!\"라고 말했다.") #\
print('banana\tapple\torange') #\t
print('banana\napple\norange') #\n


print(14/5)
print(14//5)
print(14%5)
print(14.2//5.3) #나눈 몫
print(14.2%5.3) #나눈 나머지


c1 = 2+3j
print(c1.real) #실수부 출력
print(c1.imag) #허수부 출력

#complex()함수
c2 = complex(2.3)
print(f'{c1}{c2}, 실수부{c1.real} 허수부{c2.imag}')

c2=5+6j
c=c1+c2
print(c)


c1 = 2+3j
c2 = c1.conjugate() #c1의 켤래 복소수 (2-3j)
print(c2)
print(abs(c1)) #복소평면의 원점에서 복소수 c1까지의 거리 3.605551275463989
c3 = c1 * c2 #복소수의 곱
print(c3)
print(abs(c1)*abs(c1)) #복소수의 절대값들의 곱


a = 8 + 2j
b = 4 + 3j
print(a+b)
print(a-b)
print(a*b)
print(a/b)

# <할당 연산자>
num = 200
num += 100 #num = num+100
print(num)
num-=100
print(num)
num *= 20
print(num)
num /= 2
print(num)


# LAB 2-9
a = 1024
print(a >> 1) #512
print(a >> 2) #256

a = 1
print(a<<1) #2
'''

# LAB 2-10
name = input('이름을 입력하세요: ')
print(name, '님이 입장하셨습니다.')
m= int(input('숫자 m을 입력하세요 : '))
n= int(input('숫자 n을 입력하세요 : '))
print('m + n =', m+n)
print('m - n =', m-n)










