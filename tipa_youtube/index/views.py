from django.shortcuts import render, redirect, get_object_or_404
from .models import Category, Video
from .forms import RegForm
from django.contrib.auth.models import User
from django.contrib.auth import login, logout
from django.views import View
# Create your views here.

def home_page (request):
    videos = Video.objects.all()
    categories = Category.objects.all()
    context = {
        'videos': videos,
        'categories': categories
    }

    return render(request, 'home.html', context)

def category_page(request, pk):
    # Достаем данные из БД
    category = Category.objects.get(id=pk)
    videos = Video.objects.filter(video_category=category)
    categories = Category.objects.all()
    # Передаем данные на Frontend
    context = {
        'category': category,
        'videos': videos,
        'categories': categories
    }
    return render(request, 'category.html', context)

def video_page (request, pk):
    video = Video.objects.get(id=pk)
    categories = Category.objects.all()
    context = {
        'categories': categories,
        'video': video
    }

    return render(request, 'video_page.html', context)

def my_video (request):
    videos = Video.objects.filter(user_id=request.user.id)
    categories = Category.objects.all()
    context = {
        'categories': categories,
        'videos': videos
    }

    return render(request, 'my_video.html', context)

class Register(View):
    template_file = 'registration/register.html'

    def get(self, request):
        context = {'form': RegForm}
        return render(request, self.template_file, context)

    def post(self, request):
        form = RegForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password2')

            user = User.objects.create_user(username=username,
                                            email=email,
                                            password=password)
            user.save()
            login(request, user)
            return redirect('/')

def logout_view(request):
    logout(request)
    return redirect('/')

def add_video(request):
    if request.method == 'POST':
        category_id = request.POST.get('video_category')
        category = get_object_or_404(Category, pk=category_id)

        Video.objects.create(
            user_id=request.user.id,                        # если FK на пользователя
            video_name=request.POST['video_name'],
            video_des=request.POST['video_des'],
            video_file=request.FILES['video_file'],
            video_preview=request.FILES['video_preview'],
            video_category=category
        )
        return redirect('my_video')

    # GET: рендерим форму
    categories = Category.objects.all()
    return render(request, 'add_video.html', {'categories': categories})