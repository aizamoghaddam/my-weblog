from django.shortcuts import render
from django.views import View


# Create your views here.
class ChatroomViews(View):
    def post(self, request):
        pass

    def get(self, request):
        return render(request, 'chatroom/chatroom.html')