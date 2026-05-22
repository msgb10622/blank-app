import streamlit as st

# 앱 제목 설정
st.title("📦 배송비 안내 프로그램")
st.markdown("---")

# 1. 사용자 입력 받기 (라디오 버튼과 숫자 입력창 활용)
member = st.radio(
    "정기 회원입니까?",
    options=["예 (y)", "아니오 (n)"],
    index=1  # 기본값은 '아니오'로 설정
)

total = st.number_input(
    "주문 금액은 얼마입니까? (원)", 
    min_value=0, 
    value=0, 
    step=1000
)

st.markdown("---")

# 2. 배송비 조건문 처리 및 결과 출력
# 버튼을 누르면 계산이 시작되도록 설정
if st.button("결제 금액 계산하기"):
    
    if member == "예 (y)":
        st.success("🎉 정기회원으로 배송비가 면제됩니다.")
        # 정기 회원은 total 변동 없음
    else:
        st.info("🚚 배송비 3천원이 부과됩니다.")
        total += 3000  # 일반 회원에게만 배송비 3000원 추가

    # 최종 금액 출력 (가독성을 위해 천 단위 콤마 추가)
    st.subheader(f"💰 총 결제 금액: {total:,}원")