
from django.contrib.auth.base_user import BaseUserManager


class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        # Email bo'sh bo'lmasligi kerak
        if not email:
            raise ValueError("Foydalanuvchi uchun email kiritish majburiy.")

        # Emailni normalize qilamiz (kichik harf va formatlash)
        email = self.normalize_email(email)

        # Yangi foydalanuvchi obyektini yaratamiz
        user = self.model(email=email, **extra_fields)

        # Parolni xesh qilib saqlaymiz
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        # Superuser uchun kerakli flaglar
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        # Agar noto‘g‘ri bo‘lsa xatolik beramiz
        if extra_fields.get('is_staff') is not True:
            raise ValueError("Superuser is_staff=True bo‘lishi kerak.")
        if extra_fields.get('is_superuser') is not True:
            raise ValueError("Superuser is_superuser=True bo‘lishi kerak.")

        return self.create_user(email, password, **extra_fields)
