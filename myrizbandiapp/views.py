from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test

from django.contrib.auth.models import User
from django.http import HttpResponseRedirect
from django.contrib import messages
from django.urls import reverse
from django.forms import modelformset_factory
from django.utils import timezone
from django.http import JsonResponse
import json
from django.core.serializers.json import DjangoJSONEncoder
from django.views.decorators.csrf import csrf_exempt

# formi add quotation
from .forms import DataForQueueForm

# taibata ba rabt krdni line w product la page setting
from .models import LinkLineToProduct, CanceledQuotation
from .forms import LinkLineToProductForm

from .models import DataForQueue

# bo hsab krdni 48 katzhmer bo swr buni card:
from django.utils import timezone
from datetime import timedelta

# taibat ba active_quotations
from .forms import DataForQueueActiveForm


# Main Pages of the webapp
@login_required
# dashboard page w dabashkrdny quotationakan basar columnakan
def dashboard(request):
    quotations = DataForQueue.objects.filter(state="Start").order_by("time")
    inside_quotations = DataForQueue.objects.filter(state="Inside")

    columns = {
        "Almas": [], "G1": [], "G2": [], "G3": [], "G4": [], 
        "G5": [], "Kapak": [], "Other": [],
    }

    inside_counts = {key: 0 for key in columns.keys()}

    now = timezone.now()

    # Count inside trucks by column
    for q in inside_quotations:
        products = []
        if q.product01_type: products.append((q.product01_type, q.product01_qty))
        if q.product02_type: products.append((q.product02_type, q.product02_qty))
        if q.product03_type: products.append((q.product03_type, q.product03_qty))
        if q.product04_type: products.append((q.product04_type, q.product04_qty))
        if q.product05_type: products.append((q.product05_type, q.product05_qty))

        if len(products) > 3:
            inside_counts["Other"] += 1
            continue

        if products:
            main_product = max(products, key=lambda x: x[1] if x[1] else 0)
            product_type = main_product[0]
            if product_type.product_type in columns:
                inside_counts[product_type.product_type] += 1
            else:
                inside_counts["Other"] += 1

    # Assign dashboard trucks to columns
    for q in quotations:
        products = []
        if q.product01_type: products.append((q.product01_type, q.product01_qty))
        if q.product02_type: products.append((q.product02_type, q.product02_qty))
        if q.product03_type: products.append((q.product03_type, q.product03_qty))
        if q.product04_type: products.append((q.product04_type, q.product04_qty))
        if q.product05_type: products.append((q.product05_type, q.product05_qty))

        if len(products) > 3:
            col = "Other"
        elif products:
            main_product = max(products, key=lambda x: x[1] if x[1] else 0)
            product_type = main_product[0]
            col = product_type.product_type if product_type.product_type in columns else "Other"
        else:
            col = "Other"

        # THIS LINE ADDED: mark old quotations
        q.is_old = (now - q.time) > timedelta(hours=48)

        columns[col].append(q)

    return render(request, "dashboard.html", {"columns": columns, "inside_counts": inside_counts})

@login_required
# functioni hardu dwgmai cancel w enter la page dashboard
def update_state(request, quotation_id, new_state):
    quotation = get_object_or_404(DataForQueue, id=quotation_id)

    if request.method == "POST":
        if new_state == "Inside":
            quotation.state = "Inside"
            quotation.save()
            messages.success(request, f"Quotation {quotation.odoo_number} moved Inside.")
            return redirect("dashboard")

        elif new_state == "Canceled":
            # Create CanceledQuotation with current user
            CanceledQuotation.objects.create(
                odoo_number=quotation.odoo_number,
                truck_plate=quotation.truck_plate,
                time=quotation.time,
                state="Canceled",
                user=request.user,  # 👈 Pass the current user
                product01_type=quotation.product01_type,
                product01_qty=quotation.product01_qty,
                product02_type=quotation.product02_type,
                product02_qty=quotation.product02_qty,
                product03_type=quotation.product03_type,
                product03_qty=quotation.product03_qty,
                product04_type=quotation.product04_type,
                product04_qty=quotation.product04_qty,
                product05_type=quotation.product05_type,
                product05_qty=quotation.product05_qty,
                product06_type=quotation.product06_type,
                product06_qty=quotation.product06_qty,
                product07_type=quotation.product07_type,
                product07_qty=quotation.product07_qty,
                product08_type=quotation.product08_type,
                product08_qty=quotation.product08_qty,
                product09_type=quotation.product09_type,
                product09_qty=quotation.product09_qty,
                product10_type=quotation.product10_type,
                product10_qty=quotation.product10_qty,
            )

            # Optionally delete original quotation
            quotation.delete()
            messages.success(request, f"Quotation {quotation.odoo_number} canceled successfully.")
            return redirect("dashboard")

    # If GET or something else
    messages.error(request, "Invalid request.")
    return redirect("dashboard")

@login_required
# inside page w dabashkrdny quotationakan basar columnakan
def inside(request):
    # Fetch only quotations with state=Inside and order by creation time
    quotations = DataForQueue.objects.filter(state="Inside").order_by("time")

    # Prepare columns
    columns = {
        "Almas": [], "G1": [], "G2": [], "G3": [], "G4": [], "G5": [],
        "Kapak": [], "Other": [],
    }

    now = timezone.now()
    for q in quotations:
        # Check if older than 48 hours
        if q.time and now - q.time > timedelta(hours=48):
            q.is_old = True
        else:
            q.is_old = False

        # Collect product types and quantities
        products = []
        if q.product01_type:
            products.append((q.product01_type, q.product01_qty))
        if q.product02_type:
            products.append((q.product02_type, q.product02_qty))
        if q.product03_type:
            products.append((q.product03_type, q.product03_qty))
        if q.product04_type:
            products.append((q.product04_type, q.product04_qty))
        if q.product05_type:
            products.append((q.product05_type, q.product05_qty))

        # Case D: More than 3 products → goes to Other
        if len(products) > 3:
            columns["Other"].append(q)
            continue

        # Case A, B, C: Pick the product with largest qty
        if products:
            main_product = max(products, key=lambda x: x[1] if x[1] is not None else 0)
            product_type = main_product[0]
            if product_type.product_type in columns:
                columns[product_type.product_type].append(q)
            else:
                columns["Other"].append(q)

    return render(request, "inside.html", {"columns": columns})

# functioni har dw dugmaka la inside.html
@login_required
def update_inside_state(request, quotation_id, new_state):
    quotation = get_object_or_404(DataForQueue, id=quotation_id)

    if request.method == "POST":
        if new_state in ["Canceled", "Loaded"]:
            quotation.state = new_state
            quotation.save()
            messages.success(request, f"Quotation {quotation.odoo_number} updated to {new_state}.")
            return redirect("inside")  # Redirect back to the inside page

    messages.error(request, "Invalid request.")
    return redirect("inside")

@login_required
def active_quotations(request):
    quotations = DataForQueue.objects.all().order_by("-time")
    
    # Create a form instance for each quotation
    forms = [DataForQueueActiveForm(instance=q, prefix=f"form-{q.id}") for q in quotations]

    product_range = range(1, 11)  # For Product 1–10

    if request.method == "POST":
        # Update the correct quotation based on the prefix
        for q in quotations:
            form = DataForQueueActiveForm(request.POST, instance=q, prefix=f"form-{q.id}")
            if form.is_valid():
                form.save()
        return redirect("active_quotations")  # Reload page after saving

    return render(request, "active_quotations.html", {
        "quotations": quotations,
        "forms": forms,
        "product_range": product_range,
    })

@login_required
# formi add quotation
def add_quotation(request):
    if request.method == "POST":
        form = DataForQueueForm(request.POST)
        if form.is_valid():
            quotation = form.save(commit=False)
            quotation.user = request.user
            quotation.state = "Start"
            for i in range(1, 11):
                setattr(quotation, f"product{i:02}_id", i)
                setattr(quotation, f"product{i:02}_loaded", "Not yet")
            quotation.save()
            messages.success(request, "Quotation added successfully ✅")
            return redirect("add_quotation")
        else:
            # 👇 Debugging line
            print("Form errors:", form.errors.as_json())
            messages.error(request, "There was an error in the form ❌")
    else:
        # initial values for product IDs
        form = DataForQueueForm(initial={f"product{i:02}_id": f"{i:02}" for i in range(1, 11)})

    return render(request, "add_quotation.html", {"form": form})

# taibata ba formi rabt krdni line w product la page setting
@login_required
def setting(request):
    LineFormSet = modelformset_factory(LinkLineToProduct, form=LinkLineToProductForm, extra=0)
    if request.method == "POST":
        formset = LineFormSet(request.POST, queryset=LinkLineToProduct.objects.all())
        if formset.is_valid():
            formset.save()
            return redirect('setting')  # reload page after update
    else:
        formset = LineFormSet(queryset=LinkLineToProduct.objects.all())

    return render(request, "setting.html", {"formset": formset})


def about(request):
    return render(request, 'about.html')


# END