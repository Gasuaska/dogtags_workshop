from django.contrib import admin
from django.utils.html import format_html

from .models import Order


class OrderAdmin(admin.ModelAdmin):
    
    def status_badge(self, obj):
        colors = {
            'in_progress': ('-----', '#ffc107'),
            'send': ('-----', '#1010aa'),
            'done': ('-----', '#28a745'),
            'declined': ('-----', '#dc3545'),
        }

        label, color = colors.get(obj.status, ('-----', '#ffc107'))

        return format_html(
            '<span style="padding:4px 10px; margin: 3px; border-radius:4px; '
            'color:white; background-color:{}; font-size:12px;">{}</span>',
            color,
            label
        )

    status_badge.short_description = 'Статус цветной'
    
    list_display = ( 
        'pet_name', 'status_badge', 'status', 'shape', 'material',
        'phone_numbers_stamping',
    )
    list_display_links = ('pet_name',)
    search_fields = ( 
        'pet_name', 'animal_type', 'breed', 'shape', 'material',
        'phone_numbers_stamping', 'description', 'customer_name',
        'phone_numbers_sending', 'city', 'pickup_point',
    )
    list_editable = ('status', 'shape', 'material', 'phone_numbers_stamping',)
    list_filter = ('status', 'city', 'order_source', 'created_at')

    


admin.site.register(Order, OrderAdmin)
