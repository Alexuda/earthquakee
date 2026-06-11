import streamlit as st
import pandas as pd

# (주의) scaler와 model 객체는 이 코드 위쪽에서 이미 로드되어 있어야 합니다.
# 예: scaler = joblib.load('scaler.pkl') / model = joblib.load('model.pkl')

# 1. 웹 페이지 제목 설정
st.title("🏥 환자 군집(Cluster) 예측 시스템")
st.write("환자의 정보를 입력하면 어떤 군집에 속하는지 예측합니다.")

st.divider() # 구분선

# 2. 사용자 입력 받기 (사이드바 또는 메인 화면에 배치 가능)
st.subheader("👤 환자 정보 입력")

col1, col2, col3 = st.columns(3)

with col1:
    # 소수점 입력이 가능하도록 float 형태로 설정
    age = st.number_input("나이 입력", min_value=0.0, max_value=120.0, value=30.0, step=1.0)

with col2:
    smoke = st.number_input("음주량 입력", min_value=0.0, max_value=10.0, value=0.0, step=0.1)

with col3:
    drunk = st.number_input("흡연량 입력", min_value=0.0, max_value=10.0, value=0.0, step=0.1)


# 3. 예측 버튼 및 결과 출력
st.divider()

if st.button("🔮 군집 예측하기", type="primary"):
    # 입력된 데이터로 데이터프레임 생성
    new_patient = pd.DataFrame([[age, smoke, drunk]], columns=['나이', '음주량', '흡연량'])
    
    # 데이터 스케일링 및 예측
    new_patient_scaled = scaler.transform(new_patient)
    pred_cluster = model.predict(new_patient_scaled)
    
    # 결과 출력 (시각적인 효과를 위해 st.success 활용)
    st.success(f"결과: 이 환자는 **{pred_cluster[0]}번 군집**에 속합니다.")
