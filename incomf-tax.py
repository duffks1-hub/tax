# app.py
import streamlit as st
import pandas as pd

st.set_page_config(page_title="세무 데이터 샘플", layout="centered")

# 1) 제목(title)
st.title("세무 데이터 샘플 앱")

# 2) 설명(description)
st.write(
    """
    이 앱은 소득 수준에 따라 세금을 계산한 **샘플 테이블**을 보여줍니다.  
    구간별 세율: 저소득층 5%, 중간소득층 25%, 고소득층 50%.
    """
)

# 3) 샘플 데이터 생성 및 테이블 표시
sample_incomes = [1500, 2000, 3200, 4800, 5200]

def classify_and_tax(income: int):
    if income <= 2000:
        level, rate = "저소득층", 0.05
    elif income <= 5000:
        level, rate = "중간소득층", 0.25
    else:
        level, rate = "고소득층", 0.50
    return level, rate, income * rate

rows = []
for inc in sample_incomes:
    level, rate, tax = classify_and_tax(inc)
    rows.append(
        {
            "소득(income)": inc,
            "소득 수준(level)": level,
            "세율(rate)": f"{int(rate*100)}%",
            "세금(tax)": round(tax, 2),
            "세후 금액(after_tax)": round(inc - tax, 2),
        }
    )

df = pd.DataFrame(rows)
st.dataframe(df, use_container_width=True)
