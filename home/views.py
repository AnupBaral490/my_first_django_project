from django.shortcuts import render, HttpResponse
from home.models import Contact
from django.shortcuts import render, redirect
from .forms import NewsletterForm

from .forms import PersonalTrainerApplicationForm


def personal_training_courses(request):
    return render(request, 'personal-training-courses.html')

def home(request): 
    #return HttpResponse("This is my homepage(/)")
    context = {'name': 'anup', 'course': 'Django'}
    return render(request, 'home.html', context)

def about(request): 
    #return HttpResponse("This is my homepage(/about)")
    return render(request, 'about.html')


def projects(request): 
    #return HttpResponse("This is my homepage(/projects)")
    return render(request, 'projects.html')

def appoint(request):
    return render(request, 'appoint.html')


def contact(request): 
    if request.method=="POST":
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        desc = request.POST['desc']
        #print(name, email, phone, desc)

        contact = Contact(name=name, email=email, phone=phone, desc=desc)
        contact.save()
        print("The data has been written to the db")
    #return HttpResponse("This is my homepage(/contact)")
    return render(request, 'contact.html')



from .models import NewsletterSignup  # Assuming this is the model for newsletter


def newsletter_signup(request):
    if request.method=="POST":
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        email = request.POST['email']

        newsletter_signup = NewsletterSignup(first_name=first_name, last_name=last_name, email=email)
        newsletter_signup.save()
        print("The data has been written to the db")
    return render(request, 'home.html')
        
#def personal_trainer_application(request):
 #   if request.method == 'POST':
  #     last_name = request.POST['last_name']
   #     email = request.POST['email']
    #    phone = request.POST['phone']
     #   qualifications = request.POST['qualifications']
      #  photo = request.POST['photo']
       # document = request.POST['document']


        #PersonalTrainer_Application_Form = PersonalTrainerApplicationForm(first_name=first_name, last_name=last_name, email=email, phone=phone, qualifications=qualifications, photo=photo, document=document)
        #PersonalTrainer_Application_Form.save()
        #print("The data has been written to the db")
    #return render(request, personal_training_courses.html)


from django.shortcuts import render, redirect
from .forms import PersonalTrainerApplicationForm

def personal_trainer_application(request):
    if request.method == 'POST':
        form = PersonalTrainerApplicationForm(request.POST, request.FILES)  # Include request.FILES
        
        if form.is_valid():
            form.save()
            print("Data saved successfully!")
            return redirect('personal_training_courses')  # Redirect to avoid resubmission on refresh
        else:
            print("Form errors:", form.errors)  # Debugging: Print form errors if invalid

    else:
        form = PersonalTrainerApplicationForm()

    return render(request, 'personal-training-courses.html', {'form': form})  # Pass form to template

