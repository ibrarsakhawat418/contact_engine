import pytest

from app.utils import normalize_phone, validate_email, validate_name


@pytest.mark.parametrize("phone", [
    "0300-1234567",
    "+92 300 1234567",
    "0092 300 1234567",
    "3001234567",
])
def test_phone_formats_normalize_to_same_value(phone):
    assert normalize_phone(phone) == "+923001234567"


@pytest.mark.parametrize("phone", ["123", "0312ABC", "02123456789", ""])
def test_invalid_phone_is_rejected(phone):
    with pytest.raises(ValueError):
        normalize_phone(phone)


def test_name_cannot_be_empty():
    with pytest.raises(ValueError):
        validate_name("   ")


def test_invalid_email_is_rejected():
    with pytest.raises(ValueError):
        validate_email("not-an-email")
