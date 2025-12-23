from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, FileResponse
from .models import Order, Client, Product, OrderItem
from .forms import OrderCreateForm
from django.db import transaction
from .services import export_orders_to_csv, generate_pdf_invoice

def dashboard(request):
    """
    Main dashboard view. Shows statistics and recent orders.
    """
    total_orders = Order.objects.count()
    total_clients = Client.objects.count()
    pending_orders = Order.objects.filter(status__in=['new', 'processing']).count()
    
    recent_orders = Order.objects.select_related('client').order_by('-created_at')[:10]

    context = {
        'total_orders': total_orders,
        'total_clients': total_clients,
        'pending_orders': pending_orders,
        'recent_orders': recent_orders,
        'page_title': 'Dashboard'
    }
    return render(request, 'core/dashboard.html', context)

def download_csv(request):
    """
    Triggers the CSV export service.
    """
    orders = Order.objects.all()
    return export_orders_to_csv(orders)

def download_invoice(request, order_id):
    """
    Triggers the PDF generation service for a specific order.
    """
    order = get_object_or_404(Order, id=order_id)
    pdf_buffer = generate_pdf_invoice(order)
    
    return FileResponse(
        pdf_buffer, 
        as_attachment=True, 
        filename=f"invoice_{order.id}.pdf"
    )

def create_order(request):
    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        
        product_ids = request.POST.getlist('product')
        quantities = request.POST.getlist('qty')

        if form.is_valid() and product_ids:
            try:
                with transaction.atomic():
                    order = form.save()
                    
                    for p_id, qty in zip(product_ids, quantities):
                        if int(qty) > 0:
                            product = Product.objects.get(id=p_id)
                            OrderItem.objects.create(
                                order=order,
                                product=product,
                                quantity=int(qty),
                                price_at_moment=product.price 
                            )
                    
                    return redirect('dashboard')
            except Exception as e:
                print(f"Error: {e}")
    else:
        form = OrderCreateForm()

    products = Product.objects.all()
    
    return render(request, 'core/order_create.html', {
        'form': form,
        'products': products
    })