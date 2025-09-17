import pandas as pd
import streamlit as st
import logging

from libanalysis.entrypoint import run_dashboard_from_df

logging.basicConfig(level=logging.INFO)


def main():
    st.title("LIBanalysis 대시보드 (라이브러리 모듈)" )
    uploaded = st.file_uploader("📂 엑셀(.xlsx) 파일 업로드", type=["xlsx"])
    if not uploaded:
        st.info("데이터 파일을 업로드해 주세요.")
        st.stop()
    try:
        df = pd.read_excel(uploaded)
    except Exception as e:
        st.error(f"데이터 읽기 실패: {e}")
        st.stop()

    run_dashboard_from_df(df)


if __name__ == '__main__':
    main()
