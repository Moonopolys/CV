from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


#  <=============== HOME SECTION STARTS ===============>
class HeaderSection(models.Model):
    name = models.CharField(max_length=255)
    background = models.ImageField(upload_to='images/', null=True, blank=True)
    job = models.CharField(max_length=100)

    def __str__(self):
        return self.name
#  <=============== HOME SECTION ENDS ===============>


#  <=============== ABOUT SECTION STARTS ===============>
class Portfolio(models.Model):
    about_self = models.TextField()
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='images/')
    title = models.CharField(max_length=100, verbose_name="Your job")
    birthday = models.DateField()
    age = models.IntegerField(default=0)
    degree = models.CharField(max_length=250)
    phone = models.CharField(max_length=100)
    email = models.EmailField()
    city = models.CharField(max_length=200)
    freelance = models.BooleanField(default=False)
    facebook = models.CharField(max_length=255, null=True, blank=True)
    twitter = models.CharField(max_length=255, null=True, blank=True)
    instagram = models.CharField(max_length=255, null=True, blank=True)
    telegram = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return f"{self.title} — {self.name if hasattr(self, 'name') else 'Portfolio'}"


class Skill(models.Model):
    name = models.CharField(max_length=255, verbose_name="Skill name")
    percentage = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )

    def __str__(self):
        return f"{self.name} ({self.percentage}%)"
#  <=============== ABOUT SECTION ENDS ===============>


#  <=============== RESUME SECTION STARTS ===============>
class Summary(models.Model):
    name = models.CharField(max_length=255)
    about = models.TextField()
    city = models.CharField(max_length=255)
    phone = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.name


class Education(models.Model):
    name = models.CharField(max_length=255, verbose_name="Education name")
    started = models.IntegerField(default=0)
    duration = models.CharField(max_length=10)
    city = models.CharField(max_length=250)
    info = models.TextField(verbose_name="Information")

    def __str__(self):
        return self.name


class Experience(models.Model):
    name = models.CharField(max_length=255, verbose_name="Experience Title")
    started = models.IntegerField(default=0)
    duration = models.CharField(max_length=10)
    city = models.CharField(max_length=250)
    info = models.TextField(verbose_name="Information")

    def __str__(self):
        return self.name
#  <=============== RESUME SECTION ENDS ===============>


#  <=============== PORTFOLIO SECTION STARTS ===============>
class Category(models.Model):
    name = models.CharField(max_length=150, unique=True)

    def __str__(self):
        return self.name


class Projects(models.Model):
    text = models.TextField(verbose_name="Resume Info")
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    image = models.ImageField(upload_to="images/")

    def __str__(self):
        return f"{self.category.name} project"
#  <===============  PORTFOLIO SECTION ENDS  ===============>


#  <===============  COMMENTS SECTION ENDS  ===============>
class Comment(models.Model):
    text = models.CharField(max_length=500)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created = models.DateTimeField(auto_now_add=True, verbose_name="Send time")
    email = models.EmailField()

    def __str__(self):
        return self.user.username

    class Meta:
        ordering = ['-created']
#  <===============  COMMENTS SECTION ENDS  ===============>