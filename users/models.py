from django.db import models
from django.contrib.auth.models import User
import random
import datetime


class PasswordResetOTP(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    is_used = models.BooleanField(default=False)

    def is_valid(self):
        # OTP expires after 10 minutes
        expiry_time = self.created_at + datetime.timedelta(minutes=10)
        now = datetime.datetime.now(datetime.timezone.utc)
        return not self.is_used and now < expiry_time

    @staticmethod
    def generate_otp():
        return str(random.randint(100000, 999999))  # 6 digit code

    def __str__(self):
        return f"{self.user.username} - {self.otp}"