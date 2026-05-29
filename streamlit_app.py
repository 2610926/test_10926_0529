import streamlit as st

# 1. 페이지 설정
st.set_page_config(page_title="디지털 자판기", page_icon="🥤", layout="centered")

# 2. 세션 상태(Session State) 초기화 (앱이 새로고침되어도 데이터 유지)
if "balance" not in st.session_state:
    st.session_state.balance = 0

if "inventory" not in st.session_state:
    st.session_state.inventory = {
        "콜라 🥤": {"price": 1200, "stock": 5},
        "사이다 🍏": {"price": 1100, "stock": 3},
        "포카리 💧": {"price": 1500, "stock": 4},
        "캔커피 ☕": {"price": 900, "stock": 8},
    }

if "history" not in st.session_state:
    st.session_state.history = []

# 타이틀 및 소개
st.title("🥤 Streamlit 미니 자판기")
st.write("돈을 넣고 원하는 음료수를 선택하세요!")



# 3. 금액 투입 섹션
st.subheader("💵 1. 금액 투입")
col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("+ 100원"):
        st.session_state.balance += 100
with col2:
    if st.button("+ 500원"):
        st.session_state.balance += 500
with col3:
    if st.button("+ 1,000원"):
        st.session_state.balance += 1000
with col4:
    if st.button("반환 하기", type="primary"):
        if st.session_state.balance > 0:
            st.success(f"잔돈 {st.session_state.balance}원이 반환되었습니다! 💰")
            st.session_state.balance = 0
        else:
            st.warning("반환할 금액이 없습니다.")

# 현재 잔액 표시
st.metric(label="현재 투입 금액", value=f"{st.session_state.balance:,} 원")



# 4. 상품 판매 섹션
st.subheader("🛒 2. 음료수 선택")

# 2열 레이아웃으로 상품 배치
item_cols = st.columns(2)

for idx, (item_name, info) in enumerate(st.session_state.inventory.items()):
    # 왼쪽, 오른쪽 열에 번갈아가며 배치
    with item_cols[idx % 2]:
        st.info(f"**{item_name}**\n\n가격: {info['price']:,}원 | 재고: {info['stock']}개")
        
        # 구매 가능 조건 체크
        can_buy = st.session_state.balance >= info['price'] and info['stock'] > 0
        
        # 구매 버튼
        if st.button(f"{item_name} 구매하기", key=item_name, disabled=not can_buy):
            st.session_state.balance -= info['price']
            st.session_state.inventory[item_name]['stock'] -= 1
            st.session_state.history.insert(0, f"{item_name} 구매 완료! (잔액: {st.session_state.balance:,}원)")
            st.rerun() # 화면 즉시 갱신



# 5. 구매 로그 / 영수증 섹션
if st.session_state.history:
    st.subheader("📜 3. 구매 내역")
    for log in st.session_state.history[:5]: # 최근 5개만 표시
        st.write(f"- {log}")