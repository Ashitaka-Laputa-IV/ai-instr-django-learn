from django.http import HttpResponse, HttpRequest
from django.shortcuts import render, redirect

from wall.models import Message

def hello(request: HttpRequest) -> HttpResponse:
    return HttpResponse("Hi, this is Ashitaka's World.")

def home(request: HttpRequest):
    name = ""
    content = ""
    error = ""

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        content = request.POST.get("content", "").strip()

        if name and content:
            Message.objects.create(name=name, content=content)
            return redirect("/")

        error = "姓名和内容都要填写."

    msgs = Message.objects.order_by("-created_at")

    return render(request, "hello.html", {
        "title": "留言墙",
        "message": "你好, 这是留言墙.",
        "messages": msgs,
        "name": name,
        "content": content,
        "error": error,
    })