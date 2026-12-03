import streamlit as st

# 1. 웹 페이지 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱", layout="centered")

# 2. 급식실 테마 배경 CSS 적용
# - 전체 배경: 학교 급식실 벽면 타일 격자 + 따뜻한 크림/우드 그라데이션
# - 가운데 영역: 글자와 버튼이 선명하게 보이도록 급식실 메뉴판 카드 디자인 적용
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
        background-color: rgba(255, 255, 255, 0.94);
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
    </style>
    """,
    unsafe_allow_html=True,
)

# 3. 상단 급식실 배식대 간판 배너
st.markdown(
