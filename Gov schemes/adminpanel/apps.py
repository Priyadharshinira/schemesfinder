from django.apps import AppConfig
import threading

class AdminpanelConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'adminpanel'

    def ready(self):
        # Run only after all migrations
        threading.Thread(target=self.create_default_admins).start()

    def create_default_admins(self):
        from django.db.utils import OperationalError, ProgrammingError
        from .models import AdminUser

        try:
            users = [
                {'userid': 'admin1', 'password': 'pass123'},
                {'userid': 'admin2', 'password': 'pass234'},
                {'userid': 'admin3', 'password': 'pass345'},
                {'userid': 'admin4', 'password': 'pass456'},
            ]
            for user in users:
                AdminUser.objects.get_or_create(
                    userid=user['userid'],
                    defaults={'password': user['password']}
                )
        except (OperationalError, ProgrammingError):
            # This handles the case when DB tables are not yet created
            pass
