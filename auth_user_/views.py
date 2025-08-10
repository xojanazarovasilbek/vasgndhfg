from django.shortcuts import render
from .models import CustomUser
from .serializers import RegisterSerializer, LoginSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.authtoken.models import Token



class RegisterApi(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save() 
            token, _ = Token.objects.get_or_create(user=user)  
            return Response({
                'data': serializer.data,
                'token': token.key
            }, status=status.HTTP_201_CREATED)
        return Response({
            'message': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    


class LoginApiView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data  
            return Response({
                'user': data['user'].username,
                'token': data['token'],
                'status': status.HTTP_200_OK
            })
        return Response({
            'errors': serializer.errors,
            'status': status.HTTP_400_BAD_REQUEST
        })

class LogautApi(APIView):
    def post(self, request):
        try:
            request.user.auth_token.delete()
            return Response(
                {'msg': "siz dasturdan chiqdingiz", 'status': status.HTTP_200_OK}
            )
        except Exception as e:
            return Response(
                {'error': str(e), 'status': status.HTTP_400_BAD_REQUEST}
            )




