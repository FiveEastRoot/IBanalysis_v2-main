import pandas as pd
import plotly.graph_objects as go
import streamlit as st


def _sanitize_dataframe_for_streamlit(df: pd.DataFrame) -> pd.DataFrame:
    df2 = df.copy()
    for col in df2.select_dtypes(include=["object"]).columns:
        df2[col] = df2[col].astype(str)
    return df2


def render_chart_and_table(bar, table, title, key_prefix: str = ""):
    if bar is not None:
        st.plotly_chart(bar, use_container_width=True, key=f"{key_prefix}-bar-{title}")
    if isinstance(table, go.Figure):
        st.plotly_chart(table, use_container_width=True, key=f"{key_prefix}-tbl-fig-{title}")
    elif isinstance(table, pd.DataFrame):
        try:
            safe_tbl = _sanitize_dataframe_for_streamlit(table)
            st.dataframe(safe_tbl, key=f"{key_prefix}-tbl-df-{title}")
        except Exception as e:
            st.error(f"테이블 렌더링 실패: {e}")
    elif table is not None:
        st.write(table, key=f"{key_prefix}-tbl-raw-{title}")


def show_table(df: pd.DataFrame, caption: str):
    st.dataframe(_sanitize_dataframe_for_streamlit(df), caption=caption if hasattr(st, 'caption') else None)


def render_insight_card(title: str, content: str, key: str = None):
    if content is None:
        content = "(내용 없음)"
    content = str(content)
    content_html = content.replace("~", "-").replace("\n", "<br>")
    html = f"""
    <div style=\"border:1px solid #e2e8f0; border-radius:12px; padding:16px; margin-bottom:16px; background: #ffffff; box-shadow: 0 8px 24px rgba(0,0,0,0.04); font-family: system-ui;\">
        <h4 style=\"margin:0 0 8px 0; font-size:1.1rem;\">{title}</h4>
        <div style=\"font-size:0.95em; line-height:1.4em;\">{content_html}</div>
    </div>
    """
    try:
        from streamlit.components.v1 import html as st_html
        st_html(html, height=200, key=key or title)
    except Exception:
        st.markdown(f"**{title}**\n\n{content}")
