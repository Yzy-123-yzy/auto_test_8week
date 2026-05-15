import requests

url = "http://httpbin.org/post"

# 1. JSON格式请求体（企业接口最常用）
json_data = {
    "username": "test_user",
    "password": "123456"
}

headers = {
    "Content-Type": "application/json"
}

# 发送POST请求
res = requests.post(url=url, json=json_data, headers=headers)

print("状态码：", res.status_code)
print("响应JSON：", res.json())