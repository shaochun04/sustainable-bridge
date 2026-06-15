from django.contrib import admin

from .models import Book, BookCopy, Category, ConditionPhoto, Course, Department, SearchLog

admin.site.register([Department, Course, Category, Book, ConditionPhoto, SearchLog])


@admin.register(BookCopy)
class BookCopyAdmin(admin.ModelAdmin):
    list_display = ("book", "owner", "course", "status", "created_at")
    list_filter = ("status", "book__category")
    search_fields = ("book__title", "book__isbn", "owner__student_id")
