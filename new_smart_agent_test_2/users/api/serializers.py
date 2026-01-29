from rest_framework import serializers

from new_smart_agent_test_2.users.models import User


class UserSerializer(serializers.ModelSerializer[User]):
    class Meta:
        model = User
        fields = [
            "id",
            "url",
            "email",
            "name",
            "phone_number",
            "division",
            "district",
            "upazila",
            "gender",
            "id_type",
            "created_by",
            "created_at",
            "password"
        ]
        def create(self, validated_data):
            user = User.objects.create_user(**validated_data)
            return user

        extra_kwargs = {
            "url": {"view_name": "api:user-detail", "lookup_field": "pk"},
            # "email": {"read_only": True},
            "password": {"read_only": True}
        }



class UserRegisterSerializer(serializers.ModelSerializer[User]):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = [

            "name", 
            "email", 
            "phone_number", 
            "division", 
            "district", 
            "upazila", 
            "id_type",
            "gender",
            "created_by",
            "password",
        ]

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user