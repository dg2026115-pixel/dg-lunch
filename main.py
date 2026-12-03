import random
import streamlit as st

# 1. 웹 페이지 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱", layout="centered")

# 2. 급식실 테마 배경 + 따봉 솟아오르기 애니메이션 CSS 적용
st.markdown(
    """
    <style>
    .stApp {
        background-color: #FFF8E7;
        background-image: 
            linear-gradient(90deg, rgba(230, 210, 181, 0.25) 1px, transparent 1px),
            linear-gradient(rgba(230, 210, 181, 0.25) 1px, transparent 1px),
            linear-gradient(180deg, #FFFDF7 0%, #FDEBD0 100%);
        background-size: 40px 40px, 40px 40px, 100% 100%;
    }
    .block-container {
        background-color: rgba(255, 255, 255, 0.92);
        border-radius: 24px;
        padding: 2.5rem 2rem;
        margin-top: 2rem;
        margin-bottom: 2rem;
        box-shadow: 0 8px 24px rgba(139, 90, 43, 0.12);
        border: 3px solid #E6C79C;
    }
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

# 5. 메뉴별 음식 이미지 카드 정보
menu_cards = {
    "친환경잡곡밥": ("#F3E5F5", "🍚", "잡곡밥"),
    "꿀호떡": ("#FFF8E1", "🥞", "꿀호떡"),
    "설렁탕": ("#EFEBE9", "🍲", "설렁탕"),
    "고등어무조림": ("#E1F5FE", "🐟", "고등어"),
    "시금치나물": ("#E8F5E9", "🥬", "시금치"),
    "미트볼데리야끼볶음": ("#FBE9E7", "🧆", "미트볼"),
    "배추김치": ("#FFEBEE", "🌶️", "배추김치"),
}

# 6. 상태 저장 공간 초기화
if "likes
