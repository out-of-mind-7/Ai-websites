from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Reg

class RegisterSerializer(serializers.ModelSerializer):

    phone = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username','email','password','phone']
        extra_kwargs = {'password':{'write_only':True}}

    def create(self, validated_data):

        phone = validated_data.pop('phone')

        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )

        Reg.objects.create(user=user, phone=phone)

        return user
    
    #chat
    from rest_framework import serializers
from .models import Conversation, Message, Evaluation

class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = '__all__'

class ConversationSerializer(serializers.ModelSerializer):
    messages = MessageSerializer(many=True, read_only=True, source='message_set')

    class Meta:
        model = Conversation
        fields = ['id', 'created_at', 'messages']

class EvaluationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Evaluation
        fields = '__all__'