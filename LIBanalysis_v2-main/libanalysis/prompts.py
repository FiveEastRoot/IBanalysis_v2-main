from .. import prompts as _root_prompts


def build_radar_prompt(overall_profile, combos):
    return _root_prompts.prompt_radar_prompt(overall_profile, combos)


def build_heatmap_prompt(table_df, midcats, label_col: str = "조합"):
    return _root_prompts.prompt_heatmap_prompt(table_df, midcats, label_col)


def build_common_area_prompt(midcat_scores, abc_df):
    return _root_prompts.prompt_common_area_prompt(midcat_scores, abc_df)


def build_area_insight_prompt(midcat_scores, abc_df):
    return _root_prompts.prompt_area_prompt(midcat_scores, abc_df)


def build_delta_prompt(delta_df, midcats):
    return _root_prompts.prompt_delta_prompt(delta_df, midcats)


def build_ci_prompt(subset_df, mc):
    return _root_prompts.prompt_ci_prompt(subset_df, mc)
