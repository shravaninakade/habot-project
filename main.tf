"""
DCYN — Deconstructed Coded Yes/No validation library.

Purpose: every validator in this module returns a strict binary
outcome (pass / raise ValidationError). Nothing here "guesses" or
applies partial credit — a field either satisfies the rule exactly,
or the request is rejected. This removes human judgment calls from
the onboarding pipeline entirely.
"""

import re
from datetime import date
from rest_framework import serializers


# --- DCYN: Name field ---
def dcyn_valid_full_name(value: str) -> bool:
    """YES if the name is 2+ words, letters/hyphens/apostrophes only."""
    pattern = r"^[A-Za-z]+(?:[\-'\s][A-Za-z]+)+$"
    if not re.match(pattern, value.strip()):
        raise serializers.ValidationError(
            "DCYN=NO: full_name must contain at least two words using letters only."
        )
    return True


# --- DCYN: Date of birth field ---
def dcyn_valid_dob(value: date) -> bool:
    """YES if date_of_birth implies an age between 3 and 18 (platform scope)."""
    today = date.today()
    age = today.year - value.year - ((today.month, today.day) < (value.month, value.day))
    if not (3 <= age <= 18):
        raise serializers.ValidationError(
            "DCYN=NO: date_of_birth must correspond to an age between 3 and 18."
        )
    return True


# --- DCYN: Guardian phone field ---
def dcyn_valid_phone(value: str) -> bool:
    """YES if phone is E.164 format (+ followed by 8-15 digits)."""
    pattern = r"^\+[1-9]\d{7,14}$"
    if not re.match(pattern, value):
        raise serializers.ValidationError(
            "DCYN=NO: guardian_phone must be in E.164 format, e.g. +447123456789."
        )
    return True


# --- DCYN: Consent field ---
def dcyn_consent_must_be_explicit(value) -> bool:
    """YES only if consent_given is a real boolean True/False — never None."""
    if not isinstance(value, bool):
        raise serializers.ValidationError(
            "DCYN=NO: consent_given must be an explicit boolean, not null or omitted."
        )
    return True
