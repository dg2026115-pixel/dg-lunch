import random
import streamlit as st

st.set_page_config(page_title="두근두근 급식실", page_icon="🍱", layout="centered")

st.markdown("""<style>
.stApp { background-color: #FFF8E7; background-image: linear-gradient(90deg, rgba(230,210,181,0.25) 1px, transparent 1px), linear-gradient(rgba(230,210,181,0.25) 1px, transparent 1px), linear-gradient(180deg, #FFFDF7 0%, #FDEBD0 100%); background-size: 40px 40px, 40px 40px, 100% 100%; }
.block-container { background-color: rgba(255,255,255,0.94); border-radius: 24px; padding: 2rem; margin-top: 1.5rem; box-shadow: 0 8px 24px rgba(139,90,43,0.12); border: 3px solid #E6C79C; }
.cafeteria-banner { background: linear-gradient(135deg, #FF9A76 0%, #FF6B6B 100%); color: white; padding: 16px; border-radius: 16px; text-align: center; margin-bottom: 16px; }
@keyframes floatUp { 0% { transform: translateY(0) scale(0.5); opacity: 0; } 20% { opacity: 1; transform: translateY(-80px) scale(1.2); } 100% { transform: translateY(-480px) scale(0.9); opacity: 0; } }
.floating-thumb { position: fixed; bottom: 40px; z-index: 9999; pointer-events: none; animation: floatUp 1.6s ease-out forwards; }
</style>
<div class="cafeteria-banner">
<div style="font-size:26px;letter-spacing:6px;">🏫 🍽️ 🍱 🥛 🥄</div>
<div style="font-size:26px;font-weight:800;">두근두근 급식실</div>
<div style="font-size:13px;">오늘의 배식판 인기 투표소에 오신 것을 환영합니다!</div>
</div>""", unsafe_allow_html=True)

st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("맛있었던 메뉴에는 따봉(👍)을, 아쉬웠던 메뉴에는 싫어요(👎)를 눌러주세요! (인기순 자동 정렬)")
st.markdown("---")

menu_list = ["친환경잡곡밥", "꿀호떡", "설렁탕", "고등어무조림", "시금치나물", "미트볼데리야끼볶음", "배추김치"]
menu_cards = {
    "친환경잡곡밥": ("#F3E5F5", "🍚", "잡곡밥"),
    "꿀호떡": ("#FFF8E1", "🥞", "꿀호떡"),
    "설렁탕": ("#EFEBE9", "🍲", "설렁탕"),
    "고등어무조림": ("#E1F5FE", "🐟", "고등어"),
    "시금치나물": ("#E8F5E9", "🥬", "시금치"),
    "미트볼데리야끼볶음": ("#FBE9E7", "🧆", "미트볼"),
    "배추김치": ("#FFEBEE", "🌶️", "배추김치"),
}

if "likes" not in st.session_state:
    st.session_state.likes = {m: 0 for m in menu_list}
if "burst" not in st.session_state:
    st.session_state.burst = 0
if "liked_now" not in st.session_state:
    st.session_state.liked_now = False

def add_like(m):
    st.session_state.likes[m] += 1
    st.session_state.burst += 1
    st.session_state.liked_now = True

def remove_like(m):
    st.session_state.likes[m] = max(0, st.session_state.likes[m] - 1)
    st.session_state.liked_now = False

if st.session_state.liked_now:
    bid = st.session_state.burst
    html = "".join(
        f'<div id="t_{bid}_{i}" class="floating-thumb" style="left:{random.randint(15,82)}%;animation-delay:{round(i*0.08,2)}s;font-size:{random.randint(32,50)}px;">{random.choice(["👍","👍","✨","💛"])}</div>'
        for i in range(7)
    )
    st.markdown(html, unsafe_allow_html=True)
    st.session_state.liked_now = False

sorted_menus = sorted(menu_list, key=lambda m: st.session_state.likes[m], reverse=True)
max_likes = max(st.session_state.likes.values())

for menu in sorted_menus:
    likes = st.session_state.likes[menu]
    crown = " 👑" if max_likes > 0 and likes == max_likes else ""
    bg, emoji, short = menu_cards[menu]
    c1, c2, c3, c4 = st.columns(
