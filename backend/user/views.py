from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import UserRegisterSerializer

#用户注册与登录
class RegisterView(APIView):
    def post(self, request):
        serializer = UserRegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"success": True})
        return Response(serializer.errors, status=400)
    
#用户个人信息管理    
from rest_framework.generics import RetrieveUpdateAPIView
from .serializers import UserProfileSerializer

class ProfileView(RetrieveUpdateAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]  # 需登录

    def get_object(self):
        return self.request.user  # 自动返回当前用户