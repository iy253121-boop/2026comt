import random

while True:
    a = int(input("시작하려면 500원을 투입하세요 :"))
    if a != 500:
        print("500원만 투입 가능합니다. 다시 투입해 주세요.")
        continue

    break

print("게임을 시작합니다")

turn = 1
max_turns = 5
homerun =0
hit =0

while turn <= max_turns:
    ball=random.randint(1,9)
    bat=int(input("\n스윙 위치를 입력하시오 (1~9) :"))
    if 1>bat or bat>9:
        print("1부터 9 사이의 숫자만 입력해 주세요")
        continue

    print(f"{turn}회 투구 위치는",ball, "스윙 위치는",bat)
    
    if ball==bat:
        print("홈런")
        homerun+=1
    elif abs(ball-bat)==1:
        print("안타")
        hit+=1
    else:
        print("헛스윙")
    turn+=1
    
print(f"게임 종료 \n 안타 개수{hit} \n 홈런 개수{homerun}")
