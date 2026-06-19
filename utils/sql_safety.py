def check_for_injection(text):

    blocked = [
        "drop",
        "delete",
        "truncate",
        "alter",
        "update",
        "insert"
    ]

    text = text.lower()

    return any(word in text for word in blocked)


def is_safe_sql(query, allow_write=False):

    if allow_write:

        return True, "allowed"

    query = query.lower()

    blocked = [
        "drop",
        "delete",
        "truncate",
        "alter",
        "update",
        "insert"
    ]

    for word in blocked:

        if word in query:

            return False, f"{word} operation blocked"

    return True, "safe"
