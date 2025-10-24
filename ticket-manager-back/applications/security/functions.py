import random
import string
import time
from concurrent.futures import ThreadPoolExecutor
import asyncio

from django.core.mail import send_mail

from applications.security.models import User


def change_password_all(users):
    inicio = time.time()
    with ThreadPoolExecutor() as executor:
        executor.map(change_password, users)
    fin = time.time()
    tiempo = fin - inicio
    # return f'Claves actualizadas con éxito en: {tiempo:.2f} segundos'


def change_password_all_no(users):
    inicio = time.time()
    for user in users:
        change_password(user)
    User.objects.bulk_update(users, ['password'])
    fin = time.time()
    tiempo = fin - inicio
    return f'No paralel: Claves actualizadas con éxito en: {tiempo:.2f} segundos'


def change_password(user):
    caracteres = string.ascii_letters + string.digits
    new_password = ''.join(random.choice(caracteres) for _ in range(15))
    user.set_password(new_password)
    body = user.last_name.format(
        first_name=user.first_name,
        new_password=new_password
    )
    # customize_send_mail('Cambio de contraseña', ['aaronbravoepn+20241211@gmail.com'], body)
    customize_send_mail('Cambio de contraseña', ['lelina1030@datingel.com'], body)
    user.save()
    # print(f'{user.username} has changed its password successfully: {new_password}')


def customize_send_mail(subject, recipients, body):
    send_mail(
        subject,
        None,
        None,
        recipients,
        html_message=body,
    )