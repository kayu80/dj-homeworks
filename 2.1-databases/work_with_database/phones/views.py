from django.shortcuts import render, redirect, get_object_or_404

from phones.models import Phone


def index(request):
    return redirect('catalog')


def show_catalog(request):
    template = 'catalog.html'

    sort = request.GET.get('sort', 'name')
    allowed = {
        'name': 'name',        # по алфавиту
        'min_price': 'price',  # от дешёвых к дорогим
        'max_price': '-price', # от дорогих к дешёвым
    }

    phones = Phone.objects.order_by(allowed.get(sort, 'name'))

    context = {
        'phones': phones,
    }
    return render(request, template, context)


def show_product(request, slug):
    template = 'product.html'

    phone = get_object_or_404(Phone, slug=slug)

    context = {
        'phone': phone,
    }
    return render(request, template, context)

