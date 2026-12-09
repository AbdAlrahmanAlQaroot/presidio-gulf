from presidio_analyzer import Pattern

from ._base import GulfRecognizer
from ._digits import DIGIT, bounded


class SaudiCommercialRegistrationRecognizer(GulfRecognizer):
    ENTITY = "SA_CR_NUMBER"
    COUNTRY = "sa"
    WEAK = True
    PATTERNS = [
        Pattern(
            "sa_cr_10_digits",
            bounded(f"[1-7١-٧۱-۷][0٠۰]{DIGIT}{{8}}"),
            0.05,
        )
    ]
    CONTEXT = [
        "cr",
        "commercial",
        "registration",
        "register",
        "saudi",
        "ksa",
        "mci",
        "السجل",
        "التجاري",
        "تجاري",
        "سجل",
        "المنشأة",
        "السعودية",
        "السعودي",
        "رقم",
    ]
