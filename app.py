import streamlit as st
import pandas as pd
from datetime import datetime

# ==========================================
# 1. 极致精修 CSS (隐藏侧边栏 + 卡片交互)
# ==========================================
st.set_page_config(page_title="私の书房", layout="centered", initial_sidebar_state="collapsed")

st.markdown("""
<style>
    /* 隐藏 Streamlit 默认的侧边栏按钮和顶部装饰 */
    [data-testid="stSidebar"], section[data-testid="stSidebarNav"] {display: none;}
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* 全局背景 */
    .stApp {
        background-color: #FDFCF8;
    }

    /* 顶部导航胶囊 */
    .nav-container {
        display: flex;
        justify-content: center;
        gap: 20px;
        margin-bottom: 30px;
        padding-top: 10px;
    }
    .nav-item {
        padding: 8px 20px;
        border-radius: 20px;
        background: #F0EDE5;
        color: #8C6F56;
        font-size: 0.9em;
        cursor: pointer;
        border: none;
    }
    
    /* 书架卡片样式 - 整体可点击视觉 */
    .book-card {
        background: white;
        padding: 25px 15px;
        border-radius: 18px;
        border: 1px solid #EAE2D6;
        box-shadow: 0 4px 15px rgba(140, 111, 86, 0.08);
        text-align: center;
        transition: all 0.3s ease;
        position: relative;
    }
    .book-card:hover {
        border-color: #D4A373;
        background-color: #FFFEFA;
        box-shadow: 0 6px 20px rgba(140, 111, 86, 0.15);
    }
    .book-title {
        font-size: 1.25em;
        font-weight: 700;
        color: #582F0E;
        margin-bottom: 5px;
    }
    .book-author {
        font-size: 0.9em;
        color: #8C6F56;
        margin-bottom: 12px;
        opacity: 0.8;
    }
    .book-count {
        font-size: 0.75em;
        color: #BCB4A8;
        letter-spacing: 1px;
    }

    /* 隐藏原生的按钮边框，让它覆盖在卡片上 */
    .stButton>button {
        width: 100%;
        height: 140px; /* 匹配卡片高度 */
        background: transparent !important;
        border: none !important;
        color: transparent !important;
        position: absolute;
        top: 0;
        left: 0;
        z-index: 10;
    }

    /* 笔记气泡样式 */
    .note-bubble {
        background: #FFFFFF;
        padding: 20px;
        border-radius: 4px 20px 20px 20px;
        margin-bottom: 20px;
        border-left: 4px solid #D4A373;
        box-shadow: 2px 4px 12px rgba(0,0,0,0.03);
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. 数据初始化
# ==========================================
if 'books' not in st.session_state:
    st.session_state.books = [{"title": "平凡的世界", "author": "路遥", "notes": []}]
if 'page' not in st.session_state:
    st.session_state.page = "书架"
if 'current_book_idx' not in st.session_state:
    st.session_state.current_book_idx = None

# ==========================================
# 3. 顶部自定义导航栏
# ==========================================
st.markdown('<div class="nav-container">', unsafe_allow_html=True)
col_nav1, col_nav2 = st.columns([1, 1])
with col_nav1:
    if st.button("📚 我的书架", key="nav_shelf"):
        st.session_state.page = "书架"
        st.rerun()
with col_nav2:
    if st.button("🎨 海报工坊", key="nav_poster"):
        st.session_state.page = "海报"
        st.rerun()
st.markdown('</div>', unsafe_allow_html=True)

# ==========================================
# 4. 页面逻辑
# ==========================================

# --- 页面 A：我的书架 ---
if st.session_state.page == "书架":
    st.markdown("<h2 style='text-align:center; color:#582F0E;'>我的私藏书架</h2>", unsafe_allow_html=True)
    
    # 添加新书
    with st.expander("➕ 添置新书"):
        new_title = st.text_input("书名")
        new_author = st.text_input("作者")
        if st.button("放入书架并保存") and new_title:
            st.session_state.books.append({"title": new_title, "author": new_author, "notes": []})
            st.rerun()

    st.write("") # 间距
    
    # 渲染书架网格
    cols = st.columns(2)
    for i, book in enumerate(st.session_state.books):
        with cols[i % 2]:
            # 视觉卡片
            st.markdown(f"""
            <div class="book-card">
                <div class="book-title">《{book['title']}》</div>
                <div class="book-author">{book['author']}</div>
                <div class="book-count">{len(book['notes'])} 条感悟</div>
            </div>
            """, unsafe_allow_html=True)
            # 透明按钮覆盖在卡片上实现点击
            if st.button("", key=f"book_btn_{i}"):
                st.session_state.current_book_idx = i
                st.session_state.page = "详情"
                st.rerun()

# --- 页面 B：书籍详情页 ---
elif st.session_state.page == "详情":
    idx = st.session_state.current_book_idx
    book = st.session_state.books[idx]
    
    st.markdown(f"### 📖 {book['title']}")
    st.caption(f"作者：{book['author']}")
    
    # 记录区
    with st.expander("🖋️ 记录此刻灵感", expanded=True):
        new_quote = st.text_area("摘抄金句...")
        new_thought = st.text_area("我的感悟...")
        if st.button("保存记录"):
            if new_quote:
                st.session_state.books[idx]['notes'].append({
                    "quote": new_quote,
                    "thought": new_thought,
                    "time": datetime.now().strftime("%Y.%m.%d")
                })
                st.success("已编入笔记")
                st.rerun()

    # 笔记流
    for note in reversed(book['notes']):
        st.markdown(f"""
        <div class="note-bubble">
            <div style="color:#BCB4A8; font-size:0.8em; margin-bottom:8px;">{note['time']}</div>
            <div style="font-style:italic; color:#333; margin-bottom:10px; line-height:1.6;">「 {note['quote']} 」</div>
            <div style="font-size:0.9em; color:#666; border-top:1px solid #F5F5F5; padding-top:8px;">💡 {note['thought']}</div>
        </div>
        """, unsafe_allow_html=True)

# --- 页面 C：海报工坊 (占位) ---
elif st.session_state.page == "海报":
    st.title("🎨 海报生成工坊")
    st.info("这里即将支持一键生成小红书风格的阅读总结卡片，敬请期待！")
