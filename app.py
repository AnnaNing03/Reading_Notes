import streamlit as st
import pandas as pd
from datetime import datetime

# 页面配置
st.set_page_config(page_title="我的读书精选", layout="centered")

# 侧边栏：简单模拟登录
st.sidebar.title("📚 读书空间")
user_name = st.sidebar.text_input("输入你的笔名以开启记录", "访客")

# 初始化数据存储（这里为了演示使用 session_state，重启会重置。
# 后续我会教你如何连接一个免费的 Google Sheet 作为永久数据库）
if 'notes' not in st.session_state:
    st.session_state.notes = []

st.header(f"✨ {user_name} 的读书随感")

# 1. 快速记录区
with st.expander("➕ 记录新笔记", expanded=True):
    book_title = st.text_input("书名")
    quote = st.text_area("触动我的金句")
    thought = st.text_area("我的思考/感悟")
    
    if st.button("保存笔记"):
        new_note = {
            "user": user_name,
            "book": book_title,
            "quote": quote,
            "thought": thought,
            "time": datetime.now().strftime("%Y-%m-%d")
        }
        st.session_state.notes.append(new_note)
        st.success("记录成功！")

# 2. 笔记展示与海报生成预留
st.divider()
st.subheader("📖 历史笔记")

for idx, note in enumerate([n for n in st.session_state.notes if n['user'] == user_name]):
    with st.container():
        st.write(f"**《{note['book']}》** - {note['time']}")
        st.info(f"「{note['quote']}」")
        st.write(f"💡 感悟：{note['thought']}")
        
        if st.button(f"生成分享海报 (ID:{idx})"):
            st.warning("正在调用 AI 生成精美海报逻辑... (需配置 API Key)")
            # 这里后续接入 Pillow 绘图逻辑
