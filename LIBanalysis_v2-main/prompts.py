import textwrap

# 이 모듈은 원래 app.py에 있던 프롬프트 생성 로직을 모듈화한 버전입니다.
# 각 함수는 기존 로직과 동일한 출력 포맷의 프롬프트 문자열을 반환합니다.


def prompt_radar_prompt(overall_profile: dict, combos: list) -> str:
    overall_str = ", ".join(f"{k}: {v:.1f}" for k, v in overall_profile.items())
    combo_lines = []
    for c in combos[:10]:
        prof = ", ".join(f"{k}: {v:.1f}" for k, v in c["profile"].items())
        combo_lines.append(f"{c['label']} (응답자수={c['n']}): {prof}")
    combo_str = "\n".join(combo_lines)
    prompt = f"""
전략 보고서용 - 레이더 차트 해석

입력:
- 전체 평균 중분류 만족도: {overall_str}
- 상위 10개 조합별 프로파일:
{combo_str}

요청:
1. [시각화 해석]에서 레이더 차트가 보여주는 전체 분포, 교차·중첩·극단 영역을 200자 이내로 정리.
2. 각 상위 10개 조합별로 전체 평균 대비 어떤 중분류가 강점인지 약점인지 명확하게 1줄씩 정리.
3. 조합 간 차이를 비교하면서, 이 중 어떤 조합이 가장 만족도가 높은지, 어떤 조합이 가장 불만족이 뚜렷한지 설명.
4. 관찰된 패턴 3개 도출(예: 특정 성별/연령대 그룹의 반복적 특징).
5. 전략적 시사점: 각 주요 조합명에 대해 구체적으로 어떤 전략이 필요한지 3개 이상 제안.
-은 모두 -로, 숫자 한 자리 소수, 조합명 반복, 소제목 포함, 전체 길이 1200자 내외.
"""
    return prompt.strip()


def prompt_heatmap_prompt(table_df, midcats, label_col: str = "조합") -> str:
    if table_df.empty:
        raise ValueError("table_df가 비어있습니다.")
    missing_midcats = [mc for mc in midcats if mc not in table_df.columns]
    if missing_midcats:
        raise KeyError(f"다음 중분류 컬럼이 table_df에 없습니다: {missing_midcats}")
    if label_col not in table_df.columns:
        raise KeyError(f"라벨용 컬럼 '{label_col}'이 table_df에 없습니다.")

    overall_avg = {mc: table_df[mc].mean() for mc in midcats}
    extremes = {}
    for mc in midcats:
        if table_df[mc].dropna().empty:
            continue
        highest_idx = table_df[mc].idxmax()
        lowest_idx = table_df[mc].idxmin()
        highest_row = table_df.loc[highest_idx]
        lowest_row = table_df.loc[lowest_idx]
        hi_label = highest_row[label_col]
        lo_label = lowest_row[label_col]
        hi_score = highest_row[mc]
        lo_score = lowest_row[mc]
        extremes[mc] = {
            "highest": (hi_label, hi_score),
            "lowest": (lo_label, lo_score)
        }

    combo_lines = []
    for _, r in table_df.iterrows():
        label = r[label_col]
        scores = ", ".join(f"{mc}: {r[mc]:.1f}" for mc in midcats)
        combo_lines.append(f"{label}: {scores}")
    combos_str = "\n".join(combo_lines)

    avg_str = ", ".join(f"{mc}({overall_avg[mc]:.1f}점)" for mc in midcats)

    extremes_example_lines = []
    for mc, vals in extremes.items():
        hi_name, hi_score = vals["highest"]
        lo_name, lo_score = vals["lowest"]
        extremes_example_lines.append(f"* [{mc}]  최고: {hi_name}({hi_score:.1f})  최저: {lo_name}({lo_score:.1f})")
    extremes_example_block = "\n".join(extremes_example_lines)

    prompt = f"""
전략 보고서용 - 히트맵 인사이트

입력:
- 전체 평균: {avg_str}
- 조합별 중분류 만족도 (조합명과 점수만, 응답자 수 기반 표현 금지):
{combos_str}

요청:
1. [시각화 해석]에서 히트맵의 주요 군집, 고점/저점, 조합 간 유사성·차이점을 200자 내외로 요약.
2. 각 중분류별로 전체 평균 흐름을 짚은 뒤, 실제 조합명을 써서 다음 형식으로 정리:
{extremes_example_block}
   - 절대 '응답자 X명'처럼 표현하지 말고, 입력된 정확한 조합명만 사용할 것.
3. 전체 경향 및 예외는 조합명 명시 부분을 제외하고 기존 방식대로 유지.
4. 마지막에 요약 한 문단과 조합명을 포함한 구체적 행동 권장점 3개 제시.
-은 모두 -로, 숫자는 한 자리 소수, 소제목 포함, 조합명 반복, 전체 길이 1200자 내외.
"""
    return prompt.strip()


def prompt_common_area_prompt(midcat_scores: dict, abc_df) -> str:
    midcat_str = ", ".join(f"{k}: {v:.1f}" for k, v in midcat_scores.items())
    abc_str = abc_df.to_markdown(index=False)
    prompt = f"""
설문 데이터 영역별 A/B/C 비교를 위한 프롬프트(간략화)

입력:
- 전체 중분류 평균: {midcat_str}
- ABC 비교:
{abc_str}

요청:
1. 영역별 비교 요약 2~3개
2. 영역별 강점/약점 한두 줄 정리
3. 우선순위 제안 2개
"""
    return prompt.strip()


def prompt_area_prompt(midcat_scores: dict, abc_df) -> str:
    midcat_str = ", ".join(f"{k}: {v:.1f}" for k, v in midcat_scores.items())
    abc_markdown = abc_df.to_markdown(index=False)
    prompt = f"""
설문 데이터 영역별 A/B/C 비교 요약

입력:
- 전체 평균: {midcat_str}
- ABC 평균값:
{abc_markdown}

요청:
1. 차이점 2개 제시
2. 유형별 강점/약점 한두 줄
3. 우선순위 3개 제안
"""
    return prompt.strip()


def prompt_delta_prompt(delta_df, midcats) -> str:
    rows = []
    for _, r in delta_df.iterrows():
        combo = r.name
        diffs = ", ".join(f"{mc}: {r.get(f'{mc}_delta', 0):+.1f}" for mc in midcats)
        rows.append(f"{combo}: {diffs}")
    table_str = "\n".join(rows)
    prompt = f"""
전략 보고서용 - Delta 해석

입력:
- 전체 평균 대비 조합별 중분류 편차:
{table_str}

요청:
1. 절대값 기준 큰 편차의 조합 2개를 요약
2. 조합 간 차이 비교/우선순위 제시
"""
    return prompt.strip()


def prompt_ci_prompt(subset_df, mc) -> str:
    rows = []
    for _, r in subset_df.iterrows():
        combo = r.get("조합", "")
        delta = r.get("delta", 0)
        se = r.get("se", 0)
        rows.append(f"{combo}: 편차 {delta:.1f}, 표준오차 {se:.2f}")
    table_str = "\n".join(rows)
    prompt = f"""
전략 보고서용 - '{mc}' 편차 박스플롯/신뢰도 해석

입력:
{table_str}

요청:
1. [시각화 해석]에서 이 박스플롯이 무엇을 나타내는지 설명
2. 조합별 편차/표준오차를 기반으로 강점/약점과 우선순위 제시
"""
    return prompt.strip()


def build_placeholder():
    return "PROMPT MODULE LOADED"

# alias wrappers for backward compatibility with existing app.py call sites

def build_radar_prompt(overall_profile: dict, combos: list) -> str:
    return prompt_radar_prompt(overall_profile, combos)


def build_heatmap_prompt(table_df, midcats, label_col: str = "조합") -> str:
    return prompt_heatmap_prompt(table_df, midcats, label_col)


def build_common_area_prompt(midcat_scores: dict, abc_df) -> str:
    return prompt_common_area_prompt(midcat_scores, abc_df)


def build_area_insight_prompt(midcat_scores: dict, abc_df) -> str:
    return prompt_common_area_prompt(midcat_scores, abc_df)


def build_delta_prompt(delta_df, midcats) -> str:
    return prompt_delta_prompt(delta_df, midcats)


def build_ci_prompt(subset_df, mc) -> str:
    return prompt_ci_prompt(subset_df, mc)
