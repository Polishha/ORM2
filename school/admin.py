from django.contrib import admin
from .models import Teacher, Student


class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'display_teachers']
    filter_horizontal = ['teachers']  # ← удобный выбор учителей

    def display_teachers(self, obj):
        return ", ".join([teacher.name for teacher in obj.teachers.all()])

    display_teachers.short_description = 'Учителя'


admin.site.register(Teacher)
admin.site.register(Student, StudentAdmin)
