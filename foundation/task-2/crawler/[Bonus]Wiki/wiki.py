import requests,csv
print("程序开始：")
API_URL = "https://wiki.biligame.com/blhx/api.php"
OUTPUT_DIR = "name_you_like"

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
    'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36 Edg/157.0.0.0',
    'Accept-Encoding': 'gzip',
}

CATEGORY_PREFIX_MAP = {
    "Category:方案舰娘": "PR",
}
#请求参数
params = {
    "action": "query",
    "list": "categorymembers",
    "cmtitle": "Category:方案舰娘",
    "cmlimit": "500",
    "format": "json",
    "formatversion": "2",
    "maxlag": "5"
}
resp = requests.get(url=API_URL,headers=HEADERS,params=params)

if resp.status_code==200:
    with open('test.json','wb') as f:
        f.write(resp.content)
else:
    print(f"失败，请求码：{resp.status_code}")
print("程序结束")