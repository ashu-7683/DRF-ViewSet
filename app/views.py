from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from app.serializers import *
from rest_framework.response import Response



class StudentViewSet(viewsets.ViewSet):
    def list(self, request):
        QSTO=Student.objects.all()
        SJO=StudentMS(QSTO,many=True)
        return Response(SJO.data)
    def retrieve(self, request, pk):
        QSTO=Student.objects.get(pk=pk)
        SJO=StudentMS(QSTO)
        return Response(SJO.data)
    def create(self, request):
        SDO=StudentMS(data=request.data)
        if SDO.is_valid():
            SDO.save()
            return Response({'success':'Data is Created'})
        return Response({'failed':'data is not created'}) 
    def update(self, request, pk):
        JD=request.data
        SO=Student.objects.get(pk=pk)
        SDO=StudentMS(SO,data=JD)
        if SDO.is_valid():
            SDO.save()
            return Response({'success':'Data is Updated'})
        return Response({'failed':'data is not Updated'})
    def partial_update(self, request, pk):
        JD=request.data
        SO=Student.objects.get(pk=pk)
        SDO=StudentMS(SO,data=JD,partial=True)
        if SDO.is_valid():
            SDO.save()
            return Response({'success':'Data is Partially Updated'})
        return Response({'failed':'data is not Partially Updated'})
    def destroy(self, request, pk):
        SO=Student.objects.get(pk=pk)
        SO.delete()
        return Response({'success':'Data is Deleted'})
    
class StudentModelViewSet(viewsets.ModelViewSet):
    queryset=Student.objects.all()
    serializer_class=StudentMS