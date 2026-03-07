from typing import Any
from django.core.management.base import BaseCommand, CommandParser
from django.contrib.auth.models import User
from faker import Faker

class Command(BaseCommand):
    help: str = 'Agregar usuarios falsos a la tabla auth_user'
    
    def add_arguments(self, parser: CommandParser) -> None:
        parser.add_argument( 
            "--cantidad",
            type=int,
            default=50,
            help='Cantidad de ususarios a crear (predeterminado: 50)',
        )
    
    def handle(self, *args: Any, **options: Any) -> str | None:
        faker = Faker('es_ES')
        cantidad = options['cantidad']
        
        self.stdout.write(f'Generando {cantidad} registros')
        
        for i in range(cantidad):
            User.objects.create_user(
                username = faker.unique.user_name(),
                first_name = faker.first_name(),
                last_name = faker.last_name(),
                email = faker.unique.email(),
                password = 'admin1234',
            )
        
            if (i + 1) % 10 == 0:
                self.style.SUCCESS(f'Creando {i + 1} registros')
        
        self.stdout.write(
            self.style.SUCCESS(f'Se generarón {cantidad} registros correctamente')
        )