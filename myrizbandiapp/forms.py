from django import forms
from .models import LinkLineToProduct
from .models import DataForQueue

# taibata ba formi rabt krdni line w product la page setting
class LinkLineToProductForm(forms.ModelForm):
    class Meta:
        model = LinkLineToProduct
        fields = ['product_grade']  # only product grade is editable
# End

# add quotation form
class DataForQueueForm(forms.ModelForm):
    class Meta:
        model = DataForQueue
        exclude = ["time", "user"]  # auto-handled
        widgets = {
            "state": forms.HiddenInput(),
            "product01_id": forms.TextInput(attrs={"readonly": "readonly"}),
            "product02_id": forms.TextInput(attrs={"readonly": "readonly"}),
            "product03_id": forms.TextInput(attrs={"readonly": "readonly"}),
            "product04_id": forms.TextInput(attrs={"readonly": "readonly"}),
            "product05_id": forms.TextInput(attrs={"readonly": "readonly"}),
            "product06_id": forms.TextInput(attrs={"readonly": "readonly"}),
            "product07_id": forms.TextInput(attrs={"readonly": "readonly"}),
            "product08_id": forms.TextInput(attrs={"readonly": "readonly"}),
            "product09_id": forms.TextInput(attrs={"readonly": "readonly"}),
            "product10_id": forms.TextInput(attrs={"readonly": "readonly"}),
            "product01_loaded": forms.HiddenInput(),
            "product02_loaded": forms.HiddenInput(),
            "product03_loaded": forms.HiddenInput(),
            "product04_loaded": forms.HiddenInput(),
            "product05_loaded": forms.HiddenInput(),
            "product06_loaded": forms.HiddenInput(),
            "product07_loaded": forms.HiddenInput(),
            "product08_loaded": forms.HiddenInput(),
            "product09_loaded": forms.HiddenInput(),
            "product10_loaded": forms.HiddenInput(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # mark hidden fields as not required (we set them in the view)
        self.fields["state"].required = False
        for i in range(1, 11):
            self.fields[f"product{i:02}_loaded"].required = False
# End

# codi taibat ba page active_quotation
class DataForQueueActiveForm(forms.ModelForm):
    class Meta:
        model = DataForQueue
        fields = [
            "odoo_number",
            "truck_plate",
            "state",
            "product01_type", "product01_qty", "product01_loaded",
            "product02_type", "product02_qty", "product02_loaded",
            "product03_type", "product03_qty", "product03_loaded",
            "product04_type", "product04_qty", "product04_loaded",
            "product05_type", "product05_qty", "product05_loaded",
            "product06_type", "product06_qty", "product06_loaded",
            "product07_type", "product07_qty", "product07_loaded",
            "product08_type", "product08_qty", "product08_loaded",
            "product09_type", "product09_qty", "product09_loaded",
            "product10_type", "product10_qty", "product10_loaded",
        ]