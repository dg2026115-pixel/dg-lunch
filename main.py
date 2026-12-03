import streamlit as st

st.set_page_config(page_title="두근두근 급식실", page_icon="🍱", layout="centered")

st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("오늘 급식 메뉴에 따봉(👍)이나 싫어요(👎)를 눌러주세요!")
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

if "likes" not in st.session_state:
    st.session_state.likes = {menu: 0 for menu in menu_list}

if "dislikes" not in st.session_state:
    st.session_state.dislikes = {menu: 0 for menu in menu_list}

max_likes = max(st.session_state.likes.values())

for menu in menu_list:
    current_likes = st.session_state.likes[menu]
    current_dislikes = st.session_state.dislikes[menu]
    crown = " 👑" if max_likes > 0 and current_likes == max_likes else ""

    col1, col2, col3 = st.columns([6, 2, 2])

    with col1:
        st.markdown(f"#### 🍽️ {menu}{crown}")

    with col2:
        if st.button(f"👍 {current_likes}", key=f"like_{menu}"):
            st.session_state.likes[menu] += 1
            if hasattr(st, "rerun"):
                st.rerun()
            else:
                st.experimental_rerun()

    with col3:
        if st.button(f"👎 {current_dislikes}", key=f"dislike_{menu}"):
            st.session_state.dislikes[menu] += 1
            st.session_state.likes[menu] = max(0, st.session_state.likes[menu] - 1)
            if hasattr(st, "rerun"):
                st.rerun()
            else:
                st.experimental_rerun()

st.markdown("---")
total_likes = sum(st.session_state.likes.values())
total_dislikes = sum(st.session_state.dislikes.values())
st.caption(f"현재까지 총 👍 {total_likes}개, 👎 {total_dislikes}개가 눌렸습니다.")
