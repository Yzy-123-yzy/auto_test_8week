import json

# 读取本地JSON配置文件
with open("test_data.json","r",encoding="utf-8") as f:
    # 把json字符串转成Python字典
    data = json.load(f)

# 提取字段（自动化核心：提取接口配置/测试数据）
print("测试环境：", data["env"])
print("接口地址：", data["base_url"])
print("测试账号：", data["test_user"])
print("预期响应码：", data["expect_code"])


# 模拟接口返回的实际数据（字典格式）
res_data = {
    "code": 200,
    "msg": "请求成功",
    "data": {"userId": 10086, "userName": "test001"}
}

# 写入到新的JSON文件
with open("res_save.json", "w", encoding="utf-8") as f:
    json.dump(res_data, f, ensure_ascii=False, indent=2)

print("JSON数据已保存到 res_save.json")