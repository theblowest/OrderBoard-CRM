from django import forms
from .models import Order, Client, Product

class OrderCreateForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['client'] 
        widgets = {
            'client': forms.Select(attrs={'class': 'form-select form-select-lg'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['client'].empty_label = "-- Select Client --"