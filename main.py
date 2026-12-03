import streamlit as st

st.set_page_config(page_title="두근두근 급식실", page_icon="🍱", layout="centered")

st.title("🍱 두근두근 급식실")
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

def add_like(menu_name):
    st.session_state.likes[menu_name] += 1

def remove_like(menu_name):
    st.session_state.likes[menu_name] = max(0, st.session_state.likes[menu_name] - 1)

def get_likes(menu_name):
    return st.session_state.likes.get(menu_name, 0)

sorted_menu_list = sorted(menu_list, key=get_likes, reverse=True)
max_likes = max(st.session_state.likes.values())

for menu in sorted_menu_list:
    current_likes = st.session_state.likes[menu]
    crown = " 👑" if max_likes > 0 and current_likes == max_likes else ""
    bg_color, emoji, short_name = menu_cards[menu]

    # 구버전 호환을 위해 칸 비율을 반드시 정수로 지정
    col_img, col_name, col_like, col_dislike = st.columns([2, 4, 2, 2])

    with col_img:
        st.markdown(
            f'<div style="width:60px;height:60px;background-color:{bg_color};border-radius:12px;text-align:center;padding-top:6px;margin-bottom:8px;">'
            f'<div style="font-size:24px;line-height:1.2;">{emoji}</div>'
            f'<div style="font-size:10px;font-weight:bold;color:#333;">{short_name}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    with col_name:
        st.markdown(f"#### {menu}{crown}")

    with col_like:
        st.button(
            f"👍 {current_likes}",
            key=f"like_{menu}",
            on_click=add_like,
            args=(menu,),
        )

    with col_dislike:
        st.button(
            "👎",
            key=f"dislike_{menu}",
            on_click=remove_like,
            args=(menu,),
        )

st.markdown("---")
total_likes = sum(st.session_state.likes.values())
st.caption(f"현재 총 점수(따봉 합계): 👍 {total_likes}점")
