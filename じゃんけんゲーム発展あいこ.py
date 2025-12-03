import random
import time

hands = ["グー", "チョキ", "パー"]

while True:
    pc = random.choice(hands)

    player = input("グー・チョキ・パーのどれを出しますか？：")

    
    time.sleep(0.5)
    print("じゃ〜ん")
    time.sleep(0.7)
    print("け〜ん")
    time.sleep(0.7)
    print("ポン！")
    time.sleep(0.3)

    print("あなた：", player)
    print("コンピュータ：", pc)
    time.sleep(0.7)

    if player == pc:
        print("あいこです！もう１回 \n")
        continue
    elif (player == "グー" and pc == "チョキ") or \
        (player == "チョキ" and pc == "パー") or \
        (player == "パー" and pc == "グー"):
        print("あなたの勝ち！")
        break
    else:
        print("あなたの負け！")
        break
