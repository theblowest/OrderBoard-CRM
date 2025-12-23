from django.db import models
from django.utils import timezone

class Client(models.Model):
    """
    Client model.
    Contains basic information: name, email, phone.
    """
    name = models.CharField("Name", max_length=100)
    email = models.EmailField("Email", unique=True)
    phone = models.CharField("Phone", max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.email})"

    class Meta:
        verbose_name = "Client"
        verbose_name_plural = "Clients"


class Product(models.Model):
    """
    Product model.
    Stores name, price, and stock quantity.
    We use DecimalField for money to avoid float rounding errors.
    """
    name = models.CharField("Name", max_length=200)
    price = models.DecimalField("Price", max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField("Stock quantity", default=0)
    
    def __str__(self):
        return f"{self.name} - {self.price} $"

    class Meta:
        verbose_name = "Product"
        verbose_name_plural = "Products"


class Order(models.Model):
    """
    Order model.
    Connects clients and products. Contains status and Next Action logic.
    """
    STATUS_CHOICES = [
        ('new', 'New'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('done', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='orders', verbose_name="Client")
    created_at = models.DateTimeField("Creation date", auto_now_add=True)
    updated_at = models.DateTimeField("Update date", auto_now=True)
    status = models.CharField("Status", max_length=20, choices=STATUS_CHOICES, default='new')
    is_paid = models.BooleanField("Paid", default=False)
    due_date = models.DateField("Due date", null=True, blank=True)

    # Next Action logic
    @property
    def next_action(self):
        """
        The algorithm suggests the next step for the manager.
        """
        if self.status == 'new':
            return "📞 Call the client"
        
        if self.is_paid and self.status == 'processing':
            return "📦 Prepare documents and ship"
        
        if self.due_date and self.due_date < timezone.now().date() and self.status != 'done':
            return "⚠️ Remind the client (Overdue!)"
        
        if self.status == 'shipped':
            return "🔍 Track delivery / Get feedback"
            
        if self.status == 'done':
            return "✅ Order completed"

        return "📝 Clarify status"

    @property
    def total_price(self):
        """Automatic calculation of order total based on items"""
        return sum(item.total_cost for item in self.items.all())

    def __str__(self):
        return f"Order #{self.id} - {self.client.name}"

    class Meta:
        verbose_name = "Order"
        verbose_name_plural = "Orders"


class OrderItem(models.Model):
    """
    Intermediate model for order items.
    Allows fixing the price at the moment of sale and quantity.
    """
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, related_name='order_items', on_delete=models.RESTRICT)
    quantity = models.PositiveIntegerField("Quantity", default=1)
    price_at_moment = models.DecimalField("Price at purchase", max_digits=10, decimal_places=2)

    def save(self, *args, **kwargs):
        if not self.price_at_moment:
            self.price_at_moment = self.product.price
        super().save(*args, **kwargs)

    @property
    def total_cost(self):
        if self.price_at_moment is None:
            return 0
        return self.price_at_moment * self.quantity

    def __str__(self):
        return f"{self.product.name} (x{self.quantity})"
