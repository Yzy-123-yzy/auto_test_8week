import  requests
import json

with open("api_config.json","r",encoding="utf-8") as f:
    data = json.load(f)

full_url = data["base_url"]+data["endpoint"]
full_params = data["params"]
res = requests.get(url=full_url, params=full_params)
print("响应码为：",res.status_code)
print("响应json为：",res.json())