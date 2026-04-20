from rest_framework import viewsets
from .models import Student, Course
from .serializers import StudentSerializer, CourseSerializer

class CourseViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows courses to be viewed, created, updated, or deleted.
    """
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

class StudentViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows students to be viewed, created, updated, or deleted.
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
