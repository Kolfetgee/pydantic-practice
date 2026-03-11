from pydantic import validate_call


@validate_call
def sum_two(a: int, b: int) -> int:
    return a + b