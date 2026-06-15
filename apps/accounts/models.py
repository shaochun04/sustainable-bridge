from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    student_id = models.CharField("學號", max_length=20, unique=True)
    email = models.EmailField("電子信箱", unique=True)

    REQUIRED_FIELDS = ["student_id", "email"]

    def __str__(self):
        return f"{self.student_id} {self.get_full_name() or self.username}"


class MemberProfile(models.Model):
    class Level(models.TextChoices):
        BRONZE = "BRONZE", "銅級"
        SILVER = "SILVER", "銀級"
        GOLD = "GOLD", "金級"

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    department = models.ForeignKey("catalog.Department", on_delete=models.SET_NULL, null=True, blank=True)
    grade = models.PositiveSmallIntegerField("年級", null=True, blank=True)
    credit_score = models.IntegerField("信用分數", default=100)
    sharing_points = models.PositiveIntegerField("分享點數", default=0)
    level = models.CharField("會員等級", max_length=10, choices=Level.choices, default=Level.BRONZE)

    def refresh_level(self):
        self.level = self.Level.GOLD if self.sharing_points >= 10 else self.Level.SILVER if self.sharing_points >= 3 else self.Level.BRONZE

    def __str__(self):
        return f"{self.user} - {self.get_level_display()}"

