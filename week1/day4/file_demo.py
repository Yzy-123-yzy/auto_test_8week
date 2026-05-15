# 1. 读取文本文件
with open("test.txt", "r", encoding="utf-8") as f:
    content = f.read()
print("文件内容：", content)

# 2. 写入文本文件（覆盖模式）
with open("log.txt","w",encoding="utf-8") as f:
    f.write("接口登录用例执行成功\n")

# 3. 追加写入日志（自动化日志常用）
with open("log.txt","a",encoding="utf-8") as f:
    f.write("查询用例执行成功\n")