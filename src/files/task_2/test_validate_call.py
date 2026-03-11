from pydantic import ValidationError
from files.task_2.validate_call import sum_two


def test_validate_call() -> None:
    try:
        print("OK", sum_two(2, 3))
        print("BAD", sum_two("a", "b"))
    except ValidationError as e:
        print("ValidationError:", e.errors())
    finally:
        print("finally: done")