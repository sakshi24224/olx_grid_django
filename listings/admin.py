from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'location', 'condition', 'category', 'posted_at')
    search_fields = ('title', 'location', 'category')
    list_filter = ('condition', 'category')
