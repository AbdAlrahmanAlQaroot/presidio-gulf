from ._digits import normalize_digits
from .bahrain import BahrainCprRecognizer
from .kuwait import KuwaitCivilIdRecognizer, kuwait_check_digit
from .oman import OmanCivilIdRecognizer
from .phone import GccPhoneRecognizer
from .qatar import QatarQidRecognizer
from .registry import (
    COUNTRIES,
    DEFAULT_ENTITIES,
    WEAK_ENTITIES,
    get_recognizers,
    register,
)
from .saudi import SaudiCommercialRegistrationRecognizer
from .uae import UaeTrnRecognizer

__all__ = [
    "BahrainCprRecognizer",
    "COUNTRIES",
    "DEFAULT_ENTITIES",
    "GccPhoneRecognizer",
    "KuwaitCivilIdRecognizer",
    "OmanCivilIdRecognizer",
    "QatarQidRecognizer",
    "SaudiCommercialRegistrationRecognizer",
    "UaeTrnRecognizer",
    "WEAK_ENTITIES",
    "get_recognizers",
    "kuwait_check_digit",
    "normalize_digits",
    "register",
]
__version__ = "0.1.0"
