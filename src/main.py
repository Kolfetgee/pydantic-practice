from pydantic import ValidationError

from settings.settings import Settings

from files.task_2 import test_validate_call

from files.task_3.schemas import Deal
from files.task_3.store import DealsStore
from files.task_3.db import FakeDBConnection
from files.task_3.repository import DealsRepository
from files.task_3.const import DEALS_DATA


def main() -> None:
    # Task 1: Settings
    settings = Settings()
    print("DB URL:", settings.db_url)

    # Task 2: validate_call
    test_validate_call()

    # Task 3: Repository + Store + Context manager
    store = DealsStore()
    db_cm = FakeDBConnection(settings, store)
    repo = DealsRepository(Deal, db_cm)

    repo.create_deal(DEALS_DATA)

    deals = repo.get_deals()
    print("deals_count:", len(deals))

    print("deals_dicts:", repo.get_deals_dicts())

    # Update deal title (if exists)
    if deals:
        deal_id = deals[0].id
        repo.update_deal(deal_id, deal_patch={"title": "updated"})
        print("updated_title:", repo.get_deal(deal_id).title)

    # Property protections
    try:
        repo.deal_model = Deal
    except AttributeError as e:
        print("replace blocked:", e)

    try:
        del repo.deal_model
    except AttributeError as e:
        print("delete blocked:", e)


if __name__ == "__main__":
    main()

