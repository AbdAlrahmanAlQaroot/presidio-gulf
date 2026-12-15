# presidio-gulf

[![PyPI](https://img.shields.io/pypi/v/presidio-gulf)](https://pypi.org/project/presidio-gulf/)

Recognizers for Gulf (GCC) identifiers (Kuwait civil ID, UAE TRN, Gulf phone numbers, and opt-in Bahrain, Qatar, Oman and Saudi IDs), for use with [Presidio](https://github.com/data-privacy-stack/presidio). For teams that run Presidio on Arabic and English text from the Gulf. Context words are in English and Arabic; Arabic-Indic and Persian digits are accepted.

    pip install presidio-gulf

Python 3.10 or newer, depends on `presidio-analyzer`. Status: 0.1.1, early.

## Default and opt-in

Registered by default (checksum or distinctive structure):

- `KW_CIVIL_ID`
- `AE_TRN`
- `GCC_PHONE_NUMBER`

Opt-in only (no published check digit, plain digit strings):

- `BH_CPR`
- `QA_QID`
- `OM_CIVIL_ID`
- `SA_CR_NUMBER`

These four are off by default because nothing but length and a loose prefix separates them
from other numbers; an ordinary value such as "12345678" matches `OM_CIVIL_ID`. Enable them with
`include_weak=True` (as below), or by naming their country (`countries=["bh"]`). Use them with context
words and a score threshold.

## What it detects

Entity, format, validation, base score without context.

- `KW_CIVIL_ID` Kuwait civil ID: 12 digits, `C YYMMDD SSSS K`, C in 1-3. Weighted mod-11 check
  digit (weights 2,1,6,3,7,9,10,5,8,4,2; check = 11 - sum mod 11, values 10 and 11 rejected),
  plus month 1-12 and day 1-31. A passing value scores 1.0, a failing one is dropped.
  Source: PACI, https://www.paci.gov.kw (the weights are the commonly published ones; I could
  not confirm them against an official PACI document).
- `BH_CPR` Bahrain CPR: 9 digits, `YYMM` prefix with month 01-12. No public check digit.
  Score 0.05. Source: Information & eGovernment Authority, https://www.iga.gov.bh
- `QA_QID` Qatar ID: 11 digits, first digit 2 or 3. No public check digit. Score 0.05.
  Source: Ministry of Interior, https://portal.moi.gov.qa
- `OM_CIVIL_ID` Oman civil ID: 8 digits. No public structure or check digit. Score 0.01, only
  meaningful with context. Source: Royal Oman Police, https://www.rop.gov.om
- `AE_TRN` UAE Tax Registration Number: 15 digits. No public check digit. Starting with 100
  scores 0.3; any other 15 digits score 0.05 and need context words. The 100 prefix is a
  heuristic, not an official rule. Source: Federal Tax Authority,
  https://tax.gov.ae/en/content/uae.einvoicing.aspx
- `SA_CR_NUMBER` Saudi commercial registration: 10 digits, first digit 1-7, second digit 0.
  No check digit. Score 0.05. Source: Ministry of Commerce, https://mc.gov.sa
- `GCC_PHONE_NUMBER` mobile numbers for SA (+966 5x), AE (+971 5x), KW (+965 5/6/9),
  BH (+973 3/6/7), QA (+974 3/5/6/7), OM (+968 7/9). International form `+` or `00` prefix,
  score 0.5. Local `05x` form (SA/AE) scores 0.1. Source: ITU national numbering plans,
  https://www.itu.int/en/ITU-T/inr/nnp/Pages/default.aspx

Presidio's context enhancement raises a low score to at least 0.4 when a context word is near
the match. When the opt-in entities are enabled, use `score_threshold=0.3` so that numbers
without context are dropped.

## Not included, see upstream

Presidio has no Gulf directory on its default branch. These are in open upstream pull
requests and are intentionally not duplicated here:

- Saudi national ID and iqama, Emirates ID: data-privacy-stack/presidio #2588
- Saudi VAT number and Arabic-Indic digit normalizer: data-privacy-stack/presidio #2594

IBAN (SA, AE, KW, BH, QA, OM) is covered by Presidio's built-in `IbanRecognizer`; check the
installed version for country coverage. If an upstream pull request later covers an entity
above, prefer upstream.

## Install from source

```
git clone <this repo>
cd presidio-gulf
pip install .
python -m spacy download en_core_web_lg
```

## Usage

```python
from presidio_analyzer import AnalyzerEngine
from presidio_gulf import register

engine = AnalyzerEngine()
register(engine, include_weak=True)

results = engine.analyze(
    "رقم السجل السكاني: ٨٥٠٣١٢٣٤٥",
    language="en",
    score_threshold=0.3,
)
```

`register` accepts an `AnalyzerEngine`, a `RecognizerRegistry` or anything with a `registry`
attribute. `countries` takes any of `kw`, `bh`, `qa`, `om`, `ae`, `sa`, `gcc`; naming a
country registers all of its recognizers, including opt-in ones. Without `countries` the
default set is registered, plus the opt-in ones when `include_weak=True`.
`languages` (default `("en",)`) creates one recognizer instance per language code, for example
`languages=("en", "ar")` when your engine has an Arabic NLP model. `get_recognizers` returns
the instances without registering them.

Arabic text analysed with the English spaCy model works for matching, but context words are
matched on spaCy lemmas, and Arabic clitics (e.g. `للهوية`) are not split by it. The context
lists include common unprefixed forms only.

## Limitations

- Pattern matching and heuristics, no guarantee of recall or precision.
- Entities without a check digit (all but Kuwait) match any number of the right shape. Expect
  false positives on order numbers, timestamps and similar.
- Kuwait weights and the structure of the other identifiers come from public descriptions, not
  from official specifications; verify before relying on them.
- Digit separators inside identifiers are not supported, except in phone numbers.
- A 10-digit Saudi CR can look like a Saudi national ID; both can fire on the same span.
- A 15-digit UAE TRN can pass the Luhn check of the credit card recognizer by chance.
- Passports, driving licences, Bahrain and Qatar phone landlines and other Gulf identifiers are
  not covered.

## Development

```
uv venv && uv pip install -e ".[dev]"
pytest
ruff check .
python -m build
```

## FAQ

### Is there a Presidio recognizer for Kuwait civil ID or UAE TRN?
Yes. `KW_CIVIL_ID` and `AE_TRN` are registered by default, along with `GCC_PHONE_NUMBER`. Kuwait civil ID uses a weighted mod-11 check digit; UAE TRN is 15 digits; a 100 prefix raises the score but is a heuristic, not an official rule.

### How do I install presidio-gulf from PyPI?
Run `pip install presidio-gulf`. It needs Python 3.10 or newer and depends on `presidio-analyzer`.

### Which Gulf identifiers does it cover?
`KW_CIVIL_ID`, `AE_TRN` and `GCC_PHONE_NUMBER` by default, and `BH_CPR`, `QA_QID`, `OM_CIVIL_ID` and `SA_CR_NUMBER` as opt-in. Saudi national ID, iqama and Emirates ID are not included and are in open upstream pull requests.

### How do I detect Bahrain, Qatar, Oman or Saudi IDs with Presidio in Python?
Call `register(engine, include_weak=True)` or name a country such as `countries=["bh"]`, and use `score_threshold=0.3`. These entities have no published check digit, so expect false positives.

### Does it work on Arabic text?
Context words are in English and Arabic, and Arabic-Indic and Persian digits are accepted. Arabic clitics are not split by the English spaCy model, so context lists include common unprefixed forms only.

### Is it accurate enough to rely on?
It is pattern matching and heuristics with no guarantee of recall or precision. The Kuwait weights and the other identifier structures come from public descriptions, not official specifications, so verify before relying on them.

Licensed under Apache-2.0.
