import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

# 루트 경로를 테스트 런타임에서 찾을 수 있도록 설정
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import llm_utils

class FakeResp:
    def __init__(self, content="ok"):
        self.choices = [SimpleNamespace(message=SimpleNamespace(content=content))]


def test_chat_completion_success(monkeypatch):
    def fake_create(model, messages, temperature, max_tokens):
        return FakeResp("success-content")
    # llm_utils 모듈의 openai.ChatCompletion.create를 모킹
    monkeypatch.setattr(llm_utils.openai.ChatCompletion, "create", fake_create, raising=False)

    resp = llm_utils.chat_completion(model="gpt-4", messages=[{"role": "system", "content": "x"}, {"role": "user", "content": "y"}], temperature=0.2, max_tokens=100)
    assert hasattr(resp, "choices")
    assert resp.choices[0].message.content == "success-content"


def test_chat_completion_retries(monkeypatch):
    calls = {"n": 0}
    def side_effect(model, messages, temperature, max_tokens):
        calls["n"] += 1
        if calls["n"] < 3:
            raise Exception("fail")
        return FakeResp("ok")
    monkeypatch.setattr(llm_utils.openai.ChatCompletion, "create", side_effect, raising=False)

    resp = llm_utils.chat_completion(model="gpt-4", messages=[{"role": "system", "content": "x"}, {"role": "user", "content": "y"}], temperature=0.2, max_tokens=100, retries=3, backoff_base=0)
    assert resp.choices[0].message.content == "ok"
