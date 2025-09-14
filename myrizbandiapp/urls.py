from django.urls import path
from . import views
urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("inside", views.inside, name="inside"),
    path("active_quotations", views.active_quotations, name="active_quotations"),
    path("add_quotation", views.add_quotation, name="add_quotation"),
    path("setting", views.setting, name="setting"),
    path("about", views.about, name="about"),
    # ziadkrdni functioni hard dw dwgmai cancel w enter la page dashboard
    path("update-state/<int:quotation_id>/<str:new_state>/", views.update_state, name="update_state"),
    # ziadkrdni functioni hard dw dwgmai cancel w enter la page inside
    path('inside/update-state/<int:quotation_id>/<str:new_state>/', views.update_inside_state, name='update_inside_state'),
    # taibat ba page active_quotations
    path("active_quotations/", views.active_quotations, name="active_quotations"),
]
