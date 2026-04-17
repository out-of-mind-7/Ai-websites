from django.urls import path
from .views import LoginView, evaluate_chat, send_message, signup,home, start_conversation
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
    path('signup/', signup),
    path('login/', LoginView.as_view()),
    path('home/', home),
    path('start/', start_conversation),
    path('send/', send_message),
    path('evaluate/', evaluate_chat),

]