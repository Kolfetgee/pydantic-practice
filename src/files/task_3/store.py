from __future__ import annotations
from typing import Any, Dict


class DealsStore:
    _store: dict[int, Any]
    _instance: 'DealsStore' | None = None

    def __new__(cls) -> "DealsStore":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._store = {} # Приватное хранилише
        return cls._instance

    @property
    def store(self) -> dict[int, Any]:
        raise AttributeError('Direct store access is forbidden. Use get_store()/set_store_data().')

    def get_store(self) -> dict[int, Any]:
        return self._store

    def set_store_data(self, data: dict[int, Any]) -> None:
        self._store = data

