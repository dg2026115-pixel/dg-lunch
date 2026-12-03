import streamlit as st

# 1. 웹 페이지의 기본 설정(브라우저 탭 제목, 레이아웃 등)을 지정합니다.
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱", layout="centered")

# 2. 앱의 메인 제목과 날짜 소제목을 화면에 표시합니다.
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("맛있었던 메뉴에는 따봉(👍)을, 아쉬웠던 메뉴에는 싫어요(👎)를 눌러주세요! (인기순 자동 정렬)")
st.markdown("---")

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

# 4. 메뉴별 좋아요(따봉) 수를 저장할 공간을 만듭니다.
if "likes" not in st.session_state:
    st.session_state.likes = {menu: 0 for menu in menu_list}

# 5. 현재 가장 높은 따봉 개수를 찾습니다.
max_likes = max(st.session_state.likes.values())

# 6. 좋아요(따봉) 수가 높은 순서대로 메뉴 목록을 정렬합니다.
# key=lambda x: st.session_state.likes[x] 는 각 메뉴의 따봉 개수를 기준으로 삼겠다는 뜻입니다.
# reverse=True 는 큰 숫자부터(내림차순으로) 정렬하겠다는 뜻입니다.
sorted_menu_list = sorted(
    menu_list,
    key=lambda x: st.session_state.likes[x],
    reverse=True
)

# 7. 정렬된 메뉴 목록을 하나씩 꺼내어 화면에 줄 단위로 배치합니다.
for menu in sorted_menu_list:
    # 현재 메뉴의 좋아요 개수를 가져옵니다.
    current_likes = st.session_state.likes[menu]

    # 따봉이 1개 이상 눌렸고, 현재 메뉴의 따봉 수가 최고 점수와 같다면 왕관(👑)을 붙입니다.
    crown = " 👑" if max_likes > 0 and current_likes == max_likes else ""

    # 화면을 가로로 3칸(메뉴 이름 6 : 따봉 버튼 2 : 싫어요 버튼 2 비율)으로 나눕니다.
    col1, col2, col3 = st.columns([6, 2, 2])

    # 첫 번째 칸(col1): 메뉴 이름과 1등 왕관 표시
    with col1:
        st.markdown(f"#### 🍽️ {menu}{crown}")

    # 두 번째 칸(col2): 따봉 버튼 (숫자 표시 + 클릭 시 1 증가)
    with col2:
        if st.button(f"👍 {current_likes}", key=f"like_{menu}"):
            st.session_state.likes[menu] += 1
            if hasattr(st, "rerun"):
                st.rerun()
            else:
                st.experimental_rerun()

    # 세 번째 칸(col3): 싫어요 버튼 (숫자 표시 없음 + 클릭 시 좋아요 수 1 감소)
    with col3:
        if st.button("👎", key=f"dislike_{menu}"):
            # 좋아요 숫자를 1 줄입니다. (0보다 아래로 내려가지 않도록 max(0, ...) 사용)
            st.session_state.likes[menu] = max(0, st.session_state.likes[menu] - 1)
            if hasattr(st, "rerun"):
                st.rerun()
            else:
                st.experimental_rerun()

st.markdown("---")

# 8. 하단에 전체 따봉 합계를 보여줍니다.
total_likes = sum(st.session_state.likes.values
