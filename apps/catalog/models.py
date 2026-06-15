from django.conf import settings
from django.db import models


class Department(models.Model):
    name = models.CharField("系所名稱", max_length=100, unique=True)

    def __str__(self):
        return self.name


class Course(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="courses")
    code = models.CharField("課程代碼", max_length=30)
    name = models.CharField("課程名稱", max_length=100)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["department", "code"], name="unique_department_course")]

    def __str__(self):
        return f"{self.code} {self.name}"


class Category(models.Model):
    name = models.CharField("分類名稱", max_length=60, unique=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    isbn = models.CharField("ISBN", max_length=20, unique=True)
    title = models.CharField("書名", max_length=200)
    author = models.CharField("作者", max_length=150)
    publisher = models.CharField("出版社", max_length=150, blank=True)
    edition = models.CharField("版本", max_length=50, blank=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="books")

    def __str__(self):
        return self.title


class BookCopy(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = "AVAILABLE", "可借閱"
        BORROWED = "BORROWED", "已借出"
        INACTIVE = "INACTIVE", "已停用"

    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="copies")
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="owned_books")
    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, blank=True, related_name="book_copies")
    condition_description = models.TextField("書況說明")
    cover = models.ImageField("封面", upload_to="book_covers/", blank=True)
    status = models.CharField("狀態", max_length=10, choices=Status.choices, default=Status.AVAILABLE, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.book.title} ({self.owner.student_id})"


class ConditionPhoto(models.Model):
    book_copy = models.ForeignKey(BookCopy, on_delete=models.CASCADE, related_name="condition_photos")
    image = models.ImageField(upload_to="condition_photos/")
    caption = models.CharField("說明", max_length=150, blank=True)


class SearchLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    keyword = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

