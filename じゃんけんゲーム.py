import random

hands = ["グー", "チョキ", "パー"]
pc = random.choice(hands)

player = input("グー・チョキ・パーのどれを出しますか？：")

print("あなた：", player)
print("コンピュータ：", pc)

if player == pc:
    print("あいこです！")
elif(player == "グー" and pc == "チョキ") or \
    (player == "チョキ" and pc == "パー") or \
    (player == "パー" and pc == "グー"):
    print("あなたの勝ち！")
else:
    print("あなたの負け！")