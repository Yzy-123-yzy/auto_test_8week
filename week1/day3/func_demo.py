# 知识点 1：函数基础定义
# 概念
# 把一段功能代码封装起来，可重复调用，减少冗余
# 测试工作用途
# 封装通用工具：获取时间、生成随机账号、接口公共请求方法

# 封装：打印测试用例开始日志
def print_case_satrt(case_id):
    print(f"===== 开始执行测试用例：{case_id} =====")
#调用函数
print_case_satrt(1001)
print_case_satrt(1002)

# 知识点 2：函数参数（位置参数、默认参数）
# 概念
# 参数就是传给函数的测试数据
# 测试工作用途
# 传入：接口地址、账号密码、预期结果、页码

# 位置参数：必须传
def check_status(code):
    if code == 200:
        return "请求成功"
    else:
        return "请求失败"

# 调用：传入接口响应码
res = check_status(200)
print(res)

# 默认参数：不传就用默认值
def get_api_url(env="test"):
    if env == "test":
        return "http://test.api.com"
    elif env == "prod":
        return "http://prod.api.com"

# 不传参，默认测试环境
print(get_api_url())
# 传参切换正式环境
print(get_api_url("prod"))

# 知识点 3：返回值 return
# 概念
# 把函数执行结果返回到外面，供后续代码使用
# 测试工作用途
# 函数返回：接口响应数据、布尔校验结果、处理后的测试数据

# 带返回值：校验用户名长度
def check_username(name):
    if len(name) >= 6:
        return True
    else:
        return False

# 接收返回值做断言逻辑
user_name = "test123"
result = check_username(user_name)

if result:
    print("✅ 用户名长度合法，可用作测试账号")
else:
    print("❌ 用户名长度不合法")

# 知识点 4：模块导入 import
# 概念
# 把其他 py 文件的函数拿过来直接用，实现代码复用
# 测试工作用途
# 框架拆分：utils 工具类、config 配置类，跨文件调用

# 导入同目录下的 tools 模块
import tools

# 调用其他文件的函数
user = tools.get_random_user()
print("生成测试账号：", user)