from django.db import models
from django.contrib.auth.models import User

# ama bo modele DataForQueue
from django.core.validators import RegexValidator

# bo ziadkrdny user_type
from django.contrib.auth.models import AbstractUser
from django.conf import settings

# table of products type:
class ProductType(models.Model):
    product_type = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.product_type


# Reusable choices
STATE_CHOICES = [
    ("Start", "Start"),
    ("Inside", "Inside"),
    ("Loaded", "Loaded"),
    ("Canceled", "Canceled"),
]

LOADED_CHOICES = [
    ("None", "None"),
    ("Not yet", "Not yet"),
    ("Yes", "Yes"),
]


class DataForQueue(models.Model):

    odoo_number = models.CharField(
        max_length=6,
        validators=[RegexValidator(r"^S\d{5}$", "Odoo Number must look like S00001")],
    )
    truck_plate = models.CharField(max_length=20)
    time = models.DateTimeField(auto_now_add=True)
    state = models.CharField(max_length=20, choices=STATE_CHOICES, default="Start")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    # Product slots 01–10
    product01_id = models.PositiveIntegerField(null=True, blank=True)
    product01_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="product01")
    product01_qty = models.PositiveIntegerField(null=True, blank=True)
    product01_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product02_id = models.PositiveIntegerField(null=True, blank=True)
    product02_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="product02")
    product02_qty = models.PositiveIntegerField(null=True, blank=True)
    product02_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product03_id = models.PositiveIntegerField(null=True, blank=True)
    product03_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="product03")
    product03_qty = models.PositiveIntegerField(null=True, blank=True)
    product03_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product04_id = models.PositiveIntegerField(null=True, blank=True)
    product04_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="product04")
    product04_qty = models.PositiveIntegerField(null=True, blank=True)
    product04_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product05_id = models.PositiveIntegerField(null=True, blank=True)
    product05_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="product05")
    product05_qty = models.PositiveIntegerField(null=True, blank=True)
    product05_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product06_id = models.PositiveIntegerField(null=True, blank=True)
    product06_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="product06")
    product06_qty = models.PositiveIntegerField(null=True, blank=True)
    product06_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product07_id = models.PositiveIntegerField(null=True, blank=True)
    product07_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="product07")
    product07_qty = models.PositiveIntegerField(null=True, blank=True)
    product07_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product08_id = models.PositiveIntegerField(null=True, blank=True)
    product08_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="product08")
    product08_qty = models.PositiveIntegerField(null=True, blank=True)
    product08_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product09_id = models.PositiveIntegerField(null=True, blank=True)
    product09_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="product09")
    product09_qty = models.PositiveIntegerField(null=True, blank=True)
    product09_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product10_id = models.PositiveIntegerField(null=True, blank=True)
    product10_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="product10")
    product10_qty = models.PositiveIntegerField(null=True, blank=True)
    product10_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    def __str__(self):
        return f"{self.odoo_number} - {self.truck_plate}"
    
    # Table of CanceledQuotation
class CanceledQuotation(models.Model):
    odoo_number = models.CharField(
        max_length=6,
        validators=[RegexValidator(r"^S\d{5}$", "Odoo Number must look like S00001")],
    )
    truck_plate = models.CharField(max_length=20)
    time = models.DateTimeField()  # manual value
    state = models.CharField(max_length=20, choices=STATE_CHOICES, default="Canceled")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    # Product slots 01–10
    product01_id = models.PositiveIntegerField(null=True, blank=True)
    product01_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productc01")
    product01_qty = models.PositiveIntegerField(null=True, blank=True)
    product01_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product02_id = models.PositiveIntegerField(null=True, blank=True)
    product02_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productc02")
    product02_qty = models.PositiveIntegerField(null=True, blank=True)
    product02_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product03_id = models.PositiveIntegerField(null=True, blank=True)
    product03_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productc03")
    product03_qty = models.PositiveIntegerField(null=True, blank=True)
    product03_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product04_id = models.PositiveIntegerField(null=True, blank=True)
    product04_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productc04")
    product04_qty = models.PositiveIntegerField(null=True, blank=True)
    product04_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product05_id = models.PositiveIntegerField(null=True, blank=True)
    product05_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productc05")
    product05_qty = models.PositiveIntegerField(null=True, blank=True)
    product05_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product06_id = models.PositiveIntegerField(null=True, blank=True)
    product06_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productc06")
    product06_qty = models.PositiveIntegerField(null=True, blank=True)
    product06_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product07_id = models.PositiveIntegerField(null=True, blank=True)
    product07_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productc07")
    product07_qty = models.PositiveIntegerField(null=True, blank=True)
    product07_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product08_id = models.PositiveIntegerField(null=True, blank=True)
    product08_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productc08")
    product08_qty = models.PositiveIntegerField(null=True, blank=True)
    product08_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product09_id = models.PositiveIntegerField(null=True, blank=True)
    product09_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productc09")
    product09_qty = models.PositiveIntegerField(null=True, blank=True)
    product09_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product10_id = models.PositiveIntegerField(null=True, blank=True)
    product10_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productc10")
    product10_qty = models.PositiveIntegerField(null=True, blank=True)
    product10_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    def __str__(self):
        return f"{self.odoo_number} - {self.truck_plate}"
# End

# Table of LoadedQuotation
class LoadedQuotation(models.Model):
    odoo_number = models.CharField(
        max_length=6,
        validators=[RegexValidator(r"^S\d{5}$", "Odoo Number must look like S00001")],
    )
    truck_plate = models.CharField(max_length=20)
    time = models.DateTimeField()  # manual value
    state = models.CharField(max_length=20, choices=STATE_CHOICES, default="Canceled")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    # Product slots 01–10
    product01_id = models.PositiveIntegerField(null=True, blank=True)
    product01_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productl01")
    product01_qty = models.PositiveIntegerField(null=True, blank=True)
    product01_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product02_id = models.PositiveIntegerField(null=True, blank=True)
    product02_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productl02")
    product02_qty = models.PositiveIntegerField(null=True, blank=True)
    product02_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product03_id = models.PositiveIntegerField(null=True, blank=True)
    product03_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productl03")
    product03_qty = models.PositiveIntegerField(null=True, blank=True)
    product03_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product04_id = models.PositiveIntegerField(null=True, blank=True)
    product04_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productl04")
    product04_qty = models.PositiveIntegerField(null=True, blank=True)
    product04_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product05_id = models.PositiveIntegerField(null=True, blank=True)
    product05_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productl05")
    product05_qty = models.PositiveIntegerField(null=True, blank=True)
    product05_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product06_id = models.PositiveIntegerField(null=True, blank=True)
    product06_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productl06")
    product06_qty = models.PositiveIntegerField(null=True, blank=True)
    product06_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product07_id = models.PositiveIntegerField(null=True, blank=True)
    product07_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productl07")
    product07_qty = models.PositiveIntegerField(null=True, blank=True)
    product07_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product08_id = models.PositiveIntegerField(null=True, blank=True)
    product08_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productl08")
    product08_qty = models.PositiveIntegerField(null=True, blank=True)
    product08_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product09_id = models.PositiveIntegerField(null=True, blank=True)
    product09_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productl09")
    product09_qty = models.PositiveIntegerField(null=True, blank=True)
    product09_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    product10_id = models.PositiveIntegerField(null=True, blank=True)
    product10_type = models.ForeignKey(ProductType, on_delete=models.SET_NULL, null=True, blank=True, related_name="productl10")
    product10_qty = models.PositiveIntegerField(null=True, blank=True)
    product10_loaded = models.CharField(max_length=10, choices=LOADED_CHOICES, default="None")

    def __str__(self):
        return f"{self.odoo_number} - {self.truck_plate}"
# End

# table to see what lines load what product type
class LinkLineToProduct(models.Model):
    line_name = models.CharField(max_length=100)  # required by default
    product_grade = models.ForeignKey(
        ProductType,
        on_delete=models.CASCADE,   # delete link if product type is deleted
        related_name="linked_lines"
    )

    def __str__(self):
        return f"{self.line_name} → {self.product_grade}"
    

# bo ziad krdny user_type
USER_TYPE_CHOICES = [
    ("Admin", "Admin"),
    ("Manager", "Manager"),
    ("Operator", "Operator"),
    ("Sale", "Sale"),
]

class CustomUser(AbstractUser):
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default="Operator")