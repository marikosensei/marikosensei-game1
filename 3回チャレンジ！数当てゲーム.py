import random

num = random.randint(1, 10)
chance = 3

while chance > 0:
    print("残りチャンス：", chance)
    guess = int(input("1～10の数字を入力してください："))

    if guess == num:
        print("当り！")
        break
    
    elif guess < num:
        print("数が小さいです")
    
    else:
        print("数が大きいです")
    chance -= 1
    
if chance == 0:
    print("残念…正解は", num, "でした！")