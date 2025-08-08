from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register('users', UserViewSet)
router.register('courses', CourseViewSet)
router.register('enrollments', EnrollmentViewSet)
router.register('materials', MaterialViewSet)
router.register('assignments', AssignmentViewSet)
router.register('submissions', SubmissionViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
