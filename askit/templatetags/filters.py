from django import template
from django.utils.html import conditional_escape
from django.utils.safestring import mark_safe
import markdown

register = template.Library()


@register.filter(needs_autoescape=True)
def md_to_html(value, autoescape=True):
    if autoescape:
        esc = conditional_escape
    else:
        esc = lambda x: x
    return mark_safe(markdown.markdown(esc(value)))
