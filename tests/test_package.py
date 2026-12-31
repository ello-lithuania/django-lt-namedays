from datetime import date, datetime, timedelta, timezone as tz
from types import SimpleNamespace
from unittest import mock

from django.template import Context, Template
from django.test import SimpleTestCase, override_settings

from django_lt_namedays.calendar import celebrating, days_of, names_on


def render(text, **context):
    return Template("{% load lt_namedays %}" + text).render(Context(context))


class CalendarTest(SimpleTestCase):
    def test_every_day_has_names(self):
        for n in range(366):
            day = date(2028, 1, 1) + timedelta(n)
            self.assertTrue(names_on(day), day)

    def test_lookup(self):
        self.assertIn("Genovait\u0117", names_on(date(2027, 1, 3)))
        self.assertIn((1, 3), days_of(" genovait\u0117 "))
        self.assertIn((1, 3), days_of("Genovaite\u0307"))
        self.assertEqual(days_of("Nobody"), ())

    def test_celebrating(self):
        people = [SimpleNamespace(first_name=n) for n in ["Vida", "vida Ona", "Jonas", "", None]]
        self.assertEqual(celebrating(people, date(2027, 1, 3)), people[:2])


class TemplateTest(SimpleTestCase):
    def test_date(self):
        day = date(2027, 1, 3)
        self.assertTrue(render("{% namedays d %}", d=day).startswith("Genovait\u0117, Vida, "))
        self.assertTrue(render("{% for n in d|nameday_names %}{{ n }};{% endfor %}", d=day).startswith("Genovait\u0117;Vida;"))
        self.assertIn("01-03", render("{{ 'Vida'|nameday_dates }}"))
        self.assertEqual(render("{% for n in d|nameday_names %}x{% endfor %}{{ 'Nobody'|nameday_dates }}", d=None), "")

    @override_settings(USE_TZ=True, TIME_ZONE="Europe/Vilnius")
    def test_today_and_aware_times_follow_the_time_zone(self):
        late = datetime(2027, 1, 2, 23, 0, tzinfo=tz.utc)
        expected = ", ".join(names_on(date(2027, 1, 3)))
        self.assertEqual(render("{% namedays d %}", d=late), expected)
        with mock.patch("django.utils.timezone.now", return_value=late):
            self.assertEqual(render("{% namedays %}"), expected)
