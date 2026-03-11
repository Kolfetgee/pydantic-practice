from __future__ import annotations
from typing import Any
from pydantic import ValidationError
from files.task_3.store import DealsStore


class DealsRepository:
    def __init__(self, deal_model: type, db_cm: Any) -> None:
        self._deal_model: type | None = None
        self._db_cm: Any | None = None

        self.deal_model = deal_model
        self.db_cm = db_cm

    @property
    def deal_model(self) -> type:
        if self._deal_model is None:
            raise AttributeError("deal_model is not set")
        return self._deal_model

    @deal_model.setter
    def deal_model(self, value: type) -> None:
        if self._deal_model is not None:
            raise AttributeError("deal_model cannot be replaced")
        self._deal_model = value

    @deal_model.deleter
    def deal_model(self) -> None:
        raise AttributeError("deal_model cannot be deleted")

    @property
    def db_cm(self) -> Any:
        if self._db_cm is None:
            raise AttributeError("db_cm is not set")
        return self._db_cm

    @db_cm.setter
    def db_cm(self, value: Any) -> None:
        if self._db_cm is not None:
            raise AttributeError("db_cm cannot be replaced")
        self._db_cm = value

    @db_cm.deleter
    def db_cm(self) -> None:
        raise AttributeError("db_cm cannot be deleted")


    def create_deal(self, data: dict[str, Any] | list[dict[str, Any]]) -> None:
        items = data if isinstance(data, list) else [data]
        errors: list[dict[str, Any]] = []
        with self._db_cm as store:
            store_data = store.get_store()

            for raw in items:
                try:
                    deal = self.deal_model.model_validate(raw)
                    store_data[deal.id] = deal
                except ValidationError as e:
                    errors.append({'input': raw, 'errors': e.errors()})

            store.set_store_data(store_data)

        if errors:
            print('Create errors:')
            for err in errors:
                print(err['errors'])

    def get_deals(self) -> list[Any]:
        with self.db_cm as store:
            return list(store.get_store().values())

    def get_deal(self, deal_id: int):
        with self.db_cm as store:
            return store.get_store().get(deal_id)

    def delete_deal(self, deal_id: int) -> bool:
        with self.db_cm as store:
            data = store.get_store()
            if deal_id in data:
                del data[deal_id]
                store.set_store_data(data)
                return True
            return False

    def get_deals_dicts(self, by_alias: bool = True) -> list[dict[str, Any]]:
        with self.db_cm as store:
            deals = store.get_store().values()
            return [d.model_dump(by_alias=by_alias) for d in deals]


    def update_deal(
            self,
            deal_id: int,
            deal_patch: dict[str, Any] | None = None,
            user_patch: dict[str, Any] | None = None,
            user_id: int | None = None,
    ) -> bool:
        if deal_patch is None and user_patch is None:
            return False

        errors: list[dict[str, Any]] = []

        with self.db_cm as store:
            data = store.get_store()
            deal = data.get(deal_id)
            if deal is None:
                return False

            # 1) обновляем deal через dict
            deal_dict = deal.model_dump()  # snake_case ok из-за populate_by_name
            deal_dict.pop("id", None)  # id не обновляем

            if deal_patch:
                deal_dict.update(deal_patch)

            # 2) обновляем пользователя внутри сделки
            if user_patch is not None:
                if user_id is None:
                    raise ValueError("user_id is required when user_patch is provided")

                # persons_in_charge — список User
                updated_users = []
                found = False
                for u in deal.persons_in_charge:
                    if u.id == user_id:
                        u_dict = u.model_dump()
                        u_dict.update(user_patch)
                        try:
                            updated_u = u.__class__.model_validate(u_dict)
                        except ValidationError as e:
                            errors.append({"user_errors": e.errors()})
                            updated_u = u
                        updated_users.append(updated_u)
                        found = True
                    else:
                        updated_users.append(u)

                if not found:
                    return False

                deal_dict["persons_in_charge"] = updated_users

            # 3) финальная валидация сделки
            try:
                updated_deal: object = self._deal_model.model_validate(deal_dict | {"id": deal_id})
            except ValidationError as e:
                errors.append({"deal_errors": e.errors()})
                updated_deal = deal  # откат

            data[deal_id] = updated_deal
            store.set_store_data(data)

        if errors:
            print("Update errors:")
            for err in errors:
                print(err)

        return True

