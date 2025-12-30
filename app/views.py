from django.shortcuts import render,HttpResponse,redirect
from app.models import category,articles                    
from app.forms import registerform
from django.contrib import auth
from django.contrib.auth import authenticate,login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required(login_url='login')
def category_articles(request,cat):
    # in this views to html file we can acess the categories name from context_processors file 
    # make sure check thatr what we done here
    var=category.objects.get(category_name=cat)
    context={
        'data':articles.objects.filter(category=var.id),
        'name':var
    }
    return render(request,'category.html',context)


def home(request):
    # in this views to html file we can acess the categories name from context_processors file 
    # make sure check thatr what we done here
    data={
        # why use update_at means  which order you want and also using(-)descending or(nono) ascending 
        'articles':articles.objects.filter(status='published',is_trending=True).order_by('-updated_at'),
        'draft':articles.objects.filter(status='published',is_trending=False)
    }
    return render(request,'home.html',data)

@login_required(login_url='login')
def single_article(request,slug):
    context={
        'article':articles.objects.get(slug=slug)
    }
    return render(request,'single_article.html',context)


def register(request):
    if request.method=='POST':
        form=registerform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')  
    context={
        'register_form':registerform()
            }
    return render(request,'register.html',context)
    



# def login(request):
#     form=AuthenticationForm()
#     return render(request,'login.html',{'form':form})


def login(request):
    if request.method=='POST':
        form=AuthenticationForm(request,request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = auth.authenticate(username =  username, password = password)
            if user is not None:
                auth.login(request,user)
                return redirect('home')
        else:
            return render(request,'login.html',{'form':form})
    form = AuthenticationForm()
    return render(request,'login.html',{'form':form})


def user_logout(request):
    auth.logout(request)
    return redirect('home')





# def login(request):
#     if request.method=='GET':
#         obj=userform()
#         context={
#             'login':obj
#         }
#     else:
#         return redirect('home')
#     return render(request,'login.html',context)

# def register(request):
#     if request.method=='GET':
#         obj=registerform()
#         context={
#             'register':obj
#              }
#     else:
#         return redirect('login')
#     return render(request,'register.html',context)
