import streamlit as st
import requests

PASSWORD = "88888888"

pwd = st.text_input("请输入访问密码", type="password")
if pwd != PASSWORD:
    st.stop()

API_URL = "https://api.z6.net.cn/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Referer": "https://qmjx.z6.net.cn/",
    "Origin": "https://qmjx.z6.net.cn",
}

def get_line1_prefix():
    res = requests.get(API_URL, headers=HEADERS, timeout=15)
    data = res.json()
    for item in data.get("list", []):
        if item.get("title") == "爱豆":
            return item.get("url")
    return None

st.title("视频解析")

video_url = st.text_input("粘贴视频网页链接")

if st.button("解析"):
    if not video_url:
        st.warning("请输入视频链接")
    elif not (video_url.startswith("http://") or video_url.startswith("https://")):
        st.error("链接必须以 http:// 或 https:// 开头")
    else:
        try:
            prefix = get_line1_prefix()
            if not prefix:
                st.error("没找到线路一，可能接口已失效")
            else:
                final_url = prefix + video_url
                st.success("解析成功")
                st.markdown(f"[点击这里打开播放]({final_url})")
        except Exception as e:
            st.error(f"获取接口失败: {e}")