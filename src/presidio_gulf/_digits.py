ARABIC_INDIC = "٠-٩"
PERSIAN = "۰-۹"
DIGIT = f"[0-9{ARABIC_INDIC}{PERSIAN}]"

_TABLE = {}
for _i in range(10):
    _TABLE[0x0660 + _i] = ord("0") + _i
    _TABLE[0x06F0 + _i] = ord("0") + _i


def normalize_digits(text: str) -> str:
    return text.translate(_TABLE)


def only_digits(text: str) -> str:
    return "".join(ch for ch in normalize_digits(text) if ch.isascii() and ch.isdigit())


def bounded(body: str) -> str:
    return rf"(?<!{DIGIT})(?:{body})(?!{DIGIT})"
