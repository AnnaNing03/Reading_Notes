import streamlit as st
import pandas as pd
from datetime import datetime

# ==========================================
# 1. 页面配置与“精装修”CSS样式（核心改动）
# ==========================================
st.set_page_config(page_title="私の读书精选", layout="centered", page_icon="📖")

# 这里注入自定义 CSS，实现文艺清新风格
custom_css = """
<style>
    /* 全局字体改为宋体/衬线体 */
    html, body, [class*="css"], .stMarkdown {
        font-family: "Source Serif Pro", "SimSun", "Songti SC", serif !important;
        background-color: #F8F5F0; /* 极淡的米黄色背景 */
        color: #4A4A4A;
    }

    /* 标题样式 */
    h1 {
        color: #8C6F56 !important; /* 温柔的棕色标题 */
        font-weight: 400;
        text-align: center;
        padding-bottom: 20px;
        border-bottom: 1px solid #E0D7C6;
    }

    /* 侧边栏样式 */
    [data-testid="stSidebar"] {
        background-color: #FFF !important;
        border-right: 1px solid #E0D7C6;
    }

    /* 笔记记录区的卡片样式 */
    .stExpander {
        border: none !important;
        background-color: #FFFFFF;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(140, 111, 86, 0.1); /* 淡淡的棕色阴影 */
        margin-bottom: 25px;
    }

    /* 输入框样式 */
    .stTextInput>div>div>input, .stTextArea>div>div>textarea {
        border-radius: 8px !important;
        border: 1px solid #E0D7C6 !important;
        background-color: #FCFAFA !important;
    }

    /* 按钮样式（豆沙绿） */
    .stButton>button {
        background-color: #93A69A !important; 
        color: white !important;
        border-radius: 20px !important;
        border: none !important;
        padding: 8px 25px !important;
        font-weight: 400 !important;
        transition: all 0.3s;
    }
    .stButton>button:hover {
        background-color: #7A8E81 !important;
        box-shadow: 0 4px 10px rgba(147, 166, 154, 0.3);
    }

    /* 历史笔记卡片样式（关键改动，像小红书卡片） */
    .note-card {
        background-color: #FFFFFF;
        padding: 20px;
        border-radius: 12px;
        margin-bottom: 15px;
        border-left: 4px solid #D9CDC1; /* 左侧有一个装饰边框 */
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }
    .note-book {
        font-size: 1.1em;
        font-weight: 600;
        color: #8C6F56;
    }
    .note-time {
        font-size: 0.8em;
        color: #A0A0A0;
        margin-bottom: 10px;
    }
    .note-quote {
        font-style: italic;
        color: #5A5A5A;
        background-color: #FBF9F6;
        padding: 10px;
        border-radius: 5px;
        margin: 10px 0;
        border: 1px solid #F0EAE3;
    }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)


# ==========================================
# 2. 逻辑部分（与之前基本保持一致，略微优化）
# ==========================================

# 初始化 session_state (暂时数据，刷新丢失)
if 'notes' not in st.session_state:
    st.session_state.notes = []

st.title("私の读书精选 📖")

# 1. 快速记录区
with st.expander("➕ 记录这一刻的触动", expanded=True):
    book_title = st.text_input("书名", placeholder="如：《激荡三十年》")
    quote = st.text_area("触动我的金句", placeholder="在此摘抄书中原话...")
    thought = st.text_area("我的思考/感悟", placeholder="记录你此刻的想法...")
    
    col1, col2, col3 = st.columns([1,1,1])
    with col2: # 让按钮居中
        save_btn = st.button("保存这一笔", use_container_width=True)
    
    if save_btn and book_title and quote:
        new_note = {
            "book": book_title,
            "quote": quote,
            "thought": thought,
            "time": datetime.now().strftime("%Y年%m月%d日")
        }
        st.session_state.notes.append(new_note)
        st.success("记录成功，已编入书单！")
    elif save_btn:
        st.warning("请至少填写书名和金句哦。")

# 2. 笔记展示区（使用 HTML 自定义卡片样式）
st.divider()
st.subheader("📖 往期书笺")

# 按时间倒序显示，新的在上面
for idx, note in enumerate(reversed(st.session_state.notes)):
    # 构建自定义的 HTML 卡片
    card_html = f"""
    <div class="note-card">
        <div class="note-book">《{note['book']}》</div>
        <div class="note-time">{note['time']}</div>
        <div class="note-quote">「 {note['quote']} 」</div>
        <div style="font-size:0.9em; margin-top:10px;">💡 感悟：{note['thought']}</div>
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)
    
    # 仍保留 streamlit 的按钮用于后续功能，但通过列布局让它显得精致点
    c1, c2 = st.columns([3,1])
    with c2:
        if st.button(f"生成海报", key=f"gen_{idx}"):
            st.toast("🎨 正在接入 AI 海报生成功能...", icon="🏗️")
