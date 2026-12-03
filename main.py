import streamlit as st

# 1. 웹 페이지의 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱", layout="centered")

# 2. 제목 및 안내 문구
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("맛있었던 메뉴에는 따봉(👍)을, 아쉬웠던 메뉴에는 싫어요(👎)를 눌러주세요! (인기순 자동 정렬)")
st.markdown("---")

# 3. 메뉴별 음식 이미지 생성 함수 (스트림릿 클라우드에서 절대 깨지지 않는 SVG 이미지)
# ※ 실제 급식 사진으로 바꾸고 싶다면 아래 menu_images 딕셔너리에
#    "친환경잡곡밥": "https://이미지주소.jpg" 또는 "images/rice.jpg" 처럼 적어주시면 됩니다!
def make_food_image(bg_color, emoji, sub_text):
    svg = f"""
    <svg xmlns="http://www.w3.org/2000/svg" width="80" height="80" viewBox="0 0 80 80">
        <rect width="80" height="80" rx="16" fill="{bg_color}"/>
        <text x="50%" y="48%" dominant-baseline="middle" text-anchor="middle" font-size="38">{emoji}</text>
        <text x="50%" y="82%" dominant-baseline="middle" text-anchor="middle" font-size="11" font-family="sans-serif" fill="#444444" font-weight="bold">{sub_text}</text>
    </svg>
    """
    return f"data:image/svg+xml;utf8,{svg.strip()}"

# 4. 오늘의 급식 메뉴 목록 및 메뉴별 이미지 연결
menu_list = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

menu_images = {
    "친환경잡곡밥": make_food_image("#F3E5F5", "🍚", "잡곡밥"),
    "꿀호떡": make_food_image("#FFF8E1", "🥞", "꿀호떡"),
    "설렁탕": make_food_image("#EFEBE9", "🍲", "설렁탕"),
    "고등어무조림": make_food_image("#E1F5FE", "🐟", "고등어"),
    "시금치나물": make_food_image("#E8F5E9", "🥬", "시금치"),
    "미트볼데리야끼볶음": make_food_image("#FBE9E7", "🧆", "미트볼"),
    "배추김치": make_food_image("#FFEBEE", "🌶️", "배추김치"),
}

# 5. 메뉴별 좋아요(따봉) 수 저장 공간 초기화
if
