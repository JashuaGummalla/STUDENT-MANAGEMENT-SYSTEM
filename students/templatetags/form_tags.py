from django import template

register = template.Library()  # Create a template Library object

@register.filter(name='add_class')  # Register custom filter named 'add_class'
def add_class(field, css):
    # Renders the form field widget with the CSS class added
    return field.as_widget(attrs={"class": css})

