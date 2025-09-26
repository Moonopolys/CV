from django.contrib import admin

from .models import (HeaderSection, Portfolio, Skill, Summary,
                     Education, Experience, Category, Projects, Comment)
# Register your models here.
admin.site.register(HeaderSection)
admin.site.register(Portfolio)
admin.site.register(Skill)
admin.site.register(Summary)
admin.site.register(Education)
admin.site.register(Experience)
admin.site.register(Category)
admin.site.register(Projects)
admin.site.register(Comment)

