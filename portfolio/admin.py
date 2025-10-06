from django.contrib import admin
from .models import Introduction, Qualification, Project

# Register your models here.


@admin.register(Introduction)
class IntroductionAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone']
    search_fields = ['name', 'email']
    fields = ['name', 'address', 'email', 'phone', 'bio']  # Custom field order

@admin.register(Qualification)
class QualificationAdmin(admin.ModelAdmin):
    list_display = ['education', 'institution', 'year']
    search_fields = ['education', 'institution']
    list_filter = ['year']
    fields = ['education', 'institution', 'year', 'description', 'github_link']

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at']
    search_fields = ['title', 'description']
    list_filter = ['created_at']
    fields = ['title', 'description', 'github_link']  # Title, description, link editable
    readonly_fields = ['created_at']
