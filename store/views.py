from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Category, Product, ProductImage, CartItem, Order, OrderItem
from .forms import SignUpForm, CheckoutForm, ProductForm
from django.db.models import Sum

def index(request):
    return render(request, "index.html")

def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Welcome! Your account has been created.")
            return redirect("home")
    else:
        form = SignUpForm()
    return render(request, "registration/signup.html", {"form": form})

@login_required
def home(request):
    categories = Category.objects.all()
    featured = Product.objects.filter(featured=True).order_by("-created_at")[:5]
    return render(request, "user/home.html", {"categories": categories, "featured": featured})

@login_required
def category_view(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = category.products.all()
    return render(request, "user/category.html", {"category": category, "products": products})

@login_required
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    images = product.images.all()
    return render(request, "user/product_detail.html", {"product": product, "images": images})

@login_required
def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart_item, created = CartItem.objects.get_or_create(user=request.user, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    messages.success(request, f"Added {product.title} to your cart.")
    return redirect("cart")

@login_required
def cart_view(request):
    items = CartItem.objects.filter(user=request.user).select_related("product")
    total = sum([item.line_total() for item in items])
    return render(request, "user/cart.html", {"items": items, "total": total})

@login_required
def update_cart(request):
    if request.method == "POST":
        for key, value in request.POST.items():
            if key.startswith("qty_"):
                try:
                    item_id = int(key.split("_", 1)[1])
                    qty = int(value)
                    item = CartItem.objects.get(id=item_id, user=request.user)
                    if qty <= 0:
                        item.delete()
                    else:
                        item.quantity = qty
                        item.save()
                except Exception:
                    continue
    return redirect("cart")

@login_required
def checkout(request):
    items = CartItem.objects.filter(user=request.user).select_related("product")
    if not items.exists():
        messages.info(request, "Your cart is empty.")
        return redirect("home")
    total = sum([item.line_total() for item in items])
    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.total = total
            order.save()
            for item in items:
                OrderItem.objects.create(order=order, product=item.product, price=item.product.price, quantity=item.quantity)
                # reduce stock
                if item.product.stock >= item.quantity:
                    item.product.stock -= item.quantity
                    item.product.save()
            items.delete()
            messages.success(request, "Order placed successfully!")
            return redirect("orders")
    else:
        form = CheckoutForm()
    return render(request, "user/checkout.html", {"items": items, "total": total, "form": form})

@login_required
def orders_view(request):
    orders = Order.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "user/orders.html", {"orders": orders})

# Admin dashboard (simple custom views) - require staff
def staff_required(user):
    return user.is_active and user.is_staff

@user_passes_test(staff_required)
def dashboard(request):
    total_users =  ( )
    from django.contrib.auth import get_user_model
    User = get_user_model()
    total_users = User.objects.count()
    total_products = Product.objects.count()
    total_orders = Order.objects.count()
    recent_orders = Order.objects.order_by("-created_at")[:5]
    return render(request, "admin_dashboard/dashboard.html", {
        "total_users": total_users,
        "total_products": total_products,
        "total_orders": total_orders,
        "recent_orders": recent_orders,
    })

@user_passes_test(staff_required)
def admin_users(request):
    from django.contrib.auth import get_user_model
    User = get_user_model()
    users = User.objects.order_by("-date_joined")
    return render(request, "admin_dashboard/users.html", {"users": users})

@user_passes_test(staff_required)
def admin_products(request):
    products = Product.objects.order_by("-created_at")
    return render(request, "admin_dashboard/products.html", {"products": products})

@user_passes_test(staff_required)
def admin_orders(request):
    orders = Order.objects.order_by("-created_at")
    return render(request, "admin_dashboard/orders.html", {"orders": orders})

@user_passes_test(staff_required)
def create_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        files = request.FILES.getlist("images")
        if form.is_valid():
            product = form.save()
            for f in files:
                ProductImage.objects.create(product=product, image=f)
            messages.success(request, "Product created.")
            return redirect("admin_products")
    else:
        form = ProductForm()
    return render(request, "admin_dashboard/products.html", {"form": form})
