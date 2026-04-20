from rest_framework import serializers
from .models import Student, Course

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'title', 'description']

class StudentSerializer(serializers.ModelSerializer):
    # To show course details besides just IDs, we can nest the course serializer for Read OR just accept primary keys for write
    class Meta:
        model = Student
        fields = ['id', 'name', 'email', 'age', 'courses']
        
    def to_representation(self, instance):
        # We override this to show course details when viewing a student
        representation = super().to_representation(instance)
        # Assuming you want to serialize the courses into something human readable
        representation['courses'] = CourseSerializer(instance.courses.all(), many=True).data
        return representation
