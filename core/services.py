import csv
import io
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors

def export_orders_to_csv(queryset):
    """
    Generates a CSV file containing the list of orders.
    """
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="orders_export.csv"'

    writer = csv.writer(response)
    writer.writerow(['ID', 'Client', 'Status', 'Total Price', 'Created At', 'Next Action'])

    for order in queryset:
        writer.writerow([
            order.id,
            order.client.name,
            order.get_status_display(),
            order.total_price,
            order.created_at.strftime("%Y-%m-%d %H:%M"),
            order.next_action
        ])

    return response


def generate_pdf_invoice(order):
    """
    Generates a PDF invoice for a specific order using ReportLab.
    Returns a File buffer (BytesIO).
    """
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    p.setFont("Helvetica-Bold", 24)
    p.drawString(50, height - 50, f"INVOICE #{order.id}")

    p.setFont("Helvetica", 12)
    p.drawString(50, height - 80, f"Date: {order.created_at.strftime('%Y-%m-%d')}")
    p.drawString(50, height - 100, f"Status: {order.get_status_display()}")

    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, height - 140, "Bill To:")
    p.setFont("Helvetica", 12)
    p.drawString(50, height - 160, f"Client: {order.client.name}")
    p.drawString(50, height - 175, f"Email: {order.client.email}")
    p.drawString(50, height - 190, f"Phone: {order.client.phone}")

    y = height - 230
    p.setLineWidth(1)
    p.line(50, y + 10, width - 50, y + 10) 
    
    p.setFont("Helvetica-Bold", 12)
    p.drawString(50, y, "Product")
    p.drawString(300, y, "Qty")
    p.drawString(380, y, "Price")
    p.drawString(480, y, "Total")
    
    p.line(50, y - 10, width - 50, y - 10)

    y -= 30
    p.setFont("Helvetica", 12)
    
    total_sum = 0
    
    for item in order.items.all():
        p.drawString(50, y, item.product.name[:30]) 
        p.drawString(300, y, str(item.quantity))
        p.drawString(380, y, f"${item.price_at_moment}")
        p.drawString(480, y, f"${item.total_cost}")
        
        total_sum += item.total_cost
        y -= 20

    y -= 20
    p.setLineWidth(1)
    p.line(350, y + 10, width - 50, y + 10)
    
    p.setFont("Helvetica-Bold", 14)
    p.drawString(380, y - 10, "GRAND TOTAL:")
    p.drawString(480, y - 10, f"${total_sum}")

    p.setFont("Helvetica-Oblique", 10)
    p.drawCentredString(width / 2, 50, "Thank you for your business!")

    p.showPage()
    p.save()

    buffer.seek(0)
    return buffer