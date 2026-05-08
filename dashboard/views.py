from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from clients.models import Client
from conversations.models import Conversation, Message
from payments.models import Invoice


def _get_client(user):
    try:
        return Client.objects.get(email=user.email)
    except Client.DoesNotExist:
        return None


@login_required
def index(request):
    client = _get_client(request.user)
    context = {
        'nav_context': 'dashboard',
        'active_projects': 0,
        'open_conversations': 0,
        'pending_invoices': 0,
        'unread_messages': 0,
        'recent_conversations': [],
        'recent_invoices': [],
    }
    if client:
        convos = Conversation.objects.filter(client=client)
        invoices = Invoice.objects.filter(client=client)
        context.update({
            'active_projects': convos.filter(status='open').count(),
            'open_conversations': convos.filter(status='open').count(),
            'pending_invoices': invoices.filter(status__in=['sent', 'draft']).count(),
            'unread_messages': Message.objects.filter(
                conversation__client=client, sender_type='staff', read=False
            ).count(),
            'recent_conversations': convos.order_by('-created_at')[:5],
            'recent_invoices': invoices.order_by('-created_at')[:5],
        })
    return render(request, 'dashboard/index.html', context)


@login_required
def conversations(request):
    client = _get_client(request.user)
    convos = Conversation.objects.filter(client=client).order_by('-created_at') if client else []
    return render(request, 'dashboard/conversations.html', {
        'nav_context': 'dashboard',
        'conversations': convos,
    })


@login_required
def conversation_detail(request, pk):
    client = _get_client(request.user)
    convo = get_object_or_404(Conversation, pk=pk, client=client)

    if request.method == 'POST':
        content = request.POST.get('content', '').strip()
        if content:
            Message.objects.create(
                conversation=convo,
                sender_type='client',
                content=content,
            )
            return redirect('dashboard:conversation_detail', pk=convo.pk)

    messages_list = convo.message_set.order_by('created_at')
    # Mark staff messages as read
    messages_list.filter(sender_type='staff', read=False).update(read=True)

    return render(request, 'dashboard/conversation_detail.html', {
        'nav_context': 'dashboard',
        'conversation': convo,
        'messages': messages_list,
    })


@login_required
def new_conversation(request):
    client = _get_client(request.user)

    if request.method == 'POST' and client:
        subject = request.POST.get('subject', '').strip()
        content = request.POST.get('content', '').strip()
        if subject and content:
            convo = Conversation.objects.create(
                client=client,
                subject=subject,
                status='open',
            )
            Message.objects.create(
                conversation=convo,
                sender_type='client',
                content=content,
            )
            return redirect('dashboard:conversation_detail', pk=convo.pk)

    return render(request, 'dashboard/new_conversation.html', {
        'nav_context': 'dashboard',
    })


@login_required
def invoices(request):
    client = _get_client(request.user)
    inv_list = Invoice.objects.filter(client=client).order_by('-created_at') if client else []
    return render(request, 'dashboard/invoices.html', {
        'nav_context': 'dashboard',
        'invoices': inv_list,
    })


@login_required
def profile(request):
    client = _get_client(request.user)
    return render(request, 'dashboard/profile.html', {
        'nav_context': 'dashboard',
        'client': client,
    })
