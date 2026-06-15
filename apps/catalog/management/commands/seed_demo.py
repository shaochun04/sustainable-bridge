from django.core.management.base import BaseCommand

from apps.accounts.models import User
from apps.catalog.models import Book, BookCopy, Category, Course, Department
from apps.discussions.models import DiscussionThread


DEMO_BOOKS = [
    {
        "isbn": "9789863120001",
        "title": "資料庫系統概論",
        "author": "示範作者",
        "publisher": "永續出版社",
        "edition": "第 1 版",
        "category": "資訊科技",
        "course_code": "DB101",
        "course_name": "資料庫管理系統",
        "condition": "書況良好，少量筆記。",
    },
    {
        "isbn": "9789864340002",
        "title": "Python 程式設計入門",
        "author": "林程式",
        "publisher": "校園資訊出版",
        "edition": "第 3 版",
        "category": "程式設計",
        "course_code": "CS101",
        "course_name": "程式設計",
        "condition": "封面有輕微使用痕跡，內頁完整。",
    },
    {
        "isbn": "9789864340003",
        "title": "Django 網站開發實務",
        "author": "陳網站",
        "publisher": "校園資訊出版",
        "edition": "第 2 版",
        "category": "程式設計",
        "course_code": "WEB201",
        "course_name": "網頁程式設計",
        "condition": "近全新，無畫記。",
    },
    {
        "isbn": "9789864340004",
        "title": "資料結構與演算法",
        "author": "王演算",
        "publisher": "科技教育出版社",
        "edition": "第 5 版",
        "category": "資訊科技",
        "course_code": "CS202",
        "course_name": "資料結構",
        "condition": "部分章節有螢光筆標記，不影響閱讀。",
    },
    {
        "isbn": "9789864340005",
        "title": "管理資訊系統",
        "author": "李管理",
        "publisher": "商管學苑",
        "edition": "第 8 版",
        "category": "企業管理",
        "course_code": "MIS201",
        "course_name": "管理資訊系統",
        "condition": "書角略有磨損，內容保存良好。",
    },
    {
        "isbn": "9789864340006",
        "title": "統計學：商業與管理應用",
        "author": "張統計",
        "publisher": "商管學苑",
        "edition": "第 4 版",
        "category": "數學統計",
        "course_code": "STAT101",
        "course_name": "統計學",
        "condition": "內頁有少量計算筆記。",
    },
    {
        "isbn": "9789864340007",
        "title": "微積分基礎與應用",
        "author": "周數學",
        "publisher": "大學教育出版",
        "edition": "第 6 版",
        "category": "數學統計",
        "course_code": "MATH101",
        "course_name": "微積分",
        "condition": "保存良好，附部分習題解答筆記。",
    },
    {
        "isbn": "9789864340008",
        "title": "經濟學原理",
        "author": "黃經濟",
        "publisher": "大學教育出版",
        "edition": "第 7 版",
        "category": "經濟學",
        "course_code": "ECON101",
        "course_name": "經濟學",
        "condition": "封面完整，前兩章有重點畫線。",
    },
    {
        "isbn": "9789864340009",
        "title": "會計學原理",
        "author": "吳會計",
        "publisher": "商管學苑",
        "edition": "第 9 版",
        "category": "會計財務",
        "course_code": "ACCT101",
        "course_name": "初級會計學",
        "condition": "書況普通，無缺頁。",
    },
    {
        "isbn": "9789864340010",
        "title": "大學英文閱讀與寫作",
        "author": "Emily Chen",
        "publisher": "語言學習社",
        "edition": "第 2 版",
        "category": "語言學習",
        "course_code": "ENG101",
        "course_name": "大學英文",
        "condition": "近全新，附課文單字註記。",
    },
    {
        "isbn": "9789864340011",
        "title": "永續發展與循環經濟",
        "author": "許永續",
        "publisher": "綠色未來出版",
        "edition": "第 1 版",
        "category": "永續發展",
        "course_code": "SDG101",
        "course_name": "永續發展概論",
        "condition": "全新，無任何畫記。",
    },
]


class Command(BaseCommand):
    help = "建立永續書橋本機展示資料"

    def handle(self, *args, **options):
        department, _ = Department.objects.get_or_create(name="資訊管理系")
        owner = self.ensure_user("owner", "D000001", "owner@example.edu", "書主")
        student = self.ensure_user("student", "D000002", "student@example.edu", "學生")

        created_books = 0
        created_copies = 0
        for index, data in enumerate(DEMO_BOOKS):
            category, _ = Category.objects.get_or_create(name=data["category"])
            course, _ = Course.objects.get_or_create(
                department=department,
                code=data["course_code"],
                defaults={"name": data["course_name"]},
            )
            book, book_created = Book.objects.update_or_create(
                isbn=data["isbn"],
                defaults={
                    "title": data["title"],
                    "author": data["author"],
                    "publisher": data["publisher"],
                    "edition": data["edition"],
                    "category": category,
                },
            )
            copy_owner = owner if index % 2 == 0 else student
            _, copy_created = BookCopy.objects.get_or_create(
                book=book,
                owner=copy_owner,
                defaults={
                    "course": course,
                    "condition_description": data["condition"],
                },
            )
            created_books += int(book_created)
            created_copies += int(copy_created)

        DiscussionThread.objects.get_or_create(
            author=student,
            title="歡迎來到永續書橋",
            defaults={"content": "歡迎交流教材、課程與讀書心得。"},
        )
        self.stdout.write(
            self.style.SUCCESS(
                f"展示資料完成：新增 {created_books} 筆書目、{created_copies} 本可借書籍。"
            )
        )

    @staticmethod
    def ensure_user(username, student_id, email, first_name):
        user, created = User.objects.get_or_create(
            username=username,
            defaults={
                "student_id": student_id,
                "email": email,
                "first_name": first_name,
            },
        )
        if created:
            user.set_password("Demo12345!")
            user.save()
        return user
