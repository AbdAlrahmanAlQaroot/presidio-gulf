from presidio_analyzer import Pattern

from ._base import GulfRecognizer
from ._digits import DIGIT, bounded


class UaeTrnRecognizer(GulfRecognizer):
    """UAE Tax Registration Number.

    The Federal Tax Authority only states that a TRN has 15 digits
    (https://tax.gov.ae/en/content/uae.einvoicing.aspx). The "100" prefix is
    not an official rule; it is a precision heuristic. 15 digits starting with
    100 score 0.3, any other run of 15 digits scores a very weak 0.05 and
    needs context words to be useful.
    """

    ENTITY = "AE_TRN"
    COUNTRY = "ae"
    PATTERNS = [
        Pattern("ae_trn_100_prefix", bounded(f"[1١۱][0٠۰]{{2}}{DIGIT}{{12}}"), 0.3),
        Pattern(
            "ae_trn_15_digits",
            bounded(f"(?![1١۱][0٠۰]{{2}}){DIGIT}{{15}}"),
            0.05,
        ),
    ]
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
