import streamlit as st

# 1. 앱 타이틀 및 헤더 설정
st.set_page_config(page_title="msgb cafe", page_icon="☕", layout="centered")

st.title('☕ msgb cafe 키오스크')
st.write('========================================')

# 2. 메뉴 및 가격 데이터
menu = ['1.아메리카노', '2.카페라떼', '3.바닐라라떼', '4.딸기라떼']
price = [4000, 5000, 5500, 6000]

# 3. UI 입력 컴포넌트
# 숫자를 직접 입력하는 대신, 드롭다운 박스로 메뉴를 안전하게 선택하도록 변경했습니다.
selected_item = st.selectbox('메뉴를 선택해 주세요:', menu)

# 수량 입력 (최소값 1, 기본값 1, 1씩 증가)
count = st.number_input('수량을 입력하세요:', min_value=1, value=1, step=1)

st.write('========================================')

# 4. 주문 처리 로직 (버튼 클릭 시 실행)
if st.button('🛒 주문하기'):
    # 선택한 메뉴의 인덱스 번호 가져오기
    idx = menu.index(selected_item)
    total_price = count * price[idx]
    
    # 결과 출력 (천 단위 쉼표 표기 추가)
    st.success(f'🎉 선택하신 메뉴는 **{selected_item}** 입니다.')
    st.info(f'💰 결제금액은 **{total_price:,}원** 입니다.')
    
    st.balloons() # 주문 성공 축하 애니메이션효과!
    st.write('**msgb 카페를 이용해 주셔서 감사합니다.** 🙏')