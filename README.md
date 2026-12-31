# Lithuanian name days for Django

Template tags and helpers for Lithuanian name days (vardadieniai), offline, all 366 days.

Documentation: <https://dovanasuvardu.lt/django-lt-namedays/>

Tests run on Django 4.2, 5.2, 6.0 and 6.1.

## Install

```sh
pip install git+https://github.com/ello-lithuania/django-lt-namedays.git
```

Add `"django_lt_namedays"` to `INSTALLED_APPS`.

## Templates

```django
{% load lt_namedays %}
Name days today: {% namedays %}
Name days on the event date: {% namedays event.date %}
{% for name in event.date|nameday_names %}<li>{{ name }}</li>{% endfor %}
{{ user.first_name|nameday_dates }}
```

- "today" and times with a time zone follow the current Django time zone
- `nameday_dates` gives month and day, for example `01-03`; many names have more than one day
- a name without a day gives an empty string

## Python

```python
from django.contrib.auth import get_user_model
from django.utils import timezone
from django_lt_namedays.calendar import celebrating, days_of, names_on

names_on(timezone.localdate())
days_of("Vida")
celebrating(get_user_model().objects.filter(is_active=True), timezone.localdate())
```

`celebrating` compares the first word of `first_name` without looking at letter case. Use `field="name"` for another attribute. It reads the people one by one, so filter a large table first.

## Good to know

The list has all 366 days and works without an internet connection. Calendars published in Lithuania differ a little, so a name can have another day elsewhere.

## Author

Made for the Lithuanian gift shop [dovanasuvardu.lt](https://dovanasuvardu.lt/), written with the help of AI (Claude).

## License

Code: MIT. Name day data in `django_lt_namedays/namedays.txt`: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
