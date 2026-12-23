num = int(input("10진수를 입력하시오 : "))
print("입력받은 10진수 값 : ", num)
d2 = num // 100         
d1 = (num // 10) % 10   
d0 = num % 10           

decimal = (d2 * 4) + (d1 * 2) + (d0 * 1)

print("2진수 변환값: ", decimal)
