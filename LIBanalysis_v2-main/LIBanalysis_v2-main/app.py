import time
import numpy as np
import streamlit as st
import scipy.stats as stats
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import re
import io
import os
from PIL import Image
import openai
import streamlit.components.v1 as components 
import hashlib
import jsonschema
import json 
import math
import logging
from itertools import cycle

# 새 모듈 경로에서 래퍼/프롬프트 불러오기
from libanalysis.llm_utils import chat_completion as llm_chat_completion
from libanalysis.prompts import build_radar_prompt, build_heatmap_prompt, build_common_area_prompt, build_area_insight_prompt, build_delta_prompt, build_ci_prompt


# 로깅 설정 (필요시 파일로도 남기게 조정 가능)
logging.basicConfig(level=logging.INFO)

openai.api_key = st.secrets["openai"]["api_key"]
client = openai.OpenAI(api_key=openai.api_key)


def safe_chat_completion(*, model="gpt-4.1-nano", messages, temperature=0.2, max_tokens=300, retries=3, backoff_base=1.0):
    return llm_chat_completion(model=model, messages=messages, temperature=temperature, max_tokens=max_tokens, retries=retries, backoff_base=backoff_base)
