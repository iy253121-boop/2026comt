a=int(input("나이를 입력하시오:"))
if a<=9:
    print("야간 대여 불가능")
if 10 <= a <= 15:
    b=input("보호자 동반이 있습니까? (o/x) ")
    if b =='o':
        print("야간 대여 가능")
    else:
        print("야간 대여 불가능")
if a>15:
    print("야간 대여 가능")
    print("** 보너스 이벤트 발생 !! ** ")
    print("동전을 던져서 '앞면'이면 '당첨' '뒷면'이면 '꽝' ")
    import random
    result = random.choice(['앞', '뒤'])
    print (result)
    if result == '뒤':
        print("꽝!! \n대여비 1000원 입니다")
    else:
        print("당첨!! \n대여비 무료입니다")
