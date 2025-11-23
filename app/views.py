from django.shortcuts import render, redirect
from django.conf import settings
from .models import Order,UserLogin  # ✅ import your model

def home(request):
    return render(request, "index.html")

# ZIP to City Mapping
zip_to_city = {
    "627811": "Tenkasi",
    "626123": "Sivakasi",
    "625001": "Madurai",
    "627001": "Tirunelveli",
    "627802": "Courtallam",
    "626130": "Thiruthangal",
    "626117": "Rajapalayam",
    "626125": "Srivilliputhur",
    "626125": "Virudhunagar"
}

# Waffle Menu with prices
WAFFLE_MENU = {
    "Cheese Waffle": 45,
    "Buttermilk Waffle": 45,
    "Strawberry Waffle": 50,
    "Chocolate Waffle": 80,
    "Kitkat Waffle": 90,
    "Oreo Crush Waffle": 85,
    "Sandwich Waffle": 100,
    "Chicken Waffle": 110,
    "Bubble Waffle": 120,
}


# Order Page
def order(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        address = request.POST.get('address')
        zip_code = request.POST.get('zip')
        waffle = request.POST.get('waffle')
        quantity = int(request.POST.get('quantity'))

        if zip_code not in zip_to_city:
            message = "Sorry, we do not deliver to your area."
            return render(request, 'order.html', {'message': message})

        city_name = zip_to_city[zip_code]
        unit_price = WAFFLE_MENU.get(waffle, 0)
        total_price = unit_price * quantity

        # ✅ Save to database
        order_data = Order(
            name=name,
            email=email,
            address=address,
            zip=zip_code,
            place=city_name,
            waffle=waffle,
            quantity=quantity,
            total_price=total_price
        )
        order_data.save()

        return redirect('thankyou')

    return render(request, 'order.html')

# Thank You Page
def thankyou(request):
    return render(request, 'thankyou.html')

# Add to Cart
def add_to_cart(request, item_key):
    cart = request.session.get('cart', {})
    cart[item_key] = cart.get(item_key, 0) + 1
    request.session['cart'] = cart
    return redirect('cart')

# View Cart
def cart_view(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0
    for key, quantity in cart.items():
        price = WAFFLE_MENU.get(key, 0)
        item_total = price * quantity
        items.append({
            'name': key,
            'price': price,
            'quantity': quantity,
            'total': item_total
        })
        total += item_total
    return render(request, 'cart.html', {'items': items, 'total': total})

# Clear Cart
def clear_cart(request):
    request.session['cart'] = {}
    return redirect('cart')

def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Save login data
        UserLogin.objects.create(username=username, password=password)

        return redirect('home')  # Or any page you want after login

    return render(request, 'login.html')