"""LIBanalysis consolidated package namespace."""

from .llm_utils import chat_completion as chat_completion
from .prompts import (
    build_radar_prompt,
    build_heatmap_prompt,
    build_common_area_prompt,
    build_area_insight_prompt,
    build_delta_prompt,
    build_ci_prompt,
)

__all__ = [
    'chat_completion',
    'build_radar_prompt',
    'build_heatmap_prompt',
    'build_common_area_prompt',
    'build_area_insight_prompt',
    'build_delta_prompt',
    'build_ci_prompt',
]
