from django.shortcuts import render,get_object_or_404
from rest_framework.views import APIView
from . models import Prod
from .serializers import Prodserializer
from rest_framework.response import Response 

class Product(APIView):
    def get(self,request):
        prod=Prod.objects.all()
        serializer=Prodserializer(prod,many=True)
        return Response(data=serializer.data,status=200)

    def post(self,request):
        serializer=Prodserializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
        return Response(data=serializer.data)

class ProductDetails(APIView):
    def get(self,request,pk=None):
        p=get_object_or_404(Prod,pk=pk)
        serializer=Prodserializer(p)
        return Response(data=serializer.data)


    def put(self,request,pk=None):
        p=get_object_or_404(Prod,pk=pk)
        serializer=Prodserializer(instance=p,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(data=serializer.data)




# Create your views here.
