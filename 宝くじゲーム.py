import random

lottery = []
for i in range(3):
    lottery.append(random.randint(1, 5))
    
my_num = []
for i in range(3):
    num = int(input(f"({i+1}つめの数字を入力してください(1～5)："))
    my_num.append(num)

print("コンピュータの数字：", lottery)
print("あなたの数字      :", my_num)

if lottery == my_num:
    print("大当たり！")
else:
    print("残念…ハズレです！")
    
