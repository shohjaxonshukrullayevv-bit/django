from gc import get_objects

from django.shortcuts import render, get_object_or_404

from app.models import ProductModel

def index(request):
    products = ProductModel.objects.all()
    context = {'products': products}
    return render(request, 'app/index.html', context)

def product(request, pk):
    products = get_object_or_404(ProductModel, pk=pk)
    context = {'products': products}
    return render(request, 'app/product.html', context)


