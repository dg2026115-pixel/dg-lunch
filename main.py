import streamlit as st

# 1. 웹 페이지 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱", layout="centered")

# 2. 제목 및 안내 문구
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("맛있었던 메뉴에는 따봉(👍)을, 아쉬웠던 메뉴에는 싫어요(👎)를 눌러주세요! (인기순 자동 정렬)")
st.markdown("---")

# 3. 오늘의 급식 메뉴 목록
menu_list = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

# 4. 메뉴별 좋아요(따봉) 수 저장 공간 초기화
if "likes" not in st.session_state:
    st.session_state.likes = {menu: 0 for menu in menu_list}

# 5. 정렬 기준을 알려주는 안전한 함수 (에러 방지용)
def get_likes(menu_name):
    return st.session_state.likes.get(menu_name, 0)

# 6. 좋아요가 높은 순서대로 메뉴 정렬
sorted_menu_list = sorted(menu_list, key=get_likes, reverse=True)

# 7. 현재 가장 높은 따봉 개수 확인
max_likes = max(st.session_state.likes.values())

# 8. 정렬된 순서대로 화면에 메뉴와 버튼 그리기
for menu in sorted_menu_list:
    current_likes = st.session_state.likes[menu]
    crown = " 👑" if max_likes > 0 and current_likes == max_likes else ""

    col1, col2, col3 = st.columns([6, 2, 2])

    with col1:
        st.markdown(f"#### 🍽️ {menu}{crown}")

    with col2:
        # 따봉 버튼: 누르면 점수 1 증가
        if st.button(f"👍 {current_likes}", key=f"like_{menu}"):
            st.session_state.likes[menu] += 1

    with col3:
        # 싫어요 버튼: 누르면 점수 1 감소 (0 미만으로는 안 내려감)
        if st.button("👎", key=f"dislike_{menu}"):
            st.session_state.likes[menu] = max(0, st.session_state.likes[menu] - 1)

st.markdown("---")

# 9. 하단 전체 합계 표시
total_likes = sum(st.session_state.likes.values())
st.caption(f"현재 총 점수(따봉 합계): 👍 {total_likes}점")
