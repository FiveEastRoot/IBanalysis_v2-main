import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from .visualization import render_chart_and_table, render_insight_card, _sanitize_dataframe_for_streamlit


def render_basic_dashboard(df: pd.DataFrame):
    if df is None or df.empty:
        st.info("데이터가 비어 있습니다.")
        return

    # 간단한 요약 차트: Q 계열의 개수/응답 수를 시각화
    q_cols = [c for c in df.columns if str(c).startswith("Q")]
    if not q_cols:
        st.info("Q 계열 문항이 없어 시각화할 수 없습니다.")
        return

    counts = df[q_cols].apply(lambda s: s.dropna().shape[0])
    # 강한 가정 없이 가장 기본적인 바 차트 사용
    fig = go.Figure(go.Bar(x=counts.index, y=counts.values))
    fig.update_layout(title="기본 분석 요약: Q 계열 응답 수", yaxis_title="응답 수", xaxis_title="문항")

    render_chart_and_table(fig, None, "기본 분석 요약 (Q 계열)", key_prefix="dashboard-base")

    render_insight_card("기본 인사이트", "데이터를 빠르게 요약하고 간단한 패턴을 제공합니다.")
