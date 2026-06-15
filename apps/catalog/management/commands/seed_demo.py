from django.core.management.base import BaseCommand

from apps.accounts.models import User
from apps.catalog.models import Book, BookCopy, Category, Course, Department
from apps.discussions.models import DiscussionThread


class Command(BaseCommand):
    help = "建立永續書橋本機展示資料"

    def handle(self, *args, **options):
        department, _ = Department.objects.get_or_create(name="資訊管理系")
        course, _ = Course.objects.get_or_create(department=department, code="DB101", defaults={"name": "資料庫管理系統"})
        category, _ = Category.objects.get_or_create(name="資訊科技")
        owner, created = User.objects.get_or_create(username="owner", defaults={"student_id": "D000001", "email": "owner@example.edu", "first_name": "書主"})
        if created:
            owner.set_password("Demo12345!")
            owner.save()
        borrower, created = User.objects.get_or_create(username="student", defaults={"student_id": "D000002", "email": "student@example.edu", "first_name": "學生"})
        if created:
            borrower.set_password("Demo12345!")
            borrower.save()
        book, _ = Book.objects.get_or_create(isbn="9789863120001", defaults={"title": "資料庫系統概論", "author": "示範作者", "publisher": "永續出版社", "edition": "第 1 版", "category": category})
        BookCopy.objects.get_or_create(book=book, owner=owner, defaults={"course": course, "condition_description": "書況良好，少量筆記。"})
        DiscussionThread.objects.get_or_create(author=borrower, title="歡迎來到永續書橋", defaults={"content": "歡迎交流教材、課程與讀書心得。"})
        self.stdout.write(self.style.SUCCESS("展示資料建立完成。帳號 owner / student，密碼 Demo12345!"))

