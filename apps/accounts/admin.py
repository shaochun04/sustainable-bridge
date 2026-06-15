from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import MemberProfile, User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("校園資料", {"fields": ("student_id",)}),)
    add_fieldsets = UserAdmin.add_fieldsets + (("校園資料", {"fields": ("student_id", "email")}),)
    list_display = ("username", "student_id", "email", "is_active", "is_staff")
    search_fields = ("username", "student_id", "email")


admin.site.register(MemberProfile)
