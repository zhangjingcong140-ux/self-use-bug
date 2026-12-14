from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

API_URL = "https://api.z6.net.cn/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Referer": "https://qmjx.z6.net.cn/",
    "Origin": "https://qmjx.z6.net.cn",
}

HTML = """
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>视频解析</title>
</head>
<body style="font-family: -apple-system, sans-serif; padding: 20px; max-width: 600px; margin: auto;">
  <h2>视频解析</h2>
  <form method="post">
    <input name="video_url" placeholder="粘贴视频网页链接" style="width: 100%; padding: 10px; font-size: 16px; box-sizing: border-box;">
    <button type="submit" style="margin-top: 10px; padding: 10px 20px; font-size: 16px;">解析</button>
  </form>
  {% if error %}<p style="color:red;">{{ error }}</p >{% endif %}
  {% if final_url %}
    <p>解析成功，<a href=" " target="_blank" style="font-size:18px;">点击这里打开播放</a ></p >
    <p style="word-break: break-all; color:#666; font-size:12px;">{{ final_url }}</p >
  {% endif %}
</body>
</html>
"""

def get_line1_prefix():
    res = requests.get(API_URL, headers=HEADERS, timeout=15)
    res.raise_for_status()
    data = res.json()
    for item in data.get("list", []):
        if item.get("title") == "爱豆":
            return item.get("url")
    return None

@app.route("/", methods=["GET", "POST"])
def index():
    error = None
    final_url = None
    if request.method == "POST":
        video_url = request.form.get("video_url", "").strip()
        if not video_url:
            error = "请输入视频链接"
        elif not (video_url.startswith("http://") or video_url.startswith("https://")):
            error = "链接必须以 http:// 或 https:// 开头"
        else:
            try:
                prefix = get_line1_prefix()
                if not prefix:
                    error = "没找到线路一，可能接口已失效"
                else:
                    final_url = prefix + video_url
            except Exception as e:
                error = f"获取接口失败: {e}"
    return render_template_string(HTML, error=error, final_url=final_url)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)