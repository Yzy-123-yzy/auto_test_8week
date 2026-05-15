import requests

# 测试目标：调用公开天气/简易接口，完成一次标准接口测试流程
def test_api_demo():
    # 1. 配置接口信息
    url = "http://httpbin.org/get"
    params = {"city": "beijing"}
    headers = {"User-Agent": "AutoTest/1.0"}

    # 2. 发起请求
    res = requests.get(url, params=params, headers=headers)

    # 3. 基础断言思维（自动化核心）
    if res.status_code == 200:
        print("✅ 接口请求成功，用例执行通过")
        # 提取响应字段
        res_data = res.json()
        print("接口返回参数：", res_data["args"])
    else:
        print(f"❌ 接口请求失败，状态码：{res.status_code}")

if __name__ == "__main__":
    test_api_demo()