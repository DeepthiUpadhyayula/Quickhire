from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RegisterView, JobViewSet, ApplyView, MyApplicationsView

router = DefaultRouter()
router.register('jobs', JobViewSet, basename='jobs')

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('', include(router.urls)),
    path('apply/', ApplyView.as_view(), name='apply'),
    path('myapplications/', MyApplicationsView.as_view(), name='myapplications'),
]
