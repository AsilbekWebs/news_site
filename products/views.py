from django.shortcuts import render, redirect
from .models import News

def news_list(request):
    news = News.objects.all().order_by('-created_at')

    context = {
        'news': news
    }
    return render(request, 'list.html', context)








def news_created(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        category = request.POST.get('category')
        country = request.POST.get('country')
        created_at = request.POST.get('created_at')
        photo = request.FILES.get('photo')
        if photo:
            News.objects.create(
                title=title,
                category=category,
                country=country,
                photo=photo,
            )
        else:
            News.objects.create(
                title=title,
                category=category,
                country=country,
            )

        return redirect('list')
    return render(request, 'create.html')


def news_detail(request, pk):
    news = News.objects.filter(pk = pk).first()
    context = {
        'news': news
    }
    return render(request, 'detail.html', context)









def news_update(request, pk):
    new = News.objects.filter(pk=pk).first()
    if request.method == 'POST':
        new.title = request.POST.get('title')
        new.category = request.POST.get('category')
        new.country = request.POST.get('country')

        new_photo = request.FILES.get('photo')
        if new_photo:
            new.photo = new_photo

        new.save()
        return redirect('detail', pk=new.pk)

    context = {
        'news': new
    }
    return render(request, 'update.html', context)

def news_delete(request, pk):
    news = News.objects.filter(pk = pk).first()
    if request.method == 'POST':
        news.delete()
        return redirect('list')

    context = {
        'news': news
    }
    return render(request, 'delete.html', context)