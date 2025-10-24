import re
from datetime import datetime
from typing import Optional


class UserValidation:
    EMAIL_RE = re.compile(r'^[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}$', re.IGNORECASE)
    USERNAME_RE = re.compile(r'^[A-Za-z0-9_]{3,20}$')
    PHONE_RE = re.compile(r'^(?:0(?:10|11|12|15)\d{8}|20(?:10|11|12|15)\d{8})$')

    @staticmethod
    def validate_email(email: Optional[str]) -> bool:
        if not email or not isinstance(email, str):
            return False
        if ' ' in email:
            return False
        return bool(UserValidation.EMAIL_RE.match(email))

    @staticmethod
    def validate_username(username: Optional[str]) -> bool:
        if not username or not isinstance(username, str):
            return False
        return bool(UserValidation.USERNAME_RE.match(username))

    @staticmethod
    def validate_phone_number(phone: Optional[str]) -> bool:
        if not phone or not isinstance(phone, str):
            return False
        # allow only digits (pattern already enforces digits), but reject whitespace
        phone_stripped = phone.strip()
        if phone_stripped != phone:
            return False
        return bool(UserValidation.PHONE_RE.match(phone))

    @staticmethod
    def validate_national_id(national_id: Optional[str]) -> bool:
        if not national_id or not isinstance(national_id, str):
            return False
        if not national_id.isdigit() or len(national_id) != 14:
            return False

        # first digit must be 2 or 3
        if national_id[0] not in ('2', '3'):
            return False

        century_code = int(national_id[0])
        year_part = int(national_id[1:3])
        month_part = int(national_id[3:5])
        day_part = int(national_id[5:7])
        gov_code_part = int(national_id[7:9])

        year = (1900 if century_code == 2 else 2000) + year_part


        if not (1 <= gov_code_part <= 88):
            return False

        try:
            datetime(year, month_part, day_part)
        except ValueError:
            return False

        return True