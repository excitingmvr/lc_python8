# 산술연산자
a = 5
b = 2

c = a / b
d = a // b
e = a % b
f = a ** b

# print(c) # 2.5
# print(d) # 2
# print(e) # 1
# print(f) # 25

 

# 대입연산자
# x = 10
# x += 5
# # x = x + 5
# print(x) # 15


# 비교연산자
y = 5
print(y > 3) # True
print(y < 3) # False
print(y == 5) # True


# 논리연산자
age = 20
student = True
print(age >= 19 and student) # True
print(age < 19 or student) # True
print(not student) # False


# 멤버십연산자
fruits = ["apple", "banana"]
print("apple" in fruits) # True
print("grape" not in fruits) # True


# 식별연산자
a = [1, 2]
b = a
c = [1, 2]
print(a == c) # True : 내용이 같은가
print(a is c) # False : 주소가 같은가
print(a is b) # True