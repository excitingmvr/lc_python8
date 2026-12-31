
s = "  Hello Python  "

print(s.strip()) # 양쪽 공백 제거
print(s.strip().upper()) # 대문자로
print(s.strip().lower()) # 소문자로
print("a,b,c".split(",")) # 나누기 -> list
print("-".join(["a", "b", "c"])) # 합치기
print("banana".replace("a", "o")) # 바꾸기
print("banana".count("a")) # 개수
print("banana".find("n")) # 처음 나오는 위치 (없으면 -1)
print("robot.py".endswith(".py")) # 끝나는 글자 확인


hour, minute = "09:30".split(":")
print(hour) # 09
print(minute) # 30

