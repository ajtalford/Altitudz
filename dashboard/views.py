from datetime import timedelta
from decimal import Decimal

from django.db.models import Count, Sum
from django.db.models.functions import TruncMonth
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone

from clients.models import Client, IntakeForm, Referral
from conversations.models import Conversation, Message
from payments.models import Invoice, Subscription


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
        'total_spent': Decimal('0.00'),
        'recent_conversations': [],
        'recent_invoices': [],
        'recent_activity': [],
    }
    if client:
        convos = Conversation.objects.filter(client=client)
        invoices = Invoice.objects.filter(client=client)
        messages = Message.objects.filter(conversation__client=client)

        paid_total = invoices.filter(status='paid').aggregate(
            total=Sum('amount')
        )['total'] or Decimal('0.00')

        # Build activity feed
        activity = []
        for c in convos.order_by('-created_at')[:3]:
            activity.append({
                'type': 'conversation',
                'title': f'Conversation: {c.subject}',
                'time': c.created_at,
                'status': c.status,
            })
        for inv in invoices.order_by('-created_at')[:3]:
            activity.append({
                'type': 'invoice',
                'title': f'Invoice: ${inv.amount}',
                'time': inv.created_at,
                'status': inv.status,
            })
        activity.sort(key=lambda x: x['time'], reverse=True)

        context.update({
            'client': client,
            'active_projects': convos.filter(status='open').count(),
            'open_conversations': convos.filter(status='open').count(),
            'pending_invoices': invoices.filter(status__in=['sent', 'draft']).count(),
            'unread_messages': messages.filter(sender_type='staff', read=False).count(),
            'total_spent': paid_total,
            'recent_conversations': convos.order_by('-created_at')[:5],
            'recent_invoices': invoices.order_by('-created_at')[:5],
            'recent_activity': activity[:8],
        })
    return render(request, 'dashboard/index.html', context)


@login_required
def analytics(request):
    client = _get_client(request.user)
    context = {
        'nav_context': 'dashboard',
        'monthly_spending': [],
        'message_stats': {},
        'project_breakdown': [],
        'invoice_summary': {},
    }
    if client:
        invoices = Invoice.objects.filter(client=client)
        convos = Conversation.objects.filter(client=client)
        messages = Message.objects.filter(conversation__client=client)

        # Monthly spending (last 6 months)
        six_months_ago = timezone.now() - timedelta(days=180)
        monthly = (
            invoices.filter(status='paid', created_at__gte=six_months_ago)
            .annotate(month=TruncMonth('created_at'))
            .values('month')
            .annotate(total=Sum('amount'))
            .order_by('month')
        )
        monthly_spending = [
            {'month': m['month'].strftime('%b %Y'), 'total': float(m['total'])}
            for m in monthly
        ]

        # Message stats
        total_messages = messages.count()
        sent = messages.filter(sender_type='client').count()
        received = messages.filter(sender_type='staff').count()

        # Project breakdown by status
        project_breakdown = list(
            convos.values('status')
            .annotate(count=Count('id'))
            .order_by('status')
        )

        # Invoice summary
        invoice_summary = {
            'total': invoices.count(),
            'paid': invoices.filter(status='paid').count(),
            'pending': invoices.filter(status__in=['sent', 'draft']).count(),
            'overdue': invoices.filter(status='overdue').count(),
            'total_paid': float(invoices.filter(status='paid').aggregate(
                total=Sum('amount'))['total'] or 0),
            'total_pending': float(invoices.filter(status__in=['sent', 'draft']).aggregate(
                total=Sum('amount'))['total'] or 0),
        }

        context.update({
            'client': client,
            'monthly_spending': monthly_spending,
            'message_stats': {
                'total': total_messages,
                'sent': sent,
                'received': received,
            },
            'project_breakdown': project_breakdown,
            'invoice_summary': invoice_summary,
        })
    return render(request, 'dashboard/analytics.html', context)


@login_required
def documents(request):
    client = _get_client(request.user)
    intake_forms = []
    if client:
        intake_forms = IntakeForm.objects.filter(client=client).order_by('-submitted_at')
    return render(request, 'dashboard/documents.html', {
        'nav_context': 'dashboard',
        'intake_forms': intake_forms,
    })


@login_required
def subscriptions(request):
    client = _get_client(request.user)
    subs = []
    if client:
        subs = Subscription.objects.filter(client=client).order_by('-current_period_end')
    return render(request, 'dashboard/subscriptions.html', {
        'nav_context': 'dashboard',
        'subscriptions': subs,
    })


@login_required
def conversations(request):
    from django.core.paginator import Paginator
    client = _get_client(request.user)
    convos = Conversation.objects.filter(client=client).order_by('-created_at') if client else Conversation.objects.none()
    paginator = Paginator(convos, 10)
    page = paginator.get_page(request.GET.get('page'))
    return render(request, 'dashboard/conversations.html', {
        'nav_context': 'dashboard',
        'conversations': page,
    })


@login_required
def conversation_detail(request, pk):
    from django.contrib import messages as django_messages
    from .forms import ReplyForm
    client = _get_client(request.user)
    convo = get_object_or_404(Conversation, pk=pk, client=client)

    if request.method == 'POST':
        form = ReplyForm(request.POST)
        if form.is_valid():
            Message.objects.create(
                conversation=convo,
                sender_type='client',
                content=form.cleaned_data['content'],
            )
            django_messages.success(request, 'Reply sent.')
            return redirect('dashboard:conversation_detail', pk=convo.pk)
    else:
        form = ReplyForm()

    messages_list = convo.messages.order_by('created_at')
    messages_list.filter(sender_type='staff', read=False).update(read=True)

    return render(request, 'dashboard/conversation_detail.html', {
        'nav_context': 'dashboard',
        'conversation': convo,
        'messages': messages_list,
        'form': form,
    })


@login_required
def new_conversation(request):
    from django.contrib import messages as django_messages
    from .forms import NewConversationForm
    client = _get_client(request.user)

    if request.method == 'POST' and client:
        form = NewConversationForm(request.POST)
        if form.is_valid():
            convo = Conversation.objects.create(
                client=client,
                subject=form.cleaned_data['subject'],
                status='open',
            )
            Message.objects.create(
                conversation=convo,
                sender_type='client',
                content=form.cleaned_data['content'],
            )
            django_messages.success(request, 'Message sent!')
            return redirect('dashboard:conversation_detail', pk=convo.pk)
    else:
        form = NewConversationForm()

    return render(request, 'dashboard/new_conversation.html', {
        'nav_context': 'dashboard',
        'form': form,
    })


@login_required
def invoices(request):
    from django.core.paginator import Paginator
    client = _get_client(request.user)
    inv_list = Invoice.objects.filter(client=client).order_by('-created_at') if client else Invoice.objects.none()
    paginator = Paginator(inv_list, 10)
    page = paginator.get_page(request.GET.get('page'))
    return render(request, 'dashboard/invoices.html', {
        'nav_context': 'dashboard',
        'invoices': page,
    })


@login_required
def referrals(request):
    client = _get_client(request.user)
    referral_list = []
    referral_code = ''
    if client:
        referral_code = client.referral_code
        referral_list = Referral.objects.filter(referrer=client).order_by('-created_at')
    return render(request, 'dashboard/referrals.html', {
        'nav_context': 'dashboard',
        'referral_code': referral_code,
        'referrals': referral_list,
    })


@login_required
def profile(request):
    client = _get_client(request.user)
    return render(request, 'dashboard/profile.html', {
        'nav_context': 'dashboard',
        'client': client,
    })
