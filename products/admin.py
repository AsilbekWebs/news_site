from django.contrib import admin
from .models import News

# Register your models here.
@admin.register(News)
class NewAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'created_at', 'country', 'photo')
    list_filter = ('category', 'title', 'country')
    search_fields = ('title', 'category',  )


