from django.contrib import admin
from .models import Product

# Register your models here.

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'sku', 'quantity', 'reorder_level', 'is_low_stock', 'product_image')
    search_fields = ('name', 'sku')

    def product_image(self, obj):
        if obj.image:
            return f"✅ Uploaded"
        return "❌ No Image"
    product_image.short_description = "Image"
