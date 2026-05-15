import json

# 1. 读取测试配置文件
with open("test_data.json", "r", encoding="utf-8") as file:
    config = json.load(file)

# 2. 自动化测试场景：提取配置，准备后续接口请求
print("===== 自动化测试环境配置 =====")
print(f"运行环境：{config['env']}")
print(f"接口域名：{config['base_url']}")
print(f"测试账号：{config['test_user']}")
print(f"预期状态码：{config['expect_code']}")