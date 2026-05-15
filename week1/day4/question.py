# import json
#
# with open("config.json","r",encoding="utf-8") as  f:
#     config = json.load(f)
#
# print(f"{config['base_url']}")
# print(f"{config['timeout']}")
#
# import json
#
# with open("response.json","r",encoding="utf-8") as  f:
#     response = json.load(f)
#
# code = response['code']
# if code == 200:
#     print(f"登陆成功,Token为{response['token']}")
# else:
#     print("登陆失败")

import json

with open("test_data.json","r",encoding="utf-8") as f:
    test_data = json.load(f)
env = test_data.get("env")
api_url = test_data.get("base_url")

tel = []
for i in range(1,6):
    tel_random = f"1380000000{i}"
    tel.append(tel_random)
with open("phone_list.txt","w",encoding="utf-8") as f:
    for tel_random in tel:
        f.write(f"{tel_random}\n")