from presidio_analyzer import Pattern

from ._base import GulfRecognizer
from ._digits import DIGIT, bounded


class UaeTrnRecognizer(GulfRecognizer):
    ENTITY = "AE_TRN"
    COUNTRY = "ae"
    PATTERNS = [Pattern("ae_trn_15_digits", bounded(f"[1١۱][0٠۰]{{2}}{DIGIT}{{12}}"), 0.3)]
    CONTEXT = [
        "trn",
        "tax",
        "registration",
        "vat",
        "uae",
        "fta",
        "emirates",
        "الضريبي",
        "ضريبي",
        "التسجيل",
        "الضريبة",
        "ضريبة",
        "القيمة",
        "المضافة",
        "الإمارات",
        "الامارات",
        "رقم",
    ]
