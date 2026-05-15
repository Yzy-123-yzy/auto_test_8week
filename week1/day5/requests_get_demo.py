import requests

# 1. 接口地址
url = "http://httpbin.org/get"

# 2. 请求参数（测试查询条件）
params = {
    "username": "test001",
    "page": 1,
    "size": 10
}

# 3. 请求头
headers = {
    "User-Agent": "Mozilla/5.0 Python-AutoTest"
}

# 4. 发送GET请求
res = requests.get(url=url, params=params, headers=headers)

# 5. 自动化必备：打印状态码、响应文本
print("响应状态码：", res.status_code)
print("响应内容：")
print(res.text)

# 6. 转为json格式提取字段（接口测试常用）
res_json = res.json()
print("提取请求参数：", res_json["args"])