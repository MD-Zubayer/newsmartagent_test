from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from new_smart_agent_test_2.users.models import User
from .serializers import UserSerializer, UserRegisterSerializer
from rest_framework.views import APIView




class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    lookup_field = 'id'


    def get_permissions(self):
        if self.action in ['create_user']:
            return [AllowAny()]
        elif self.action in ['me']:
            return [IsAuthenticated()]
        return [IsAdminUser()]

    @action(detail=False, methods=['get'], url_path='me')
    def me(self, request):
        user = request.user
        serializer = self.get_serializer(user)
        return Response(serializer.data)

    
    @action(detail=False, methods=['post'], url_path='create_user')
    def create_user(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            user.set_password(request.data['password'])
            user.save()


            # Jwt token create

            refresh = RefreshToken.for_user(user)

            return Response({
                "message": "User created Successfully", 
                "access": str(refresh.access_token),
                "refresh": str(refresh)
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoginView(APIView):
    """email + password login and JWT token generate
    """


    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        user = authenticate(request, email=email, password=password)
        if user is None:
            return Response({"error": "Invalid email or password"}, status=status.HTTP_401_UNAUTHORIZED)


        # JWT Token generation
        refresh = RefreshToken.for_user(user)
        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh), 
            "user": {
                "id": user.id,
                "email": user.email
            },
        }, status=status.HTTP_200_OK)




class LogoutView(APIView):
    permission_classes = [IsAuthenticated]


    def post(self, request):

        try:
            refresh_token = request.data['refresh']
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"message": "Successfully logged out"
            
            }, status=status.HTTP_205_RESET_CONTENT)
        
        except Exception as e:
            return Response({'error': "Invalid token"}, status=status.HTTP_400_BAD_REQUEST)



































# class UserViewSet(viewsets.ModelViewSet):
#     queryset = User.objects.all()
#     serializer_class = UserSerializer
#     lookup_field = 'pk'

#     def get_serializer_class(self):
#         if self.action == 'create_user':
#             return UserRegisterSerializer
#         return UserSerializer

#     def get_permissions(self):
#         if self.action in ['create_user', 'login']:
#             return [AllowAny()]
#         elif self.action == 'me':
#             return [IsAuthenticated()]
#         return [IsAdminUser()]

#     # ✅ Signup
#     @action(detail=False, methods=['post'], url_path='create_user')
#     def create_user(self, request):
#         serializer = self.get_serializer(data=request.data)
#         if serializer.is_valid():
#             user = serializer.save()
#             user.set_password(request.data['password'])
#             user.save()

#             # JWT token
#             refresh = RefreshToken.for_user(user)
#             return Response({
#                 "message": "User created successfully",
#                 "data": serializer.data,
#                 "access": str(refresh.access_token),
#                 "refresh": str(refresh)
#             }, status=status.HTTP_201_CREATED)

#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     # ✅ Current user info
#     @action(detail=False, methods=['get'], url_path='me')
#     def me(self, request):
#         serializer = UserSerializer(request.user, context={'request': request})
#         return Response(serializer.data, status=status.HTTP_200_OK)


# class LoginView(APIView):

#     permission_classes = [AllowAny]

#     def post(self, request):
#         email = request.data.get('email')
#         password = request.data.get('password')

#         user = authenticate(request, email=email, password=password)

#         if not user:
#             return Response({"error": "Invalid email or password"}, status=status.HTTP_401_UNAUTHORIZED)

#         refresh = RefreshToken.for_user(user)
#         return Response({
#             "access": str(refresh.access_token),
#             "refresh": str(refresh),
#             "user": {
#                 "id": user.id,
#                 "email": user.email
#             }

#         }, status=status.HTTP_200_OK)