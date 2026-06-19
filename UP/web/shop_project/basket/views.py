from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from products_app.models import Product, Order, Pos_order
from .basket import Basket
from .forms import BasketAddProductForm, OrderForm


def basket_detail(request):
    basket = Basket(request)
    return render(request, 'basket/detail.html', context={'basket': basket})


@require_POST
def basket_add(request, product_id):
    basket = Basket(request)
    product = get_object_or_404(Product, pk=product_id)
    form = BasketAddProductForm(request.POST)
    if form.is_valid():
        basket.add(
            product=product,
            count=form.cleaned_data['count'],
            update_count=form.cleaned_data['reload']
        )
    return redirect('basket_detail')


def basket_remove(request, product_id):
    basket = Basket(request)
    product = get_object_or_404(Product, pk=product_id)
    basket.remove(product)
    return redirect('basket_detail')


def basket_clear(request):
    basket = Basket(request)
    basket.clear()
    return redirect('basket_detail')


@login_required
def open_order(request):
    basket = Basket(request)
    if len(basket) <= 0:
        return redirect('product_list')
    context = {'form_order': OrderForm()}
    return render(request, 'basket/order_form.html', context)


@login_required
def basket_buy(request):
    basket = Basket(request)
    if len(basket) <= 0:
        return redirect('product_list')
    form = OrderForm(request.POST)
    if form.is_valid():
        order = form.save(commit=False)
        order.user = request.user
        order.save()
        for item in basket:
            Pos_order.objects.create(
                order=order,
                product=item['product'],
                count=item['count'],
            )
        basket.clear()
        return redirect('my_orders')
    context = {'form_order': form}
    return render(request, 'basket/order_form.html', context)
