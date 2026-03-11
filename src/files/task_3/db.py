from __future__ import annotations

from files.task_3.store import DealsStore
from settings.settings import Settings


class FakeDBConnection:
    def __init__(self, settings: Settings, store: DealsStore) -> None:
        self._settings = settings
        self._store = store

    def __enter__(self) -> DealsStore:
        print('DB URL:', self._settings.db_url)
        print('DB connected')
        return self._store

    def __exit__(self, exc_type, exc, tb) -> bool:
        print('DB URL:', self._settings.db_url)
        print('DB disconnected')
        return False


