def input_non_empty(prompt):
    value = input(prompt).strip()
    if not value:
        raise ValueError("Input cannot be empty")
    return value
