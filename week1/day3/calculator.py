# 封装计算器四则运算函数
def add(a, b):
    """加法"""
    return a + b

def sub(a, b):
    """减法"""
    return a - b

def mul(a, b):
    """乘法"""
    return a * b

def div(a, b):
    """除法，做容错处理"""
    if b == 0:
        return "❌ 除数不能为0，非法测试数据"
    return a / b

# 模拟测试场景调用
if __name__ == "__main__":
    num1 = 100
    num2 = 20

    print(f"加法结果：{add(num1, num2)}")
    print(f"减法结果：{sub(num1, num2)}")
    print(f"乘法结果：{mul(num1, num2)}")
    print(f"除法结果：{div(num1, num2)}")