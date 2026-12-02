from django.contrib import admin

from .models import Category, Product, StockMovement

admin.site.register(Category)
admin.site.register(StockMovement)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["sku", "name", "category", "price", "stock"]
    list_filter = ["category"]
    search_fields = ["sku", "name"]
