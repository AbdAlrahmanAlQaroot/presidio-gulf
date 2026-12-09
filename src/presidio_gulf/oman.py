from presidio_analyzer import Pattern

from ._base import GulfRecognizer
from ._digits import DIGIT, bounded


class OmanCivilIdRecognizer(GulfRecognizer):
    ENTITY = "OM_CIVIL_ID"
    COUNTRY = "om"
    WEAK = True
    PATTERNS = [Pattern("om_civil_id_8_digits", bounded(f"{DIGIT}{{8}}"), 0.01)]
    CONTEXT = [
        "civil",
        "id",
        "oman",
        "omani",
        "resident",
        "card",
        "number",
        "المدني",
        "مدني",
        "المدنية",
        "عمان",
        "عماني",
        "العمانية",
        "البطاقة",
        "بطاقة",
        "الشخصية",
        "الهوية",
        "هوية",
        "رقم",
    ]
