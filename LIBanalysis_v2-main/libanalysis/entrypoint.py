import pandas as pd

from .dashboard import render_basic_dashboard


def run_dashboard_from_df(df: pd.DataFrame) -> None:
    render_basic_dashboard(df)
