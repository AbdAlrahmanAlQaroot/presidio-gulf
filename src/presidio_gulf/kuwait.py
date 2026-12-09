from presidio_analyzer import Pattern

from ._base import GulfRecognizer
from ._digits import DIGIT, bounded, only_digits

WEIGHTS = (2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2)


def kuwait_check_digit(first_eleven: str) -> int:
    total = sum(int(d) * w for d, w in zip(first_eleven, WEIGHTS))
    return 11 - (total % 11)


class KuwaitCivilIdRecognizer(GulfRecognizer):
    ENTITY = "KW_CIVIL_ID"
    COUNTRY = "kw"
    PATTERNS = [Pattern("kw_civil_id_12_digits", bounded(f"{DIGIT}{{12}}"), 0.1)]
    CONTEXT = [
        "civil",
        "id",
        "paci",
        "kuwait",
        "kuwaiti",
        "national",
        "الرقم",
        "المدني",
        "مدني",
        "المدنية",
        "مدنية",
        "البطاقة",
        "بطاقة",
        "الهوية",
        "هوية",
        "الكويت",
        "كويتي",
        "الكويتية",
        "باسي",
    ]

    def validate_result(self, pattern_text: str):
        digits = only_digits(pattern_text)
        if len(digits) != 12 or digits[0] not in "123":
            return False
        month, day = int(digits[3:5]), int(digits[5:7])
        if not 1 <= month <= 12 or not 1 <= day <= 31:
            return False
        check = kuwait_check_digit(digits[:11])
        return 1 <= check <= 9 and check == int(digits[11])
