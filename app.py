import streamlit as st
import pandas as pd

st.title("헬스인 생존연구소")
st.header("닭가슴살 가성비 비교")

tab1, tab2, tab3 = st.tabs(["냉동보관", "실온보관", "음식 비교"])

with tab1:
    df = pd.read_csv("냉동닭가슴살비교.csv", encoding="cp949")

    st.subheader("냉동 닭가슴살 비교")
    st.dataframe(df)

    st.subheader("단백질 1g당 가격")
    st.bar_chart(df.set_index("브랜드")["단백질1g당가격"])

with tab2:
    df = pd.read_csv("실온닭가슴살비교.csv", encoding="utf-8-sig")

    st.subheader("실온보관 닭가슴살 비교")
    st.dataframe(df)

    st.subheader("단백질 1g당 가격")
    st.bar_chart(df.set_index("브랜드")["단백질1g당가격"])

with tab3:

    df = pd.read_csv("protein_analysis.csv", encoding="cp949")

    st.subheader("음식별 단백질 함량 비교")

    st.dataframe(df)

    st.bar_chart(
        df.set_index("음식")["단백질"]
    )

    st.subheader("단백질 1g당 가격 비교")

    st.bar_chart(
        df.set_index("음식")["단백질1g당가격"]
    )

    best = df.loc[df["단백질1g당가격"].idxmin()]

    st.success(
        f"가성비 1위: {best['음식']} (단백질 1g당 {best['단백질1g당가격']}원)"
    )