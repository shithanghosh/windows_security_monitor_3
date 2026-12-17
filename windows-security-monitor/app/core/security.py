"""Local agent security utilities."""


def sanitize_identifier(value: str) -> str:
    """Strip unexpected characters from identifiers to prevent injection."""
    return "".join(ch for ch in value if ch.isalnum() or ch in ("-", "_"))
