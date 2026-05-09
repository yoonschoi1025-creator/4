import streamlit as st
import random
import time

# 1. 페이지 기본 설정
st.set_page_config(page_title="Pastel OOTD", layout="centered")

# 2. 감각적인 파스텔 디자인 및 애니메이션 주입 (CSS)
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Pretendard:wght@300;600&display=swap');

    /* 전체 배경: 부드러운 파스텔 그라데이션 */
    .stApp {
        background: linear-gradient(135deg, #fdfcfb 0%, #e2d1c3 100%);
        font-family: 'Pretendard', sans-serif;
    }

    /* 카드 애니메이션: 아래에서 위로 스르륵 */
    @keyframes slideIn {
        from { opacity: 0; transform: translateY(30px); }
        to { opacity: 1; transform: translateY(0); }
    }

    /* 의류 아이템 카드 */
    .ootd-container {
        display: flex;
        flex-direction: column;
        gap: 20px;
        animation: slideIn 1s ease-out;
    }

    .item-card {
        background: rgba(255, 255, 255, 0.7);
        backdrop-filter: blur(10px);
        border-radius: 25px;
        padding: 25px;
        border: 1px solid rgba(255, 255, 255, 0.5);
        display: flex;
        align-items: center;
        gap: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.03);
        transition: transform 0.3s ease;
    }

    .item-card:hover {
        transform: scale(1.02);
        background: rgba(255, 255, 255, 0.9);
    }

    .image-box {
        width: 100px;
        height: 100px;
        border-radius: 20px;
        overflow: hidden;
        background-color: #f0f0f0;
    }

    .image-box img {
        width: 100%;
        height: 100%;
        object-fit: cover;
    }

    .text-content {
        text-align: left;
    }

    .category { color: #b5a4a3; font-size: 0.8rem; font-weight: 600; text-transform: uppercase; }
    .item-name { color: #5a5a5a; font-size: 1.3rem; font-weight: 600; }

    /* 버튼 스타일링 */
    .stButton > button {
        background: linear-gradient(to right, #ff9a9e 0%, #fecfef 99%, #fecfef 100%);
        border: none;
        color: white;
        padding: 15px 30px;
        border-radius: 50px;
        font-weight: 600;
        width: 100%;
        transition: 0.5s;
        box-shadow: 0 4px 15px rgba(255, 154, 158, 0.3);
    }
    </style>
    """, unsafe_allow_html=True)

# 3. 코디 데이터셋 (이미지는 감성적인 Unsplash placeholder 사용)
ootd_data = {
    "상의": [
        {"name": "부드러운 크림색 가디건", "url": "https://images.unsplash.com/photo-1620799140408-edc6dcb6d633?q=80&w=200&h=200&auto=format&fit=crop"},
        {"name": "하늘색 옥스포드 셔츠", "url": "https://images.unsplash.com/photo-1596755094514-f87e34085b2c?q=80&w=200&h=200&auto=format&fit=crop"},
        {"name": "파스텔 핑크 오버핏 맨투맨", "url": "https://images.unsplash.com/photo-1556
