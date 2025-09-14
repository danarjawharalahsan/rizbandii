from django.contrib import admin
from .models import ProductType, DataForQueue, CanceledQuotation, LoadedQuotation, LinkLineToProduct, CustomUser

# Register models
admin.site.register(ProductType)
admin.site.register(DataForQueue)
admin.site.register(CanceledQuotation)
admin.site.register(LoadedQuotation)
admin.site.register(LinkLineToProduct)
admin.site.register(CustomUser)




