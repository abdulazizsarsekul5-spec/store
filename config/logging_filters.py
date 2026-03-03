import logging
import re


class SensitiveDataFilter(logging.Filter):
    """
    Redacts sensitive data in log messages.

    Handles patterns like:
    - SECRET_KEY=value
    - SECRET_KEY: value
    - "token": "value"
    - Authorization: Bearer <token>
    - Bearer <token>
    """

    _GENERIC_KEYS = (
        "SECRET",
        "SECRET_KEY",
        "TOKEN",
        "API_KEY",
        "PASSWORD",
        "DJANGO_SECRET_KEY",
    )
    _GENERIC_KEYS_RE = "|".join(map(re.escape, _GENERIC_KEYS))

    _GENERIC_KV_RE = re.compile(
        rf"(?i)\b({_GENERIC_KEYS_RE})\b(\s*[:=]\s*)(['\"]?)([^'\"\s,&;]+)(['\"]?)"
    )
    _JSON_KV_RE = re.compile(
        rf"(?i)([\"'](?:{_GENERIC_KEYS_RE}|Authorization)[\"']\s*:\s*[\"'])([^\"']+)([\"'])"
    )
    _AUTHORIZATION_RE = re.compile(
        r"(?i)\b(Authorization)\b(\s*[:=]\s*)([^\r\n,;]+)"
    )
    _BEARER_RE = re.compile(r"(?i)\bBearer\s+[A-Za-z0-9\-._~+/]+=*")

    @classmethod
    def _sanitize_text(cls, value: str) -> str:
        if not isinstance(value, str) or not value:
            return value

        text = value
        text = cls._JSON_KV_RE.sub(r"\1***\3", text)
        text = cls._AUTHORIZATION_RE.sub(r"\1\2***", text)
        text = cls._GENERIC_KV_RE.sub(r"\1\2\3***\5", text)
        text = cls._BEARER_RE.sub("Bearer ***", text)
        return text

    def filter(self, record: logging.LogRecord) -> bool:
        try:
            rendered = record.getMessage()
            record.msg = self._sanitize_text(rendered)
            record.args = ()

            if isinstance(getattr(record, "exc_text", None), str):
                record.exc_text = self._sanitize_text(record.exc_text)

            if isinstance(getattr(record, "stack_info", None), str):
                record.stack_info = self._sanitize_text(record.stack_info)
        except Exception:
            # Never break logging pipeline due to sanitization errors.
            pass

        return True
