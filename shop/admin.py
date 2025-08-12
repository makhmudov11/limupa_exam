from django.contrib import admin

from shop.models import CategoriesModel, BrandsModel, SizesModel, ColorsModel, ProductsModel


@admin.register(CategoriesModel)
class CategoriesAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']
    ordering = ['-created_at']


@admin.register(ColorsModel)
class ColorsAdmin(admin.ModelAdmin):
    list_display = ['id', 'code']
    search_fields = ['code']


@admin.register(SizesModel)
class SizesAdmin(admin.ModelAdmin):
    list_display = ['id', 'size']
    search_fields = ['size']


@admin.register(BrandsModel)
class BrandsAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']
    ordering = ['-created_at']


@admin.register(ProductsModel)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'category', 'brand', 'color', 'size', 'price', 'quantity']
    search_fields = ['name', 'description']
    list_filter = ['category', 'brand', 'color', 'size']