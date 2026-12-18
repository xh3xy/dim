from src.core.enums.permission import Permission


def is_granted(requested: list[Permission], current: list[Permission]) -> bool:
    if Permission.ALL in current:
        return True

    return set(current).issuperset(requested)
