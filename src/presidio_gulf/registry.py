from collections.abc import Iterable

from ._base import GulfRecognizer
from .bahrain import BahrainCprRecognizer
from .kuwait import KuwaitCivilIdRecognizer
from .oman import OmanCivilIdRecognizer
from .phone import GccPhoneRecognizer
from .qatar import QatarQidRecognizer
from .saudi import SaudiCommercialRegistrationRecognizer
from .uae import UaeTrnRecognizer

RECOGNIZERS: dict[str, list[type[GulfRecognizer]]] = {
    "kw": [KuwaitCivilIdRecognizer],
    "bh": [BahrainCprRecognizer],
    "qa": [QatarQidRecognizer],
    "om": [OmanCivilIdRecognizer],
    "ae": [UaeTrnRecognizer],
    "sa": [SaudiCommercialRegistrationRecognizer],
    "gcc": [GccPhoneRecognizer],
}

COUNTRIES = tuple(RECOGNIZERS)


def get_recognizers(
    countries: Iterable[str] | None = None,
    languages: Iterable[str] = ("en",),
) -> list[GulfRecognizer]:
    selected = list(countries) if countries is not None else list(COUNTRIES)
    unknown = [c for c in selected if c.lower() not in RECOGNIZERS]
    if unknown:
        raise ValueError(f"Unknown country selection: {unknown}; choose from {COUNTRIES}")
    result = []
    for country in selected:
        for cls in RECOGNIZERS[country.lower()]:
            for language in languages:
                result.append(cls(supported_language=language))
    return result


def register(
    target,
    countries: Iterable[str] | None = None,
    languages: Iterable[str] = ("en",),
):
    registry = getattr(target, "registry", target)
    for recognizer in get_recognizers(countries, languages):
        registry.add_recognizer(recognizer)
    return target
