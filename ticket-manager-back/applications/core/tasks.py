import datetime
from django.utils import timezone
from django.core.mail import send_mail
from celery import shared_task

from applications.tickets.models import Reservation


@shared_task
def de_prueba():
    print(f"Ejecutando tarea Celery Beat: notify_reservas_2_dias")
    return "Tarea ejecutada correctamente"


@shared_task
def notify_reservas_2_dias():
    try:
        target_date = timezone.now().date() + datetime.timedelta(days=2)

        print(f"[CELERY] Buscando reservas con fecha de viaje = {target_date}")
        reservas = Reservation.objects.filter(travel_date=target_date, travel_status='PEND')

        if not reservas.exists():
            print("[CELERY] No hay reservas pendientes en esa fecha.")
            return "Sin reservas"

        for r in reservas:
            subject = f"✈️ Recordatorio: Tu vuelo a {r.destination} en 2 días"
            message = (
                f"Hola {r.user.first_name or r.user.username},\n\n"
                f"Tu vuelo a {r.destination} está programado para el {r.travel_date}.\n"
                f"Por favor revisa tu reserva en el sistema.\n\n"
                f"Saludos,\nEquipo de Reservas"
            )

            send_mail(
                subject,
                message,
                'aaronbravoepn@gmail.com',
                [r.user.email],
                fail_silently=False,
            )

            print(f"[CELERY] Correo enviado a {r.user.email} ({r.destination})")

        return f"Correos enviados: {reservas.count()}"

    except Exception as e:
        print(f"[CELERY ERROR] {e}")
        return str(e)
