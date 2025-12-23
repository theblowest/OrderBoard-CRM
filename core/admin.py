from django.contrib import admin

from django.contrib import admin
from .models import Client, Product, Order, OrderItem

class OrderItemInline(admin.TabularInline):
    """
    Allows adding products directly inside the order page.
    Displayed as a table (Tabular).
    """
    model = OrderItem
    extra = 1  
    readonly_fields = ('total_cost',)
    
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    # What to display in the order list
    list_display = ('id', 'client', 'status', 'display_total_price', 'display_next_action', 'created_at')
    
    # Filters on the right (very convenient for managers)
    list_filter = ('status', 'is_paid', 'created_at')
    
    # Search by client name
    search_fields = ('client__name', 'client__email')
    
    # Enable editing order items directly within the order
    inlines = [OrderItemInline]
    
    # Fields that cannot be edited manually (computed fields)
    readonly_fields = ('created_at', 'updated_at')

    # Query optimization (so Django does not make 100 DB queries for 100 orders)
    list_select_related = ('client',)

    # --- Custom methods for display in the list ---

    @admin.display(description="Total")
    def display_total_price(self, obj):
        # Use the model property
        return f"{obj.total_price}$"

    @admin.display(description="⚡ Next action")
    def display_next_action(self, obj):
        return obj.next_action

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email')
    search_fields = ('name', 'email')

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock')
    list_editable = ('price', 'stock')
    search_fields = ('name',)

