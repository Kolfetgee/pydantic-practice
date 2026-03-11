from datetime import datetime, timedelta


USER_1 = {
    'id': 1,
    'name': 'Alex Smith',
    'username': None,
    'age': 18,
    "is_supervisor": True,
    'email': 'alex@example.com',
    'phone_number': '+7 (999) 098-23-30'
}


DEALS_DATA = [
    {
        'id': 1,
        'title': 'p1',
        'comment': 'ok',
        "created_at": datetime.now(),
        'persons_in_charge': [USER_1],
        'deal_type': 'покупка'
    },
    {
        'id': 2,
        'title': 'p2',
        'comment': 'ok',
        'created_at': datetime.now() - timedelta(1),
        'deal_type': 'продажа'
    }
]

