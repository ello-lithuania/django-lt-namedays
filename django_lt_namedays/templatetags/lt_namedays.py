from datetime import datetime

from django import template
from django.utils import timezone

from ..calendar import days_of, names_on

register = template.Library()


def _local(value):
    if isinstance(value, datetime) and timezone.is_aware(value):
        return timezone.localtime(value)
    return value


@register.simple_tag
def namedays(date=None):
    """{% namedays as names %} for today or {% namedays event.date as names %}"""
    return ", ".join(names_on(_local(date) if date else timezone.localdate()))


@register.filter
def nameday_names(date):
    """{% for name in event.date|nameday_names %}"""
    return names_on(_local(date)) if date else ()


@register.filter
def nameday_dates(name):
    """{{ user.first_name|nameday_dates }} gives for example '01-05, 02-18'"""
    return ", ".join(f"{month:02}-{day:02}" for month, day in days_of(str(name)))
