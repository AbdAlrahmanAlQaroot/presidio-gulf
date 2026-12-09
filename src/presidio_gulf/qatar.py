from presidio_analyzer import Pattern

from ._base import GulfRecognizer
from ._digits import DIGIT, bounded, only_digits


class QatarQidRecognizer(GulfRecognizer):
    ENTITY = "QA_QID"
    COUNTRY = "qa"
    WEAK = True
    PATTERNS = [Pattern("qa_qid_11_digits", bounded(f"{DIGIT}{{11}}"), 0.05)]
    CONTEXT = [
        "qid",
        "qatar",
        "qatari",
        "resident",
        "permit",
        "id",
        "national",
        "الهوية",
        "هوية",
        "القطرية",
        "قطر",
        "قطري",
        "البطاقة",
        "بطاقة",
        "الشخصية",
        "الشخصي",
        "الإقامة",
        "رقم",
    ]

    def validate_result(self, pattern_text: str):
        digits = only_digits(pattern_text)
        if len(digits) != 11 or digits[0] not in "23":
            return False
        return None
