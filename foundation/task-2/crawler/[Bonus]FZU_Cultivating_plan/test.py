import requests
url='https://dqxy.fzu.edu.cn/__local/9/EB/29/A8F2B723F0798D38966973B5B77_179F7A03_886FD.pdf'
header = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36 Edg/157.0.0.0',
    'referer':'https://dqxy.fzu.edu.cn/system/resource/pdfjs/viewer.html?file=%2F__local%2F9%2FEB%2F29%2FA8F2B723F0798D38966973B5B77_179F7A03_886FD.pdf'

}
resp = requests.get(url=url,headers=header)
if(resp.status_code==200):
    print("访问成功；")
    print("开始下载pdf")
    with open('text_plan.pdf','wb') as f:
        f.write(resp.content)
    print("已下载；")
else:
    print(f"访问失败；失败码：{resp.status_code}")