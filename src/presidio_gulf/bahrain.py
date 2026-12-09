from presidio_analyzer import Pattern

from ._base import GulfRecognizer
from ._digits import DIGIT, bounded, only_digits


class BahrainCprRecognizer(GulfRecognizer):
    ENTITY = "BH_CPR"
    COUNTRY = "bh"
    WEAK = True
    PATTERNS = [Pattern("bh_cpr_9_digits", bounded(f"{DIGIT}{{9}}"), 0.05)]
    CONTEXT = [
        "cpr",
        "central",
        "population",
        "register",
        "bahrain",
        "bahraini",
        "id",
        "السجل",
        "السكاني",
        "المركزي",
        "رقم",
        "الشخصي",
        "الشخصية",
        "البحرين",
        "بحريني",
        "البحرينية",
        "الهوية",
        "هوية",
        "بطاقة",
    ]

    def validate_result(self, pattern_text: str):
        digits = only_digits(pattern_text)
        if len(digits) != 9:
            return False
        if not 1 <= int(digits[2:4]) <= 12:
            return False
        return None
