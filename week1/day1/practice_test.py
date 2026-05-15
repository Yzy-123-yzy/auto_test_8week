# 模拟自动化测试-基础配置信息定义
# 1. 定义测试环境基础变量
test_env = "测试环境"
base_url = "http://127.0.0.1:8080"
case_id = 1001
expect_result = True

print("===== 自动化测试用例信息 =====")
print(f"用例编号:{case_id}")
print(f"运行环境：{test_env}")
print(f"接口地址:{base_url}")
print(f"预期执行结果：{expect_result}")