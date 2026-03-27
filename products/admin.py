from django.contrib import admin
from django.utils.html import format_html
from .models import Product, ProductImage, Category, Review


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    fields = ['image', 'image_url', 'is_primary', 'preview']
    readonly_fields = ['preview']

    def preview(self, obj):
        url = obj.get_image
        if url:
            return format_html('<img src="{}" style="height:60px;border-radius:6px;" />', url)
        return "No image"
    preview.short_description = "Preview"


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['image_preview', 'name', 'category', 'price', 'stock', 'is_featured', 'is_active']
    list_filter = ['category', 'is_featured', 'is_new', 'is_active']
    search_fields = ['name', 'description']
    list_editable = ['price', 'stock', 'is_featured', 'is_active']
    readonly_fields = ['image_preview_large']
    inlines = [ProductImageInline]

    fieldsets = (
        ('Basic Info', {
            'fields': ('name', 'description', 'category', 'is_active', 'is_featured', 'is_new')
        }),
        ('Pricing', {
            'fields': ('price', 'original_price', 'discount_percent', 'stock')
        }),
        ('🖼 Image — Upload a file OR paste a URL (pick one)', {
            'fields': ('image', 'image_url', 'image_preview_large'),
            'description': (
                '📌 TWO WAYS TO ADD IMAGE:\n'
                '1. Upload: Click "Choose File" to upload from your computer\n'
                '2. URL: Paste any image URL (Unsplash, Google Images, etc.) in the "Image url" box — no upload needed!'
            ),
        }),
        ('Ratings', {
            'fields': ('rating', 'reviews_count'),
        }),
        ('Specifications (JSON)', {
            'fields': ('specifications',),
            'classes': ('collapse',),
        }),
    )

    def image_preview(self, obj):
        url = obj.get_image
        if url:
            return format_html('<img src="{}" style="height:45px;width:45px;object-fit:cover;border-radius:6px;" />', url)
        return "—"
    image_preview.short_description = "Image"

    def image_preview_large(self, obj):
        url = obj.get_image
        if url:
            return format_html(
                '<img src="{}" style="max-height:200px;max-width:200px;object-fit:cover;border-radius:10px;margin-top:8px;" />',
                url
            )
        return "No image yet"
    image_preview_large.short_description = "Current Image Preview"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['user', 'product', 'rating', 'created_at']
    list_filter = ['rating']
