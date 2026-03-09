from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializer import StudentSerializer
from rest_framework import status
from .models import Student


class StudentList(APIView):
    def get(self, request):
        students_list = Student.objects.all()
        serializer = StudentSerializer(students_list, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    

class StudentAdd(APIView):
    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StudentEdit(APIView):
    def put(self, request, sp):
        student = Student.objects.get(id=sp)
        try:
            serializer = StudentSerializer(student, data=request.data)
        except Student.DoesNotExist:
            return Response({"error": "Student not found"}, status=status.HTTP_404_NOT_FOUND)  
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class StudentDelete(APIView):
    def delete(self, request, sp):
        try:
            student = Student.objects.get(id=sp)
        except Student.DoesNotExist:
            return Response({"message": "Student not found"}, status=status.HTTP_404_NOT_FOUND)
        student.delete()
        return Response({"message": "Student deleted successfully"}, status=status.HTTP_200_OK)