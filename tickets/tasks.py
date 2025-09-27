from celery import shared_task
from django.utils import timezone
from datetime import timedelta
from .models import Ticket

@shared_task
def check_ticket_escalation():
    now = timezone.now()
    tickets = Ticket.objects.filter(status__in=['open', 'in-progress'])
    
    print(f"[DEBUG] Checking {tickets.count()} tickets for escalation at {now}")
    
    for ticket in tickets:
        print(f"[DEBUG] Checking ticket ID {ticket.id}, priority={ticket.priority}, created_at={ticket.created_at}")
        
        escalated = False
        if ticket.priority == 'high' and ticket.created_at + timedelta(hours=1) < now:
            escalated = True
        elif ticket.priority == 'medium' and ticket.created_at + timedelta(hours=4) < now:
            escalated = True
        elif ticket.priority == 'low' and ticket.created_at + timedelta(hours=24) < now:
            escalated = True
        
        if escalated:
            print(f"[DEBUG] Escalating ticket ID {ticket.id}")
            ticket.status = 'escalated'
            ticket.save()
