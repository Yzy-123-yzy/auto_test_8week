#知识点1：print () 输出函数
print("hello automation test")
print("接口名称：登录接口","请求状态：成功")

status_code = 200
res_msg = "请求成功"
print(f"接口响应码：{status_code},响应信息：{res_msg}")

#知识点2：变量 核心概念
host_url = "http://127.0.0.1"       # 存储接口域名
expect_code = 200       # 存储预期响应码
test_username = "test001"       # 存储测试账号

print(f"测试环境地址：{host_url}")
print(f"预期响应码：{expect_code}")

#知识点 3：四大基础数据类型（只学测试必备）
api_url  = "http://api.test.com/login"
page_num = 1
user_balance = 99.5
is_run_case = True

print(type(api_url))
print(type(page_num))
print(type(is_run_case))

#知识点 4：input () 输入函数（重点：知道用法但少用）
username = input("请输入测试账号：")
print(f"当前执行测试账号：{username}")

