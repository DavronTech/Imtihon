from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Category
from .forms import ProductForm, CategoryForm



def home(request):
    products = Product.objects.order_by('-id')[:6]
    categories = Category.objects.all()
    context = {'products': products,'categories': categories}
    return render(request, 'home.html', context)

def category_list(request):
    categories = Category.objects.all()
    return render( request, 'category_list.html', {'categories': categories} )

def category_create(request):
    form = CategoryForm(request.POST or None )
    if form.is_valid():
        form.save()
        return redirect('category-list')
    return render( request, 'category_create.html', {'form': form} )

def category_update(request, pk):
    category = get_object_or_404(Category,pk=pk)
    form = CategoryForm(
        request.POST or None,
        instance=category)
    if form.is_valid():
        form.save()
        return redirect('category-list')
    return render( request,'category_update.html',{'form': form})

def category_delete(request, pk):
    category = get_object_or_404( Category, pk=pk)
    if request.method == 'POST':
        category.delete()
        return redirect('category-list')
    return render(  request, 'category_delete.html', {'category': category} )

def product_list(request):
    query = request.GET.get('q')
    products = Product.objects.all()
    if query:
        products = products.filter( name__icontains=query )
    return render( request, 'product_list.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404( Product,pk=pk)
    return render(request,'product_detail.html',{'product': product})

def product_create(request):
    form = ProductForm(request.POST or None,request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('product-list')
    return render( request, 'product_create.html', {'form': form} )

def product_update(request, pk):
    product = get_object_or_404( Product, pk=pk)
    form = ProductForm(
        request.POST or None,
        request.FILES or None,
        instance=product)
    if form.is_valid():
        form.save()
        return redirect( 'product-detail',pk=pk)
    return render(request,'product_update.html',{'form': form})


def product_delete(request, pk):
    product = get_object_or_404(Product,pk=pk)

    if request.method == 'POST':
        product.delete()
        return redirect('product-list')
    return render( request,'product_delete.html', {'product': product})

