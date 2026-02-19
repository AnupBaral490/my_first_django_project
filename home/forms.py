from django import forms
from .models import NewsletterSignup


from .models import PersonalTrainerApplication
class NewsletterForm(forms.ModelForm):
    class Meta:
        model = NewsletterSignup
        fields = ['first_name', 'last_name', 'email']


class PersonalTrainerApplicationForm(forms.ModelForm):
    class Meta:
        model = PersonalTrainerApplication
        fields = ['first_name', 'last_name', 'email', 'phone', 'qualifications', 'photo', 'document']