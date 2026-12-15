import random

import pytest
from conftest import make_invalid_kuwait_id, make_kuwait_id, to_arabic_indic, to_persian

from presidio_gulf import (
    COUNTRIES,
    DEFAULT_ENTITIES,
    WEAK_ENTITIES,
    BahrainCprRecognizer,
    GccPhoneRecognizer,
    KuwaitCivilIdRecognizer,
    OmanCivilIdRecognizer,
    QatarQidRecognizer,
    SaudiCommercialRegistrationRecognizer,
    UaeTrnRecognizer,
    get_recognizers,
    normalize_digits,
)


def run(rec, text):
    return rec.analyze(text, [rec.supported_entities[0]])


def test_kuwait_valid_detected(rng):
    rec = KuwaitCivilIdRecognizer()
    for century in "123":
        value = make_kuwait_id(rng, century)
        res = run(rec, f"Civil ID {value} ok")
        assert len(res) == 1 and res[0].score == 1.0
        assert text_span(f"Civil ID {value} ok", res[0]) == value


def text_span(text, r):
    return text[r.start : r.end]


def test_kuwait_checksum_failure_rejected(rng):
    rec = KuwaitCivilIdRecognizer()
    for _ in range(20):
        assert run(rec, make_invalid_kuwait_id(rng)) == []


def test_kuwait_near_misses(rng):
    rec = KuwaitCivilIdRecognizer()
    value = make_kuwait_id(rng)
    assert run(rec, value[:-1]) == []
    assert run(rec, value + "7") == []
    assert run(rec, "9" + value[1:]) == []


def test_kuwait_arabic_indic_and_persian(rng):
    rec = KuwaitCivilIdRecognizer()
    value = make_kuwait_id(rng)
    for conv in (to_arabic_indic, to_persian):
        res = run(rec, "الرقم المدني " + conv(value))
        assert len(res) == 1 and res[0].score == 1.0


def test_bahrain_month_validation():
    rec = BahrainCprRecognizer()
    assert len(run(rec, "CPR 850312345")) == 1
    assert run(rec, "CPR 851312345") == []
    assert run(rec, "CPR 85031234") == []
    assert run(rec, "CPR 8503123456") == []
    assert len(run(rec, to_arabic_indic("850312345"))) == 1


def test_qatar_structure():
    rec = QatarQidRecognizer()
    assert len(run(rec, "QID 28512345678")) == 1
    assert run(rec, "QID 18512345678") == []
    assert run(rec, "QID 2851234567") == []
    assert run(rec, "QID 285123456789") == []
    assert len(run(rec, to_persian("28512345678"))) == 1


def test_oman_length():
    rec = OmanCivilIdRecognizer()
    res = run(rec, "12345678")
    assert len(res) == 1 and res[0].score == 0.01
    assert run(rec, "1234567") == []
    assert run(rec, "123456789") == []


def test_uae_trn():
    rec = UaeTrnRecognizer()
    assert len(run(rec, "TRN 100123456789012")) == 1
    assert run(rec, "TRN 10012345678901") == []
    assert run(rec, "TRN 1001234567890123") == []
    assert len(run(rec, to_arabic_indic("100123456789012"))) == 1


def trn_score(engine, text):
    res = [r for r in engine.analyze(text, "en") if r.entity_type == "AE_TRN"]
    assert len(res) == 1
    return res[0].score


def test_uae_trn_non_100_prefix_weak(engine):
    rec = UaeTrnRecognizer()
    res = run(rec, "TRN 200123456789012")
    assert [r.score for r in res] == [0.05]
    assert len(run(rec, to_arabic_indic("200123456789012"))) == 1
    assert run(rec, "TRN 20012345678901") == []
    assert run(rec, "TRN 2001234567890123") == []
    assert trn_score(engine, "200123456789012 here") == pytest.approx(0.05)
    assert trn_score(engine, "TRN 200123456789012") == pytest.approx(0.4)


def test_uae_trn_100_prefix_scores(engine):
    rec = UaeTrnRecognizer()
    assert [r.score for r in run(rec, "100123456789012")] == [0.3]
    assert trn_score(engine, "100123456789012 here") == pytest.approx(0.3)
    assert trn_score(engine, "TRN 100123456789012") == pytest.approx(0.65)


def test_saudi_cr():
    rec = SaudiCommercialRegistrationRecognizer()
    assert len(run(rec, "CR 1010123456")) == 1
    assert run(rec, "CR 1110123456") == []
    assert run(rec, "CR 101012345") == []
    assert len(run(rec, to_arabic_indic("4030123456"))) == 1


@pytest.mark.parametrize(
    "text",
    [
        "+966 50 123 4567",
        "+971501234567",
        "00971 55 123 4567",
        "+965 5123 4567",
        "+973 3612 3456",
        "+974 3312 3456",
        "+968 9123 4567",
        "0501234567",
        "+966 (0) 50 123 4567",
        "‎+٩٦٦ ٥٠ ١٢٣ ٤٥٦٧",
    ],
)
def test_phone_detected(text):
    rec = GccPhoneRecognizer()
    assert len(run(rec, text)) >= 1


@pytest.mark.parametrize(
    "text",
    ["+966 40 123 4567", "+965 1234 5678", "+968 5123 4567", "+1 202 555 0143", "05012345"],
)
def test_phone_near_misses(text):
    assert run(GccPhoneRecognizer(), text) == []


def test_phone_intl_scores_above_local():
    rec = GccPhoneRecognizer()
    intl = run(rec, "+966501234567")[0].score
    local = run(rec, "0501234567")[0].score
    assert intl > local


def test_context_boost_english_and_arabic(engine):
    plain = engine.analyze("850312345", "en", entities=["BH_CPR"])
    en = engine.analyze("Bahrain CPR number: 850312345", "en", entities=["BH_CPR"])
    ar = engine.analyze("رقم السجل السكاني: 850312345", "en", entities=["BH_CPR"])
    assert plain[0].score < en[0].score
    assert plain[0].score < ar[0].score


def test_arabic_context_boost_qatar(engine):
    plain = engine.analyze("28512345678", "en", entities=["QA_QID"])
    ar = engine.analyze("رقم الهوية القطرية 28512345678", "en", entities=["QA_QID"])
    assert plain[0].score < ar[0].score


def test_no_collision_with_builtins(engine, rng):
    kw = make_kuwait_id(rng)
    texts = {
        f"Civil ID {kw}": "KW_CIVIL_ID",
        "Phone +966501234567": "GCC_PHONE_NUMBER",
        "TRN 100123456789012": "AE_TRN",
    }
    for text, ours in texts.items():
        res = engine.analyze(text, "en")
        entities = {r.entity_type for r in res}
        assert ours in entities
        assert not entities & {"CREDIT_CARD", "IBAN_CODE", "CRYPTO"}
        mine = max(r.score for r in res if r.entity_type == ours)
        others = [r.score for r in res if r.entity_type not in (ours, "DATE_TIME", "PHONE_NUMBER")]
        assert all(mine >= o for o in others)


def test_builtin_iban_and_card_not_flagged_by_pack(engine):
    text = "IBAN SA0380000000608010167519 card 4111 1111 1111 1111"
    res = engine.analyze(text, "en")
    ours = {
        r.entity_type
        for r in res
        if r.entity_type
        in {
            "KW_CIVIL_ID",
            "BH_CPR",
            "QA_QID",
            "OM_CIVIL_ID",
            "AE_TRN",
            "SA_CR_NUMBER",
            "GCC_PHONE_NUMBER",
        }
    }
    assert ours == set()


def entities(recs):
    return {r.supported_entities[0] for r in recs}


def test_registry_default_excludes_weak():
    assert entities(get_recognizers()) == {"KW_CIVIL_ID", "AE_TRN", "GCC_PHONE_NUMBER"}
    assert set(DEFAULT_ENTITIES) == entities(get_recognizers())
    assert not set(WEAK_ENTITIES) & entities(get_recognizers())


def test_registry_include_weak():
    recs = get_recognizers(include_weak=True)
    assert entities(recs) == set(DEFAULT_ENTITIES) | set(WEAK_ENTITIES)
    assert set(WEAK_ENTITIES) == {"BH_CPR", "QA_QID", "OM_CIVIL_ID", "SA_CR_NUMBER"}


def test_registry_naming_country_opts_in():
    assert entities(get_recognizers(["bh"])) == {"BH_CPR"}
    assert entities(get_recognizers(["sa", "om"])) == {"SA_CR_NUMBER", "OM_CIVIL_ID"}


def test_default_engine_ignores_weak_numbers(default_engine):
    for text in ["12345678", "850312345", "28512345678", "Bahrain CPR number: 850312345"]:
        res = default_engine.analyze(text, "en")
        assert not {r.entity_type for r in res} & set(WEAK_ENTITIES)


def test_registry_selection():
    recs = get_recognizers(["kw", "gcc"])
    assert {r.supported_entities[0] for r in recs} == {"KW_CIVIL_ID", "GCC_PHONE_NUMBER"}
    assert len(get_recognizers(include_weak=True)) == len(COUNTRIES)
    assert len(get_recognizers(["kw"], languages=("en", "ar"))) == 2
    with pytest.raises(ValueError):
        get_recognizers(["xx"])


def test_normalize_digits():
    assert normalize_digits("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹") == "01234567890123456789"


def test_random_seed_stable():
    assert make_kuwait_id(random.Random(1)) == make_kuwait_id(random.Random(1))
