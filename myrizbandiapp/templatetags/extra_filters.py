from django import template

register = template.Library()

@register.filter
def zip_lists(a, b):
    return zip(a, b)

@register.filter
def field(form, name):
    """Get a form field by dynamic name"""
    return form[name]

@register.simple_tag
def product_field(form, i, suffix):
    """
    Returns the form field for productXX_suffix
    Example: {% product_field form 1 'type' %}
    """
    field_name = f"product{i:02d}_{suffix}"
    return form[field_name]