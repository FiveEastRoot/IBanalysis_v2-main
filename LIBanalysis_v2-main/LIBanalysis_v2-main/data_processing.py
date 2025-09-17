import re

# 중분류 매핑/문항 맵은 프로젝트에서 사용되던 상수들을 모듈화 차원에서 재정의합니다.
KDC_KEYWORD_MAP = {
    '000 총류': ["백과사전", "도서관", "독서", "문헌정보", "기록", "출판", "서지"],
    '100 철학': ["철학", "명상", "윤리", "논리학", "심리학"],
    '200 종교': ["종교", "기독교", "불교", "천주교", "신화", "신앙", "종교학"],
    '300 사회과학': ["사회", "정치", "경제", "법률", "행정", "교육", "복지", "여성", "노인", "육아", "아동복지", "사회문제", "노동", "환경문제", "인권"],
    '400 자연과학': ["수학", "물리", "화학", "생물", "지구과학", "과학", "천문", "기후", "의학", "생명과학"],
    '500 기술과학': ["건강", "의료", "요리", "간호", "공학", "컴퓨터", "AI", "IT", "농업", "축산", "산업", "기술", "미용"],
    '600 예술': ["미술", "음악", "무용", "사진", "영화", "연극", "디자인", "공예", "예술", "문화예술"],
    '700 언어': ["언어", "국어", "영어", "일본어", "중국어", "외국어", "한자", "문법"],
    '800 문학': ["소설", "시", "수필", "에세이", "희곡", "문학", "동화", "웹툰", "판타지", "문예"],
    '900 역사·지리': ["역사", "지리", "한국사", "세계사", "여행", "문화유산", "관광"],
    '원서(영어)': ["원서", "영문도서", "영문판", "영어원서"],
    '연속간행물': ["잡지", "간행물", "연속간행물"],
    '해당없음': []
}

MIDCAT_MAP = {
    "공간 및 이용편의성": "Q1-",
    "정보 획득 및 활용": "Q2-",
    "소통 및 정책 활용": "Q3-",
    "문화·교육 향유": "Q4-",
    "사회적 관계 형성": "Q5-",
    "개인의 삶과 역량": "Q6-",
    "자치구 구성 문항": "Q9-D-3",
    "공익성 및 기여도": ["Q7-", "Q8-"]
}

# 컬럼 관련 유틸

def extract_question_code(col_name: str) -> str:
    m = re.match(r'^([A-Za-z0-9]+(?:[-_][A-Za-z0-9]+)*)', col_name.strip())
    if m:
        return m.group(1)
    if '.' in col_name:
        return col_name.split('.', 1)[0].strip()
    if ' ' in col_name:
        return col_name.split(' ', 1)[0].strip()
    return col_name.strip()


def remove_parentheses(text):
    return re.sub(r'\(.*?\)', '', text).strip()


def wrap_label(label, width=10):
    return '<br>'.join([label[i:i+width] for i in range(0, len(label), width)])


def get_qualitative_colors(n):
    palette = ['#636EFA', '#EF553B', '#00CC96', '#AB63FA', '#FFA15A', '#19D3F3']
    return [palette[i % len(palette)] for i in range(n)]


def wrap_label_fixed(label: str, width: int = 35) -> str:
    parts = [label[i:i+width] for i in range(0, len(label), width)]
    return "<br>".join(parts)


def is_trivial(text):
    text = str(text).strip()
    return text in ["", "X", "x", "감사합니다", "감사", "없음"]


def split_keywords_simple(text):
    parts = re.split(r"[.,/\s]+", text)
    return [p.strip() for p in parts if len(p.strip()) > 1]


def map_keyword_to_category(keyword):
    for cat, kws in KDC_KEYWORD_MAP.items():
        if any(k in keyword for k in kws):
            return cat
    return "해당없음"


def scale_likert(series):
    import pandas as pd
    return 100 * (pd.to_numeric(series, errors='coerce') - 1) / 6
