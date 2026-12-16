from django.core.management.base import BaseCommand

from apps.opportunities.models import Reminder
from apps.opportunities.reminders import generate_reminders


class Command(BaseCommand):
    help = (
        'Genera los recordatorios de seguimiento (Inactividad, Visita mañana y Documento por '
        'vencer), cierra los que ya no aplican y actualiza el de documentos. Idempotente: se '
        'puede correr varias veces al día sin duplicar. D-06 (DS-58): por ahora se corre a mano; '
        'el programador (GitHub Actions Cron o pg_cron) se decide con el despliegue.'
    )

    def handle(self, *args, **options):
        result = generate_reminders()
        created = ', '.join(f'{label} {result["created"][value]}'
                            for value, label in Reminder.Type.choices
                            if value != Reminder.Type.NUEVA_ASIGNACION)
        self.stdout.write(self.style.SUCCESS(
            f'Recordatorios creados: {created}. Actualizados: {result["updated"]}. '
            f'Cerrados automáticamente: {result["closed"]}.'
        ))
