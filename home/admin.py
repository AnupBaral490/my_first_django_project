from django.contrib import admin
from home.models import Contact
from .models import NewsletterSignup



# Register your models here.
admin.site.register(Contact)
admin.site.register(NewsletterSignup)

from .models import PersonalTrainerApplication

admin.site.register(PersonalTrainerApplication)

