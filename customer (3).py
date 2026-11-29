"""
PART 2 - BOOCHI : Customer class
CO3 / CO4 : Customer data structure + string operations
            (name formatting, regex validation, phone masking)
"""

import re


class Customer:
    def __init__(self, customer_id, name, phone, email):
        self.customer_id = customer_id
        self.name = Customer.format_name(name)
        self.phone = phone.strip()
        self.email = email.strip().lower()

    # --- string operations ---
    @staticmethod
    def format_name(raw):
        """'  jOHN   doe ' -> 'John Doe'"""
        return " ".join(part.capitalize() for part in raw.split())

    @staticmethod
    def is_valid_name(name):
        return re.fullmatch(r"[A-Za-z ]{2,50}", name.strip()) is not None

    @staticmethod
    def is_valid_phone(phone):
        return re.fullmatch(r"[6-9][0-9]{9}", phone.strip()) is not None

    @staticmethod
    def is_valid_email(email):
        return re.fullmatch(r"[\w.+-]+@[\w-]+\.[A-Za-z]{2,}", email.strip()) is not None

    def masked_phone(self):
        """9876543210 -> XXXXXX3210"""
        return "XXXXXX" + self.phone[-4:]

    # --- conversion helpers for JSON ---
    def to_dict(self):
        return {"customer_id": self.customer_id, "name": self.name,
                "phone": self.phone, "email": self.email}

    @classmethod
    def from_dict(cls, d):
        """Rebuild a customer from saved data, rejecting bad values."""
        if not (cls.is_valid_name(d["name"]) and cls.is_valid_phone(d["phone"])
                and cls.is_valid_email(d["email"])):
            raise ValueError(f"Invalid customer data for {d['customer_id']}")
        return cls(d["customer_id"], d["name"], d["phone"], d["email"])

    def __str__(self):
        return f"{self.customer_id} | {self.name} | {self.masked_phone()} | {self.email}"
