from rest_framework import serializers
from django.contrib.auth.models import User
from.models import User,Resume,StripeCustomer
from django.contrib.auth.password_validation import validate_password
                  
class RegisterSerializer(serializers.ModelSerializer):
    password1 = serializers.CharField(write_only=True)
    class Meta:
      model = User
      fields = ('first_name','last_name','phone_no','email', 'password','password1','username')

    def validate(self, attr):
       validate_password(attr['password'])
       return attr

    def create(self, validated_data):
        password = validated_data['password']
        password1 = validated_data.pop('password1', None)

        if password != password1:
            raise serializers.ValidationError({'password': 'Passwords do not match.'})

        user = User.objects.create(
                username=validated_data['username'],
                email=validated_data['email'],
                first_name=validated_data['first_name'],
                last_name=validated_data['last_name'],
                phone_no=validated_data['phone_no'],

                )
        user.set_password(validated_data['password'])
        user.save()
        return user



class ResumeSerializer(serializers.ModelSerializer):
    
    class Meta:
      model = Resume
      fields = ['my_date_field']


class StripeCustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = StripeCustomer
        fields = '__all__'


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'

