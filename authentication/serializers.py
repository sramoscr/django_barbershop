from rest_framework import serializers
from .models import RoleModel, UserModel
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer #usado en el login

class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoleModel
        fields = ('id', 'name')

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        required=True,
        allow_blank=False,
    )

    class Meta:
        model = UserModel
        exclude = ('is_staff', 'is_superuser', 'last_login') #tupla
        extra_kwargs = { #diccionario, se establece que los campos mencionados previamente no son requeridos.
            'status': {
                'required': False,
            }
        }
    
    def save(self, **kwargs): # editamos el método save
        instance = self.instance # la instancia recupera los datos desde el model.
        validated_data = self.validated_data #recuperamos la información validada.

        if instance:
            instance.name = validated_data.get('name',instance.name)
            instance.email = validated_data.get('email', instance.email)
            instance.role = validated_data.get('role', instance.role)

            if "password" in validated_data:
                instance.set_password(validated_data['password'])
            instance.save()
            return instance
        else:
            user = UserModel(**validated_data) #"user" se vuelve la instancia
            user.set_password(validated_data['password']) #encripta la contra
            user.save()  

class LoginSerializer(TokenObtainPairSerializer):
    pass
