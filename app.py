import streamlit as st
import pandas as pd
import os

# [참고] scaler와 model 객체는 이 코드 위쪽에서 로드되어야 합니다.
# import joblib
# scaler = joblib.load('scaler.pkl')
# model = joblib.load('model.pkl')

# 리눅스 서버용 나눔 폰트 설정 (CSS 주입 방식)
# packages.txt를 통해 설치된 fonts-nanum을 스트림릿 웹 페이지 전체에 적용합니다.
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Nanum+Gothic:wght@400;700&display=swap');
    html, body, [class*="css"]  {
        font-family: 'Nanum Gothic', sans-serif !important;
    }
    </style>
""", unsafe_allow_html=True)


# 1. 웹 페이지 제목 설정
st.title("🏥 환자 군집(Cluster) 예측 시스템")
st.write("환자의 정보를 입력하면 어떤 군집에 속하는지 예측합니다.")

st.divider() # 구분선


# 2. 사용자 입력 받기
st.subheader("👤 환자 정보 입력")

col1, col2, col3 = st.columns(3)

with col1:
    # 소수점 입력이 가능하도록 float 형태로 설정
    age = st.number_input("나이 입력", min_value=0.0, max_value=120.0, value=30.0, step=1.0)

with col2:
    # 기존 코드의 변수 매칭 보정 (음주량)
    drinking_amount = st.number_input("음주량 입력", min_value=0.0, max_value=10.0, value=0.0, step=0.1)

with col3:
    # 기존 코드의 변수 매칭 보정 (흡연량)
    smoking_amount = st.number_input("흡연량 입력", min_value=0.0, max_value=10.0, value=0.0, step=0.1)


# 3. 예측 버튼 및 결과 출력
st.divider()

if st.button("🔮 군집 예측하기", type="primary"):
    # 입력된 데이터로 데이터프레임 생성 (학습할 때 사용한 컬럼명과 일치해야 합니다)
    new_patient = pd.DataFrame(
        [[age, drinking_amount, smoking_amount]], 
        columns=['나이', '음주량', '흡연량']
    )
    
    try:
        # 데이터 스케일링 및 예측
        new_patient_scaled = scaler.transform(new_patient)
        pred_cluster = model.predict(new_patient_scaled)
        
        # 결과 출력 (시각적인 효과를 위해 st.success 활용)
        st.success(f"🎉 결과: 이 환자는 **{pred_cluster[0]}번 군집**에 속합니다.")
    
    except NameError:
        st.error("⚠️ 에러: `scaler` 또는 `model` 객체가 정의되지 않았습니다. 코드 상단에서 모델을 로드해주세요.")
