#知识点 1：if /elif/else 条件判断
# 测试工作用途
# 接口断言、参数合法性校验、业务分支用例判断
status_code = 200

if status_code == 200:
    print("接口请求成功，执行后续校验")
elif status_code == 401:
    print("未授权，Token失效")
elif status_code == 404:
    print("接口地址不存在")
else:
    print("未知异常响应")

#知识点 2：for 循环
# 测试工作用途
# 批量执行多条测试用例、遍历接口返回列表数据、循环请求多组参数
# 1. 遍历测试用例编号
case_list = [1001,1002,1003,1004]
for case_id in case_list:
    print(f"正在执行测试用例:{case_id}")

# 2. range 固定次数循环（模拟循环请求5次）
for i in range(1,6):
    print(f"第{i}次发起接口请求")

# 知识点 3：while 循环
# 测试工作用途
# 轮询接口状态、直到返回预期结果再停止
count = 1
while count <= 3:
    print(f"第{count}次轮询接口状态。。。")
    count  += 1
print("轮询结束，状态正常")

# 知识点 4：break /continue
# break：直接跳出循环
# continue：跳过当前这一次，进入下一次

# 遍历用例，遇到1003就停止执行
case_list = [1001,1002,1003,1004]
for case in case_list:
    if case == 1003:
        break
    print(f"正常执行用例：{case}")

# 知识点 5：列表推导式（自动化必简写）
# 概念
# 一行代码快速生成列表
# 测试工作用途
# 快速批量生成测试用户名、手机号、分页参数

# 普通写法
test_user = []
for i in range(1,6):
    test_user.append(f"test_user{i}")
print(test_user)
# 列表推导式 简写（工作常用）
test_user2 = [f"test_user{i}" for i in range(1,6)]
print("推导式生成测试账号：",test_user2)