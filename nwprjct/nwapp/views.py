from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView

from .serializers import RegisterSerializer, MessageSerializer
from .models import Conversation, Message, Evaluation
from .ai_service import generate_customer_reply, evaluate_response


# 🔹 Signup
@api_view(['POST'])
def signup(request):
    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User registered"})
    
    return Response(serializer.errors)


# 🔹 Login
class LoginView(TokenObtainPairView):
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)

        if response.status_code == 200:
            return Response({
                "message": "User login successfully",
                "access": response.data.get("access"),
                "refresh": response.data.get("refresh")
            })

        return response


# 🔹 Home
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def home(request):
    return Response({
        "message": "Welcome to Home Page",
        "user": request.user.username
    })


# 🔹 Start Chat
@api_view(['POST'])
def start_conversation(request):
    conversation = Conversation.objects.create()
    return Response({"conversation_id": conversation.id})


# 🔹 Send Message
@api_view(['POST'])
def send_message(request):
    conversation_id = request.data.get("conversation_id")
    user_message = request.data.get("message")

    conversation = Conversation.objects.get(id=conversation_id)

    Message.objects.create(
        conversation=conversation,
        role='user',
        content=user_message
    )

    ai_reply = generate_customer_reply(user_message)

    Message.objects.create(
        conversation=conversation,
        role='ai',
        content=ai_reply
    )

    return Response({"reply": ai_reply})


# 🔹 Evaluate Chat
@api_view(['POST'])
def evaluate_chat(request):
    conversation_id = request.data.get("conversation_id")
    conversation = Conversation.objects.get(id=conversation_id)

    messages = Message.objects.filter(conversation=conversation)

    full_text = ""
    for msg in messages:
        full_text += f"{msg.role}: {msg.content}\n"

    result = evaluate_response(full_text)

    Evaluation.objects.create(
        conversation=conversation,
        score=8,
        feedback=str(result)
    )

    return Response({"evaluation": result})