import random
import time

hands = ["グー", "チョキ", "パー"]
pc = random.choice(hands)

player = input("グー・チョキ・パーのどれを出しますか？：")

# 演出部分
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
    print("あいこです！")
elif (player == "グー" and pc == "チョキ") or \
     (player == "チョキ" and pc == "パー") or \
     (player == "パー" and pc == "グー"):
    print("あなたの勝ち！")
else:
    print("あなたの負け！")
