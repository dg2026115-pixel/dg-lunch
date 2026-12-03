import random
import streamlit as st

# 1. 웹 페이지 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱", layout="centered")

# 2. 급식실 테마 배경 + 따봉 솟아오르기 애니메이션 CSS 적용
st.markdown(
    """
    <style>
    /* 전체 화면 배경: 따뜻한 학교 급식실 느낌의 체크 타일 + 부드러운 크림/우드 톤 */
    .stApp {
        background-color: #FFF8E7;
        background-image: 
            linear-gradient(90deg, rgba(230, 210, 181, 0.25) 1px, transparent 1px),
            linear-gradient(rgba(230, 210, 181, 0.25) 1px, transparent 1px),
            linear-gradient(180deg, #FFFDF7 0%, #FDEBD0 100%);
        background-size: 40px 40px, 40px 40px, 100% 100%;
    }

    /* 가운데 메뉴판 영역을 깔끔한 급식실 게시판 카드처럼 꾸미기 */
    .block-container {
        background-color: rgba(255, 255, 255, 0.92);
        border-radius: 24px;
        padding: 2.5rem 2rem;
        margin-top: 2rem;
        margin-bottom: 2rem;
        box-shadow: 0 8px 24px rgba(139, 90, 43, 0.12);
        border: 3px solid #E6C79C;
    }

    /* 상단 급식실 배너 스타일 */
    .cafeteria-banner {
        background: linear-gradient(135deg, #FF9A76 0%, #FF6B6B 100%);
        color: white;
        padding: 18px 20px;
        border-radius: 16px;
        text-align: center;
        margin-bottom: 16px;
        box-shadow: 0 4px 10px rgba(255, 107, 107, 0.25);
    }
    .cafeteria-icons {
        font-size: 28px;
        letter-spacing: 8px;
        margin-bottom: 6px;
    }
    .cafeteria-title {
        font-size: 28px;
        font-weight: 800;
        margin: 0;
    }
    .cafeteria-sub {
        font-size: 14px;
        opacity: 0.95;
        margin-top: 4px;
    }

    /* 따봉 클릭 시 화면에서 솟아오르는 애니메이션 */
    @keyframes floatUpThumb {
        0% {
            transform: translateY(0) scale(0.5) rotate(-15deg);
            opacity: 0;
        }
        20% {
            opacity: 1;
            transform: translateY(-80px) scale(1.2) rotate(10deg);
        }
        80% {
            opacity: 1;
        }
        100% {
            transform: translateY(-480px) scale(0.9) rotate(-10deg);
            opacity: 0;
        }
    }

    .floating-thumb {
        position: fixed;
        bottom: 40px;
        z-index: 9999;
        pointer-events: none;
        animation: floatUpThumb 1.6s ease-out forwards;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# 3. 급식실 배식대 느낌의 상단 간판 배너
st.markdown(
    """
    <div class="cafeteria-banner">
        <div class="cafeteria-icons">🏫 🍽️ 🍱 🥛 🥄</div>
        <div class="cafeteria-title">두근두근 급식실</div>
        <div class="cafeteria-sub">오늘의 배식판 인기 투표소에 오신 것을 환영합니다!</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("맛있었던 메뉴에는 따봉(👍)을, 아쉬웠던 메뉴에는 싫어요(👎)를 눌러주세요! (인기순 자동 정렬)")
st.markdown("---")

# 4. 오늘의 급식 메뉴 목록
menu_list = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

# 5. 메뉴별 음식 이미지 카드 정보 (배경색, 아이콘, 짧은 이름)
menu_cards = {
    "친환경잡곡밥": ("#F3E5F5", "🍚", "잡곡밥"),
    "꿀호떡": ("#FFF8E1", "🥞", "꿀호떡"),
    "설렁탕": ("#EFEBE9", "🍲", "설렁탕"),
    "고등어무조림": ("#E1F5FE", "🐟", "고등어"),
    "시금치나물": ("#E8F5E9", "🥬", "시금치"),
    "미트볼데리야끼볶음": ("#FBE9E7", "🧆", "미트볼"),
    "배추김치": ("#FFEBEE", "🌶️", "배추김치"),
}

# 6. 메뉴별 좋아요(따봉) 수 및 애니메이션 상태 저장 공간 초기화
if "likes" not in st.session_state:
    st.session_state.likes = {menu: 0 for menu in menu_list}

if "thumb_burst" not in st.session_state:
    st.session_state.thumb_burst = 0

if "last_liked_menu" not in st.session_state:
    st.session_state.last_liked_menu = ""

# 7. 버튼 클릭 시 점수를 즉시 올리고 내리는 콜백 함수
def add_like(menu_name):
    st.session_state.likes[menu_name] += 1
    # 따봉 버튼을 누를 때마다 애니메이션 번호를 1씩 바꿔서 매번 새로 솟아오르게 합니다.
    st.session_state.thumb_burst += 1
    st.session_state.last_liked_menu = menu_name

def remove_like(menu_name):
    st.session_state.likes[menu_name] = max(0, st.session_state.likes[menu_name] - 1)
    st.session_state.last_liked_menu = ""

# 8. 방금 따봉을 눌렀다면 화면 곳곳에서 따봉(👍) 여러 개가 솟아오르게 출력
if st.session_state.last_liked_menu:
    burst_id = st.session_state.thumb_burst
    thumbs_html = ""
    icons = ["👍", "👍", "👍", "✨", "💛"]
    for i in range(7):
        left_pos = random.randint(15, 82)  # 화면 가로 15% ~ 82% 사이 랜덤 위치
        delay = round(i * 0.08, 2)         # 순차적으로 팡팡 터지도록 시간차 부여
        size = random.randint(32, 52)      # 다양한 크기의 따봉
        icon = random.choice(icons)
        thumbs_html += (
            f'<div id="thumb_{burst_id}_{i}" class="floating-thumb" '
            f'style="left:{left_pos}%; animation-delay:{delay}s; font-size:{size}px;">'
            f'{icon}</div>'
        )
    st.markdown(thumbs_html, unsafe_allow_html=True)
    # 한 번 애니메이션을 보여준 뒤 초기화 (싫어요를 누르거나 새로고침할 때 다시 안 뜨도록)
    st.session_state.last_liked_menu = ""

# 9. 좋아요가 높은 순서대로 메뉴 정렬
def get_likes(menu_name):
    return st.session_state.likes.get(menu_name, 0)

sorted_menu_list = sorted(menu_list, key=get_likes, reverse=True)
max_likes = max(st.session_state.likes.values())

# 10. 정렬된 순서대로 화면에 [음식 카드 | 메뉴 이름 | 따봉 버튼 | 싫어요 버튼] 배치
for menu in sorted_menu_list:
    current_likes = st.session_state.likes[menu]
    crown = " 👑" if max_likes > 0 and current_likes == max_likes else ""
    bg_color, emoji, short_name = menu_cards[menu]

    col_img, col_name, col_like, col_dislike = st.columns([2, 4, 2, 2])

    with col_img:
        st.markdown(
            f'<div style="width:60px;height:60px;background-color:{bg_color};border-radius:12px;text-align:center;padding-top:6px;margin-bottom:8px;border:1px solid rgba(0,0,0,0.06);">'
            f'<div style="font-size:24px;line-height:1.2;">{emoji}</div>'
            f'<div style="font-size:10px;font-weight:bold;color:#333;">{short_name}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    with col_name:
        st.markdown(f"#### {menu}{crown
