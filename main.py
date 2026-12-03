import streamlit as st

# 1. 웹 페이지의 기본 설정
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

# 4. 메뉴별 음식 이미지(아이콘 카드) 정보
# (배경색, 음식 아이콘, 짧은 이름)
menu_cards = {
    "친환경잡곡밥": ("#F3E5F5", "🍚", "잡곡밥"),
    "꿀호떡": ("#FFF8E1", "🥞", "꿀호떡"),
    "설렁탕": ("#EFEBE9", "🍲", "설렁탕"),
    "고등어무조림": ("#E1F5FE", "🐟", "고등어"),
    "시금치나물": ("#E8F5E9", "🥬", "시금치"),
    "미트볼데리야끼볶음": ("#FBE9E7", "🧆", "미트볼"),
    "배추김치": ("#FFEBEE", "🌶️", "배추김치"),
}

# 5. 메뉴별 좋아요(따봉) 수 저장 공간 초기화
if "likes" not in st.session_state:
    st.session_state.likes = {menu: 0 for menu in menu_list}

# 6. 버튼 클릭 시 점수를 안전하게 올리고 내리는 콜백 함수
def add_like(menu_name):
    st.session_state.likes[menu_name] += 1

def remove_like(menu_name):
    st.session_state.likes[menu_name] = max(0, st.session_state.likes[menu_name] - 1)

# 7. 좋아요가 높은 순서대로 메뉴 정렬
def get_likes(menu_name):
    return st.session_state.likes.get(menu_name, 0)

sorted_menu_list = sorted(menu_list, key=get_likes, reverse=True)

# 8. 현재 가장 높은 따봉 개수 확인
max_likes = max(st.session_state.likes.values())

# 9. 정렬된 순서대로 화면에 [음식 카드 | 메뉴 이름 | 따봉 버튼 | 싫어요 버튼] 배치
for menu in sorted_menu_list:
    current_likes = st.session_state.likes[menu]
    crown = " 👑" if max_likes > 0 and current_likes == max_likes else ""
    bg_color, emoji, short_name = menu_cards[menu]

    # 화면을 가로로 4칸(이미지 카드 1.5 : 메뉴 이름 4.5 : 따봉 2 : 싫어요 2)으로 나눕니다.
    col_img, col_name, col_like, col_dislike = st.columns([1.5, 4.5, 2, 2])

    # 첫 번째 칸: 어떤 버전에서도 에러가 나지 않는 둥근 음식 이미지 카드
    with col_img:
        card_html = f"""
        <div style="
            width: 64px;
            height:
