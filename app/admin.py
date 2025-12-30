from django.contrib import admin
from app.models import category,articles

class P(admin.ModelAdmin):
    list_display=['category_name']
# Register your models here.
class art(admin.ModelAdmin):
    list_display=['title','author','category','status','is_trending']
    prepopulated_fields={
        'slug':('title',)
    }


admin.site.register(category,P)
admin.site.register(articles,art)