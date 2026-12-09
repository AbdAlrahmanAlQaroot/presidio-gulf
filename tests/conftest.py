import random

import pytest
from presidio_analyzer import AnalyzerEngine
from presidio_analyzer.nlp_engine import NlpEngineProvider

from presidio_gulf import kuwait_check_digit, register


def make_kuwait_id(rng, century="2"):
    while True:
        body = (
            century
            + f"{rng.randint(0, 99):02d}"
            + f"{rng.randint(1, 12):02d}"
            + f"{rng.randint(1, 28):02d}"
            + f"{rng.randint(0, 9999):04d}"
        )
        check = kuwait_check_digit(body)
        if 1 <= check <= 9:
            return body + str(check)


def make_invalid_kuwait_id(rng):
    valid = make_kuwait_id(rng)
    wrong = (int(valid[-1]) % 9) + 1
    if wrong == int(valid[-1]):
        wrong = (wrong % 9) + 1
    return valid[:-1] + str(wrong)


def to_arabic_indic(text):
    return text.translate({ord("0") + i: 0x0660 + i for i in range(10)})


def to_persian(text):
    return text.translate({ord("0") + i: 0x06F0 + i for i in range(10)})


@pytest.fixture(scope="session")
def rng():
    return random.Random(2026)


def build_engine(**kwargs):
    provider = NlpEngineProvider(
        nlp_configuration={
            "nlp_engine_name": "spacy",
            "models": [{"lang_code": "en", "model_name": "en_core_web_sm"}],
        }
    )
    eng = AnalyzerEngine(nlp_engine=provider.create_engine(), supported_languages=["en"])
    register(eng, **kwargs)
    return eng


@pytest.fixture(scope="session")
def engine():
    return build_engine(include_weak=True)


@pytest.fixture(scope="session")
def default_engine():
    return build_engine()
