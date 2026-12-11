import json

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponseForbidden, HttpResponseNotAllowed
from django.shortcuts import render, get_object_or_404
from django.urls import reverse
import markdown
from openai import OpenAI

from askit.models import Thread, Message


@login_required
def home(request, thread_id=None):
    threads = Thread.objects.filter(user=request.user)
    if thread_id:
        current_thread = get_object_or_404(threads, pk=thread_id)
        # Users can only access their own threads
        if current_thread.user != request.user:
            return HttpResponseForbidden
    else:
        current_thread = None
    if request.method == 'GET':
        return render(
            request,
            'home.html',
            context={
                'threads': threads,
                'current_thread': current_thread})
    else:
        return HttpResponseNotAllowed(['GET', 'POST'])


@login_required
def get_response_json(request, thread_id=None):
    if request.method == 'POST':
        if thread_id:
            # Adding to an existing thread
            thread = get_object_or_404(Thread, pk=thread_id)
            # Users can only access their own threads
            if thread.user != request.user:
                return HttpResponseForbidden
        else:
            # Creating a new thread
            thread = Thread.objects.create(user=request.user)
            thread.save()
        client = OpenAI(
            api_key=settings.ASKIT_AI_API_KEY,
            base_url=settings.ASKIT_AI_URL)
        try:
            user_message = json.loads(request.body.decode('utf-8'))['message']
        except (json.JSONDecodeError, UnicodeDecodeError) as e:
            return JsonResponse({'error': 'Invalid JSON payload'}, status=400)
        message = Message(
            thread=thread,
            role=Message.USER,
            content=user_message)
        message.save()
        response = client.chat.completions.create(
            model=settings.ASKIT_AI_MODEL,
            messages=[{'role': msg.role, 'content': msg.content} for msg in thread.messages.all()])
        # Save response as new thread message
        response_msg = Message(
            thread=thread,
            role=Message.SYSTEM,
            content=response.choices[0].message.content)
        response_msg.save()
        return JsonResponse({
            # Convert the (possible) Markdown to HTML for the response HERE since we can't do it in
            # the template
            'response': markdown.markdown(response_msg.content),
            'thread_id': thread.id,
            'thread_URL': reverse('home_thread', kwargs={'thread_id': thread.id})})
    else:
        return HttpResponseNotAllowed(['POST'])
