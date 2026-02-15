from django.db import models

# Create your models here.

class MySkills(models.Model):
    title = models.CharField(max_length=150, verbose_name="Название навыка")
    description = models.TextField(verbose_name="Описание навыка")
    image = models.ImageField(verbose_name="Фото навыка")
    tags = models.CharField(max_length=255, verbose_name="Теги")
    level = models.PositiveIntegerField(max_length=100, verbose_name="Уровень владения",)


    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Навык"
        verbose_name_plural = "Навыки"
