from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('list_weights')
    else:
        form = UserCreationForm()
    return render(request, 'greeting/signup.html', {'form': form})

class CustomLoginView(LoginView):
    template_name = 'greeting/login.html'
    authentication_form = AuthenticationForm

from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required(login_url='/login/')
def about_us(request):
    return render(request, 'greeting/about-us.html')

# from django.shortcuts import render, redirect
# from django.contrib.auth.decorators import login_required
# from django.contrib.auth import logout

# @login_required(login_url='/login/')
# def logout_view(request):
#     if request.method == 'POST':
#         logout(request)
#         return redirect('login')

#     context = {
#         'user': request.user
#     }

#     return render(request, 'logout.html', context)

from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.shortcuts import render, redirect

@login_required(login_url='/login/')
def confirm_logout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')  # Or redirect to homepage if you have one

    return render(request, 'greeting/confirm_logout.html')
