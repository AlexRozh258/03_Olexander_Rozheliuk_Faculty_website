from django.contrib import admin
from .models import Department, Discipline, Program, Teacher, HomePage

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name", "head")
    search_fields = ("name", "head")

@admin.register(Discipline)
class DisciplineAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)

@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "coordinator_name", "coordinator_contact", "graduation_department")
    list_filter = ("graduation_department",)
    search_fields = ("name", "code", "coordinator_name")

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("name", "position", "degree", "department")
    list_filter = ("department",)
    search_fields = ("name",)

@admin.register(HomePage)
class HomePageAdmin(admin.ModelAdmin):
    list_display = ("title",)
