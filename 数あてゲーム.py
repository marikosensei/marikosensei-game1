import random
num = random.randint(1, 10)
input_num = int(input("1～10の数字を入力してください："))

if input_num == num:
    print("当たり！")
else:
    print("残念！") 
print("正解は", num, "でした！")  
    
    
"""
elif input_num < num:
    print("数字が小さすぎます")
else:
    print("数字が大きすぎます")
"""
