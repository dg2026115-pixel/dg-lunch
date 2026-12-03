import random
import streamlit as st

st.set_page_config(page_title="두근두근 급식실", page_icon="🍱", layout="centered")

# 급식실 인테리어 배경(창문, 배식대, 테이블 그래픽) + 따봉 애니메이션 CSS
st.markdown("""<style>
.stApp {
    background-color: #F4EFE6;
    background-image:
        radial-gradient(circle at 12% 18%, #FFFDF5 0%, #FFFDF5 6%, transparent 6.5%),
        radial-gradient(circle at 88% 15%, #FFFDF5 0%, #FFFDF5 5%, transparent 5.5%),
        linear-gradient(180deg, #E3F2FD 0%, #E3F2FD 28%, #FFF8E7 28%, #FFF8E7 72%, #D7B899 72%, #C49E78 100%);
    background-attachment: fixed;
}
.stApp::before {
    content: "🪟  ☀️  🪟          🏫 학교 급식실 배식대          🪟  ☁️  🪟";
    position: fixed;
    top: 56px;
    left: 0;
    width: 100%;
    text-align: center;
    font-size: 18px;
    font-weight: bold;
    color: #5D4037;
    letter-spacing: 4px;
    opacity: 0.75;
    pointer-events: none;
    z-index: 0;
}
.stApp::after {
    content: "🍱   🥛   🥄   🥢   🍽️   🧃   🍱   🥛   🥄   🥢";
    position: fixed;
    bottom: 14px;
    left: 0;
    width: 100%;
    text-align: center;
    font-size: 26px;
    letter-spacing: 14px;
    opacity: 0.85;
    pointer-events: none;
    z-index: 0;
}
.block-container {
    background-color: rgba(255, 255, 255, 0.94);
    border-radius: 24px;
    padding: 2rem;
    margin-top: 3.5rem;
    margin-bottom: 3.5rem;
    box-shadow: 0 10px 30px rgba(93, 64, 55, 0.18);
    border: 4px solid #D7A86E;
    position: relative;
    z-index: 1;
}
@keyframes floatUp {
    0% { transform: translateY(0) scale(0.5); opacity: 0; }
    20% { opacity: 1; transform: translateY(-80px) scale(1.2); }
    100% { transform: translateY(-480px) scale(0.9); opacity: 0; }
}
.floating-thumb {
    position: fixed;
    bottom: 40px;
    z-index: 9999;
    pointer-events: none;
    animation: floatUp 1.6s ease-out forwards;
}
</style>""", unsafe_allow_html=True)

st.title("🏫 두근두근 급식실 🍱")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("맛있었던 메뉴에는 따봉(👍)을, 아쉬웠던 메뉴에는 싫어요(👎)를 눌러주세요! (인기순 자동 정렬)")
st.markdown("---")

menu_list = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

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
    st.session_state.likes = {menu: 0 for menu in menu_list}
if "burst" not in st.session_state:
    st.session_state.burst = 0
if "liked_now" not in st.session_state:
    st.session_state.liked_now = False

def add_like(menu_name):
    st.session_state.likes[menu_name] += 1
    st.session_state.burst += 1
    st.session_state.liked_now = True

def remove_like(menu_name):
    st.session_state.likes[menu_name] = max(0, st.session_state.likes[menu_name] - 1)
    st.session_state.liked_now = False

if st.session_state.liked_now:
    bid = st.session_state.burst
    thumbs_html = "".join(
        f'<div id="t_{bid}_{i}" class="floating-thumb" style="left:{random.randint(15,82)}%;animation-delay:{round(i*0.08,2)}s;font-size:{random.randint(32,50)}px;">{random.choice(["👍","👍","✨","💛"])}</div>'
        for i in range(7)
    )
    st.markdown(thumbs_html, unsafe_allow_html=True)
    st.session_state.liked_now = False

def get_likes(menu_name):
    return st.session_state.likes.get(menu_name, 0)

sorted_menu_list = sorted(menu_list, key=get_likes, reverse=True)
max_likes = max(st.session_state.likes.values())

for menu in sorted_menu_list:
    current_likes = st.session_state.likes[menu]
    crown = " 👑" if max_likes > 0 and current_likes == max_likes else ""
    bg_color, emoji, short_name = menu_cards[menu]

    col_img, col_name, col_like, col_dislike = st.columns([2, 4, 2, 2])

    with col_img:
