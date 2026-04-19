import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

st.title("산점도 활용하기 프로그램")
st.write("CSV 데이터를 불러와 두 변수의 관계를 산점도로 확인합니다.")

uploaded_file = st.file_uploader("CSV 파일 업로드", type=["csv"])
default_path = "6주차_실습4.csv"

def load_data(file):
    return pd.read_csv(file)

if uploaded_file is not None:
    df = load_data(uploaded_file)
else:
    try:
        df = load_data(default_path)
    except:
        st.warning("CSV 파일을 업로드하거나 6주차_실습4.csv 파일을 같은 폴더에 두세요.")
        st.stop()

st.subheader("원본 데이터 확인")
st.write(df.head())

numeric_cols = df.select_dtypes(include="number").columns.tolist()

st.subheader("산점도 대상 컬럼 선택")
x_col = st.selectbox("X축 선택", numeric_cols)
y_col = st.selectbox("Y축 선택", numeric_cols)
color_col = st.selectbox("색상 구분 (선택)", [None] + df.columns.tolist())
show_line = st.checkbox("회귀선 표시", value=True)

if st.button("그래프 생성"):
    fig, ax = plt.subplots()

    if color_col is not None:
        groups = df.groupby(color_col)
        for name, group in groups:
            ax.scatter(group[x_col], group[y_col], label=str(name))
        ax.legend()
    else:
        ax.scatter(df[x_col], df[y_col])

    if show_line:
        m, b = np.polyfit(df[x_col], df[y_col], 1)
        ax.plot(df[x_col], m * df[x_col] + b)

    ax.set_xlabel(x_col)
    ax.set_ylabel(y_col)
    ax.set_title(f"{x_col}와(과) {y_col}의 관계")
    st.pyplot(fig)

    corr_value = df[x_col].corr(df[y_col])
    st.write(f"상관계수: {corr_value:.2f}")

    if corr_value > 0:
        st.write("양의 상관관계")
    elif corr_value < 0:
        st.write("음의 상관관계")
    else:
        st.write("상관관계 없음")

st.subheader("전체 변수 간 상관관계")
corr_matrix = df.corr(numeric_only=True)
st.write(corr_matrix)