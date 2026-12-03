import streamlit as st

# 1. 웹 페이지의 기본 설정(브라우저 탭 제목, 레이아웃 등)을 지정합니다.
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱", layout="centered")

# 2. 앱의 메인 제목과 날짜 소제목을 화면에 표시합니다.
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("오늘 급식 메뉴에 따봉(👍)이나 싫어요(👎)를 눌러주세요!")
st.markdown("---")  # 어떤 스트림릿 버전에서도 작동하는 가로 구분선입니다.

# 3. 오늘의 급식 메뉴 목록을 리스트(List) 형태로 만듭니다.
menu_list = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

# 4. 버튼 클릭 횟수(따봉 수, 싫어요 수)를 저장할 공간을 만듭니다.
# 스트림릿(Streamlit)은 버튼을 누를 때마다 코드가 처음부터 다시 실행됩니다.
# 따라서 숫자가 초기화되지 않도록 'st.session_state'라는 임시 저장소를 사용해야 합니다.
if "likes" not in st.session_state:
    # 처음 앱을 켰을 때 모든 메뉴의 따봉 수를 0으로 초기화합니다.
    st.session_state.likes = {menu: 0 for menu in menu_list}

if "dislikes" not in st.session_state:
    # 처음 앱을 켰을 때 모든 메뉴의 싫어요 수를 0으로 초기화합니다.
    st.session_state.dislikes = {menu: 0 for menu in menu_list}

# 5. 현재 가장 높은 따봉 개수를 찾습니다.
max_likes = max(st.session_state.likes.values())

# 6. 메뉴 목록을 하나씩 꺼내어 화면에 줄 단위로 배치합니다.
for menu in menu_list:
    # 현재 메뉴에 쌓인 따봉 개수와 싫어요 개수를 가져옵니다.
    current_likes = st.session_state.likes[menu]
    current_dislikes = st.session_state.dislikes[menu]

    # 따봉이 1개 이상 눌렸고, 현재 메뉴의 따봉 수가 최고 점수와 같다면 왕관(👑)을 준비합니다.
    # (공동 1등이 나오면 모두 왕관을 받게 됩니다.)
    crown = " 👑" if max_likes > 0 and current_likes == max_likes else ""

    # 화면을 가로로 3칸(메뉴 이름 6 : 따봉 버튼 2 : 싫어요 버튼 2 비율)으로 나눕니다.
    col1, col2, col3 = st.columns([6, 2, 2])

    # 첫 번째 칸(col1)에는 메뉴 이름과 1등 왕관을 표시합니다.
    with col1:
        st.markdown(f"#### 🍽️ {menu}{crown}")

    # 두 번째 칸(col2)에는 따봉 버튼을 표시합니다.
    with col2:
        like_label = f"👍 {current_likes}"
        # key는 각 버튼이 서로 다른 버튼임을 스트림릿에게 알려주는 고유 이름표입니다.
        if st.button(like_label, key=f"like_{menu}", use_container_width=True):
            st.session_state.likes[menu] += 1
            if hasattr(st, "rerun"):
                st.rerun()
            else:
                st.experimental_rerun()

    # 세 번째 칸(col3)에는 싫어요 버튼을 표시합니다.
    with col3:
        dislike_label = f"👎 {current_dislikes}"
        # 따봉 버튼과 겹치지 않도록 key 이름을 'dislike_메뉴명'으로 다르게 설정합니다.
        if st.button(dislike_label, key=f"dislike_{menu}", use_container_width=True):
            st.session_state.dislikes[menu] += 1
            if hasattr(st, "rerun"):
                st.rerun()
            else:
                st.experimental_rerun()

st.markdown("---")

# 7. 하단에 전체 따봉 및 싫어요 합계를 보여줍니다.
total_likes = sum(st.session_state.likes.values())
total_dislikes = sum(st.session_state.dislikes.values())
st.caption(f"현재까지 총 👍 {total_likes}개, 👎 {total_dislikes}개가 눌렸습니다.")
