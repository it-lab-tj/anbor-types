from datetime import datetime
from enum import Enum
import re
from typing import Any, Tuple, Type, Optional

import pytz
import regex

re_rm_whitespace = re.compile(r"\s+")
# First letter of a word, past any opening quote or bracket. A word starting
# with a digit ("5кг") has no first letter to raise.
re_word_first_letter = regex.compile(r"(?<!\S)([\p{P}\p{S}]*)(\p{Ll})")


def parse_str(v: str) -> str:
    return re_rm_whitespace.sub(" ", v.strip())


def parse_single_line_str(v: str) -> str:
    return parse_str(v).replace("\n", "")


def collapse_whitespace(v: Any) -> Any:
    # Non-str passes through so pydantic reports string_type instead of crashing.
    return parse_str(v) if isinstance(v, str) else v


def capitalize_words(v: str) -> str:
    """Raises only the first letter: `str.title()` would turn "ООО" into "Ооо"."""

    def _raise(m: regex.Match[str]) -> str:
        upper = m[2].upper()
        # "ß" -> "SS" would grow the string past an already checked max_length.
        return m[1] + (upper if len(upper) == 1 else m[2])

    return re_word_first_letter.sub(_raise, v)


def min_length_exceeded(field: str) -> str:
    return f"Длина {field} слишком короткая"


def max_length_exceeded(field: str) -> str:
    return f"Превышена максимально допустимая длина {field}"


def parse_datetime(v: str) -> datetime:
    res = datetime.fromisoformat(v)

    if res.tzinfo is None:
        res = res.replace(tzinfo=pytz.utc)

    return res


def default_utc_now(v: Optional[datetime]) -> datetime:
    return get_now_utc() if v is None else v


def set_timezone(v: datetime) -> datetime:
    if v.tzinfo is None:
        return v.astimezone(pytz.utc)
    return v


def tuple_from_enum(enm: Type[Enum]) -> Tuple[Any]:
    return tuple(enm.__members__.values())


def get_now_utc() -> datetime:
    return datetime.now(tz=pytz.UTC)
