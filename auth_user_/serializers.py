from rest_framework import serializers
from rest_framework.authtoken.models import Token
from .models import CustomUser
from django.core.validators import ValidationError
from rest_framework import status
from django.contrib.auth import  authenticate
from rest_framework import serializers, status
from rest_framework.exceptions import ValidationError


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(max_length=15)
    confirm_password = serializers.CharField(max_length=15,write_only=True)


    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'username', 'age', 'address', 'password', 'confirm_password']

    def validate(self, data):
        if data['password'] != data['confirm_password']:
            raise ValidationError({'message':'Parollar mos emas', 'status':status.HTTP_400_BAD_REQUEST})
        username = data['username']
        if CustomUser.objects.filter(username=username).exists():
            raise ValidationError({'message': 'Bu username orqali royhatdan otilgan', 'status': status.HTTP_400_BAD_REQUEST})

        return data

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        user = CustomUser.objects.create(
            username = validated_data['username'],
            first_name=validated_data['first_name'],
            last_name=validated_data['last_name'],
            age=validated_data['age'],
            address=validated_data['address']
        )
        token = Token.objects.create(user=user)
        user.set_password(validated_data['password'])
        user.token = token
        user.save()

        return user
    



class LoginSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=120)
    password = serializers.CharField(max_length=120)

    def validate(self, data):
        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            raise ValidationError({
                'message': 'Login yoki parol kiritilmagan',
                'status': status.HTTP_400_BAD_REQUEST
            })

        user = authenticate(username=username, password=password)
        if not user:
            raise ValidationError({
                'message': 'Login yoki parol noto‘g‘ri',
                'status': status.HTTP_400_BAD_REQUEST
            })

        token, _ = Token.objects.get_or_create(user=user)

        return {
            'user': user,
            'token': token.key
        }

    
