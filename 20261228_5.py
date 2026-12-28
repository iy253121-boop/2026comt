#정수입력
a = int(input("정수를 입력하시오: "))
#b가 1부터 a까지 1씩 커지면서 아래 코드 반복, (시작, 끝, 간격)
for b in range(1, a + 1, 1):
    c = b % 2
    if c == 1:
        print(b)
