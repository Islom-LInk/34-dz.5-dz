from django.db import models

# Create your models here.
class MyBaseInfo(models.Model):
    first_name = models.CharField(max_length=100,verbose_name="Имя")
    last_name = models.CharField(max_length=100,verbose_name="Фамилия")
    descriptions = models.TextField(verbose_name="Описание (о себе)")
    image = models.ImageField(verbose_name="Фото")
    age = models.PositiveIntegerField(verbose_name="Возраст")
    hobby = models.CharField( max_length=255,verbose_name="Хобби")
    work = models.CharField( max_length=255,verbose_name="Направления деятельности")
    profession = models.CharField(max_length=150,verbose_name="Профессия" )
    phone_number = models.CharField(max_length=20,verbose_name="Номер телефона")
    email = models.EmailField(verbose_name="Email")

    def __str__(self):
        return self.first_name




    class Meta:
        verbose_name = "1) Настройка сайта"
        verbose_name_plural = "1) Настройка сайта"
