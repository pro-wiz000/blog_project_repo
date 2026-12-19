from django.contrib import admin
from .models import Category, Post, Comment


# @admin.register(Category)
# class CategoryAdmin(admin.ModelAdmin):
#     list_display = ('name', 'slug')
#     prepopulated_fields = {'slug': ('name',)}


# @admin.register(Post)
# class PostAdmin(admin.ModelAdmin):
#     list_display = (
#         'title',
#         'author',
#         'category',
#         'status',
#         'featured',
#         'created_at'
#     )

#     list_filter = ('status', 'category', 'featured')
#     search_fields = ('title', 'content')
#     prepopulated_fields = {'slug': ('title',)}


# @admin.register(Comment)
# class CommentAdmin(admin.ModelAdmin):
#     list_display = ('author', 'post', 'created_at', 'active')
#     list_filter = ('active',)




@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'author',
        'status',
        'featured',
        'created_at',
    )

    list_filter = (
        'status',
        'featured',
        'category',
    )

    list_editable = (
        'featured',
        'status',
    )

    prepopulated_fields = {
        'slug': ('title',)
    }


admin.site.register(Category)
admin.site.register(Comment)
