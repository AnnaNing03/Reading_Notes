import streamlit as st
import pandas as pd
from datetime import datetime

# ==========================================
# 1. 页面精修 CSS (高级小红书风)
# ==========================================
st.set_page_config(page_title="私の书房", layout="centered")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;700&display=swap');
    
    html, body, [class*="css"], .stMarkdown {
        font-family: 'Noto Serif SC', 'Source Serif Pro', serif !important;
        background-color: #FDFCF8;
    }
    
    /* 书架卡片样式 */
    .book-card {
        background: white;
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #EAE2D6;
        box-shadow: 0 4px 12px rgba(0,0,0,0.03);
        text-align: center;
        margin-bottom: 20px;
        cursor: pointer;
        transition: transform 0.2s;
    }
    .book-card:hover {
        transform: translateY(-5px);
        border-color: #D4A373;
    }
    .book-title {
        font-size: 1.2em;
        font-weight: bold;
        color: #582F0E;
        margin-bottom: 8px;
    }
    .book-count {
        font-size: 0.8em;
        color: #999;
    }
    
    /* 笔记气泡样式 */
    .note-bubble {
        background: #FFFFFF;
        padding: 15px;
        border-radius: 0 15px 15px 15px;
        margin-bottom: 15px;
        border-left: 3px solid #D4A373;
        box-shadow: 2px 2px 5px rgba(0,0,0,0.02);
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. 数据初始化 (模拟数据库)
# ==========================================
if 'books' not in st.session_state:
    # 预置一本示例书
    st.session_state.books = {"示例书籍": []}
if 'page' not in st.session_state:
    st.session_state.page = "书架"
if 'current_book' not in st.session_state:
    st.session_state.current_book = None

# ==========================================
# 3. 页面逻辑控制
# ==========================================

# --- 页面 A：我的书架 ---
if st.session_state.page == "书架":
    st.title("📚 我的私藏书架")
    
    # 添加新书插件
    with st.expander("➕ 往书架添置新成员"):
        new_book_name = st.text_input("书名")
        if st.button("放入书架") and new_book_name:
            if new_book_name not in st.session_state.books:
                st.session_state.books[new_book_name] = []
                st.rerun()

    st.divider()
    
    # 渲染书架网格
    books = list(st.session_state.books.keys())
    cols = st.columns(2) # 每行两本书
    for i, book in enumerate(books):
        with cols[i % 2]:
            st.markdown(f"""
            <div class="book-card">
                <div class="book-title">《{book}》</div>
                <div class="book-count">{len(st.session_state.books[book])} 条笔记</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"打开书籍", key=f"open_{book}"):
                st.session_state.current_book = book
                st.session_state.page = "详情"
                st.rerun()

# --- 页面 B：书籍详情页 ---
elif st.session_state.page == "详情":
    book_name = st.session_state.current_book
    st.button("⬅️ 返回书架", on_click=lambda: setattr(st.session_state, 'page', '书架'))
    
    st.title(f"📖 《{book_name}》")
    
    # 写笔记区
    with st.container():
        st.markdown("### 🖋️ 记录此刻灵感")
        new_quote = st.text_area("书中的金句...", height=100)
        new_thought = st.text_area("我的感悟...", height=100)
        
        if st.button("存入笔记"):
            if new_quote:
                note_data = {
                    "quote": new_quote,
                    "thought": new_thought,
                    "time": datetime.now().strftime("%Y-%m-%d %H:%M")
                }
                st.session_state.books[book_name].append(note_data)
                st.success("笔记已妥善保存")
                st.rerun()
            else:
                st.warning("至少写下一句金句哦~")

    st.divider()
    
    # 笔记流展示
    st.markdown("### 📜 历次感悟")
    notes = st.session_state.books[book_name]
    if not notes:
        st.info("这本书还没有笔记，快去记录第一条吧！")
    for note in reversed(notes):
        st.markdown(f"""
        <div class="note-bubble">
            <div style="color:#D4A373; font-size:0.8em;">{note['time']}</div>
            <div style="font-style:italic; margin:10px 0; color:#333;">「 {note['quote']} 」</div>
            <div style="font-size:0.95em; color:#666;">💡 {note['thought']}</div>
        </div>
        """, unsafe_allow_html=True)

# --- 侧边栏：海报预览预留 ---
st.sidebar.title("功能面板")
if st.sidebar.button("🎨 进入海报工坊"):
    st.sidebar.warning("海报生成模块正在火速开发中...")
