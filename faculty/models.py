from django.db import models
from django.urls import reverse
from django.utils.text import Truncator

class Department(models.Model):
    name = models.CharField("Назва", max_length=255)
    head = models.CharField("Завідувач кафедри", max_length=255, blank=True)
    
    # Meta is an optional inner class used to configure how this model behaves.
    # In our project we use it mainly to set names (verbose_name and verbose_name_plural)
    # for better readability in the Django admin interface.
    # Without Meta, Django would generate default names in English (like, "Departments" and not like "Кафедри"),
    # which is less clear for Ukrainian language
    
    class Meta:
        verbose_name = "Кафедра"
        verbose_name_plural = "Кафедри"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("department_detail", args=[str(self.id)])

class Discipline(models.Model):
    name = models.CharField("Назва дисципліни", max_length=255)
    description = models.TextField("Опис", blank=True)

    class Meta:
        verbose_name = "Дисципліна"
        verbose_name_plural = "Дисципліни"

    def __str__(self):
        return self.name

class Program(models.Model):
    name = models.CharField("Назва спеціальності", max_length=255)
    code = models.CharField("Код", max_length=50, blank=True)
    description = models.TextField("Опис", blank=True)
    coordinator_name = models.CharField("Координатор набору (ім'я)", max_length=255, blank=True)
    coordinator_contact = models.CharField("Контакт координатора", max_length=255, blank=True)
    graduation_department = models.ForeignKey(
        Department,
        verbose_name="Випускова кафедра",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="programs"
    )
    disciplines_text = models.TextField(
        "Список дисциплін (текстом)",
        blank=True,
        help_text="Введіть дисципліни через кому або у вигляді списку"
    )

    class Meta:
        verbose_name = "Спеціальність"
        verbose_name_plural = "Спеціальності"

    def __str__(self):
        return f"{self.name} ({self.code})" if self.code else self.name

    def get_absolute_url(self):
        return reverse("program_detail", args=[str(self.id)])

    def short_description(self, words=50):
        return Truncator(self.description).words(words, truncate=' …')

class Teacher(models.Model):
    name = models.CharField("Ім'я", max_length=255)
    position = models.CharField("Посада", max_length=255, blank=True)
    degree = models.CharField("Ступінь", max_length=255, blank=True)
    department = models.ForeignKey(
        Department,
        verbose_name="Кафедра",
        on_delete=models.CASCADE,
        related_name="teachers"
    )

    class Meta:
        verbose_name = "Викладач"
        verbose_name_plural = "Викладачі"

    def __str__(self):
        return self.name

class HomePage(models.Model):
    title = models.CharField("Заголовок", max_length=255, default="Факультет правничих наук")
    content = models.TextField("Текст головної сторінки", blank=True)
    contacts = models.TextField("Контакти (тел., email, адреса)", blank=True)

    class Meta:
        verbose_name = "Головна сторінка"
        verbose_name_plural = "Головна сторінка"

    def __str__(self):
        return "Контент головної сторінки"
