import streamlit as st
import pandas_datareader.data as web
import datetime

# 1. 페이지 설정
st.set_page_config(page_title="장단기 금리차 대시보드", layout="wide")

st.title("📉 미국 장단기 금리차 (10Y - 2Y)")
st.markdown("""
이 차트는 **미국 10년물 국채 금리**에서 **2년물 국채 금리**를 뺀 값입니다.
* **0보다 위 (양수):** 정상적인 시장 상황
* **0보다 아래 (음수):** **금리 역전** (경기 침체 위험 신호)
""")

# 2. 데이터 가져오기 (FRED: 미 연준 데이터베이스 사용)
# 'T10Y2Y'는 FRED에서 제공하는 10년-2년 금리차 공식 코드입니다.
start_date = datetime.datetime(2000, 1, 1)
end_date = datetime.datetime.now()

try:
    df = web.DataReader('T10Y2Y', 'fred', start_date, end_date)

    # 3. 최근 데이터 보여주기
    latest_val = df['T10Y2Y'].iloc[-1]
    st.metric(label="현재 금리차 (Spread)", value=f"{latest_val:.2f}p")

    # 4. 차트 그리기
    # 0을 기준으로 빨간선(기준선)을 추가하여 시각화
    st.line_chart(df)
    
    # 0 이하인 구간(역전 구간)에 대한 설명
    if latest_val < 0:
        st.error("⚠️ 현재 금리가 역전된 상태입니다! (경기 침체 주의)")
    else:
        st.success("✅ 현재 정상 범위에 있습니다.")

except Exception as e:
    st.error(f"데이터를 가져오는 중 오류가 발생했습니다: {e}")