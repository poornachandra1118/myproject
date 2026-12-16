from django.db.models.signals import post_save

from django.dispatch import receiver
from .models import *

from django.core.mail import send_mail
from Event_hub import settings


@receiver(post_save,sender=MyRegistrations)
def my_registration_post_save(sender,instance,created,**kwarg):
    if created:
        print('New record!')
        reg_id=instance.Registration_id
        attn_id=instance.Attendee_id
        event_id=instance.Event_id
        email=instance.Email
        firstname=instance.First_name
        lastname=instance.Last_name
        tk_type=instance.Ticket_type
        tk_price=instance.Price_per_ticket
        total_tk_count=instance.No_of_tickets
        total_tk_price=instance.Total_price
        
        # event=Events.objects.get(Event_id=event_id.Event_id)
        # event.Event_total_registers=int(Events.objects.get(Event_id=event_id.Event_id).Event_total_registers)+1
        # event.save()
        
        event_id.Event_total_registers+=1
        event_id.save(update_fields=['Event_total_registers'])
        
        # tk=MyRegistrations.objects.get(Registration_id=reg_id)
        # tk.Ticket_Sno=Events.objects.get(Event_id=event_id.Event_id).Event_total_registers
        # tk.save()
        instance.Ticket_Sno=event_id.Event_total_registers
        instance.save(update_fields=['Ticket_Sno'])
        
        message=f"""
                    Booking Info
        Ticket Info             type :{tk_type}
            Sno                 :{MyRegistrations.objects.get(Registration_id=reg_id).Ticket_Sno}
            User Name           :{attn_id}
            event Name          :{event_id}
            Ticket Id           :{reg_id}
            Ticket Holder Name  :{firstname} {lastname}
            Ticket Price        :{tk_price}
            Ticket Quantity     :{total_tk_count}
            Total Price         :{total_tk_price}
        """
        print(message,email)
        send_mail(
                    "Event Registration Info",
                    message,
                    settings.DEFAULT_FROM_EMAIL,
                    [email],
                fail_silently=True,
                )
        
    else:
        print('Updated record!')
