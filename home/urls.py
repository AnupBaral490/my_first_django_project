from django.contrib import admin
from django.urls import path, include
from home import views
from django.urls import path

from django.conf import settings
from django.conf.urls.static import static


#Django admin header customization

admin.site.site_header = "Login to Developer Anup and Kalyan"
admin.site.site_title = "Welcome to Anup's and Kalyan's Dashboard"
admin.site.index_title = "Welcome to this Portal"

urlpatterns = [
   # path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('about', views.about, name='about'),
    path('projects', views.projects, name='projects'),
    path('contact/', views.contact, name='contact'),
    path('appoint/', views.appoint, name='appoint'),
    path('newsletter/', views.newsletter_signup, name='newsletter_signup'),
    path('personal-training-courses/', views.personal_training_courses, name='personal_training_courses'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
   

   





