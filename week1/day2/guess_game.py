import random

# 随机生成1-100目标数字（模拟预期结果）
target_num = random.randint(1, 100)
print("===== 猜数字游戏（测试分支版） =====")

while True:
    # 加异常处理，防止输入非数字（测试容错思维）
    try:
        guess = int(input("请输入1-100之间的数字："))
    except ValueError:
        print("❌ 输入非法，请输入整数！")
        continue

    # 多分支判断（等价类、边界值思想）
    if guess > target_num:
        print("太大了，往小了猜")
    elif guess < target_num:
        print("太小了，往大了猜")
    else:
        print("✅ 恭喜，猜对了！游戏结束")
        break