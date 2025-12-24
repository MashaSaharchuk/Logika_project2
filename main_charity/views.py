
from django.contrib import messages
from .models import HelpOffer
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import RequestHelp
from .forms import RequestHelpForm
from django.contrib.admin.views.decorators import staff_member_required
from .models import News
from .forms import NewsForm
from django.shortcuts import render
from .models import News


def home_view(request):
    # !!! Переконайтеся, що цей код працює і передає дані !!!
    latest_news = News.objects.all().order_by('-created_at')[:5]

    context = {
        'latest_news': latest_news,  # Ось змінна, яка йде в шаблон
    }
    return render(request, 'base.html', context)


def offer_help_view(request):
    offers = HelpOffer.objects.all().order_by('-created_at')
    return render(request, 'offer_help.html', {'offers': offers})


@login_required
def create_help_view(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        if title and description:
            HelpOffer.objects.create(
                user=request.user,
                title=title,
                description=description
            )
            messages.success(request, '💚 Допомогу успішно додано!')
            return redirect('offer_help')
        else:
            messages.error(request, 'Будь ласка, заповніть усі поля.')
    return render(request, 'create_help.html')

@login_required
def edit_offer_view(request, offer_id):
    offer = get_object_or_404(HelpOffer, id=offer_id, user=request.user)

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        if title and description:
            offer.title = title
            offer.description = description
            offer.save()
            messages.success(request, "✅ Допомогу оновлено!")
            return redirect('profile')
        else:
            messages.error(request, "Будь ласка, заповніть усі поля.")
    return render(request, 'edit_offer.html', {'offer': offer})

@login_required
def delete_offer_view(request, offer_id):
    offer = get_object_or_404(HelpOffer, id=offer_id, user=request.user)
    if request.method == 'POST':
        offer.delete()
        messages.success(request, "🗑️ Допомогу видалено!")
        return redirect('profile')
    return render(request, 'delete_offer.html', {'offer': offer})

@login_required
def request_help_view(request):
    requests = RequestHelp.objects.all().order_by('-created_at')
    return render(request, 'request_help.html', {'requests': requests})

@login_required
def create_request_help_view(request):
    if request.method == 'POST':
        form = RequestHelpForm(request.POST)
        if form.is_valid():
            req = form.save(commit=False)
            req.user = request.user
            req.save()
            return redirect('request_help')
    else:
        form = RequestHelpForm()
    return render(request, 'create_request_help.html', {'form': form})

@login_required
def mark_helped_view(request, pk):
    help_request = get_object_or_404(RequestHelp, pk=pk)
    help_request.is_helped = True
    help_request.save()
    return redirect('request_help')

def news_list(request):
    news = News.objects.all().order_by('-created_at')
    return render(request, 'news_list.html', {'news': news})



@staff_member_required

def news_create(request):
    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES)
        if form.is_valid():
            news_item = form.save(commit=False)
            news_item.save()
            return redirect('news_list')
    else:
        form = NewsForm()
    return render(request, 'news_create.html', {'form': form})


@staff_member_required
def news_edit(request, pk):
    item = get_object_or_404(News, pk=pk)

    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            return redirect('news_list')
    else:
        form = NewsForm(instance=item)

    return render(request, 'news_edit.html', {'form': form})


@staff_member_required
def news_delete(request, pk):
    item = get_object_or_404(News, pk=pk)
    item.delete()
    return redirect('news_list')
