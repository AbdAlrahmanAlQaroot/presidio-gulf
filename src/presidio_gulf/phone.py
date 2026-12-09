from presidio_analyzer import Pattern

from ._base import GulfRecognizer
from ._digits import DIGIT, bounded, only_digits

_SEP = r"[\s.\-]?"
_PLUS = r"(?:\+|[0٠۰]{2})"


def _cls(chars: str) -> str:
    out = []
    for ch in chars:
        out.append(ch)
        out.append(chr(0x0660 + int(ch)))
        out.append(chr(0x06F0 + int(ch)))
    return "[" + "".join(out) + "]"


def _lit(number: str) -> str:
    return "".join(_cls(ch) for ch in number)


def _international(code: str, lead: str) -> str:
    return (
        rf"{_PLUS}{_SEP}{_lit(code)}{_SEP}(?:\({_cls('0')}\){_SEP})?"
        rf"{_cls(lead)}{DIGIT}{_SEP}{DIGIT}{{3}}{_SEP}{DIGIT}{{4}}"
    )


def _international_8(code: str, lead: str) -> str:
    return rf"{_PLUS}{_SEP}{_lit(code)}{_SEP}{_cls(lead)}{DIGIT}{{3}}{_SEP}{DIGIT}{{4}}"


class GccPhoneRecognizer(GulfRecognizer):
    ENTITY = "GCC_PHONE_NUMBER"
    COUNTRY = "gcc"
    PATTERNS = [
        Pattern("gcc_phone_sa_intl", bounded(_international("966", "5")), 0.5),
        Pattern("gcc_phone_ae_intl", bounded(_international("971", "5")), 0.5),
        Pattern("gcc_phone_kw_intl", bounded(_international_8("965", "569")), 0.5),
        Pattern("gcc_phone_bh_intl", bounded(_international_8("973", "367")), 0.5),
        Pattern("gcc_phone_qa_intl", bounded(_international_8("974", "3567")), 0.5),
        Pattern("gcc_phone_om_intl", bounded(_international_8("968", "79")), 0.5),
        Pattern(
            "gcc_phone_sa_ae_local",
            bounded(rf"{_cls('0')}{_cls('5')}{DIGIT}{_SEP}{DIGIT}{{3}}{_SEP}{DIGIT}{{4}}"),
            0.1,
        ),
    ]
    CONTEXT = [
        "phone",
        "mobile",
        "tel",
        "telephone",
        "call",
        "whatsapp",
        "contact",
        "cell",
        "هاتف",
        "الهاتف",
        "جوال",
        "الجوال",
        "موبايل",
        "تلفون",
        "اتصل",
        "واتساب",
        "واتس",
        "رقم",
        "للتواصل",
        "تواصل",
    ]

    def validate_result(self, pattern_text: str):
        digits = only_digits(pattern_text)
        if len(digits) < 8:
            return False
        return None
