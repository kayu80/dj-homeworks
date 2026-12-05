import csv

from django.core.management.base import BaseCommand

from phones.models import Phone


class Command(BaseCommand):
    def add_arguments(self, parser):
        pass

    def handle(self, *args, **options):
        with open('phones.csv', 'r', encoding='utf-8') as file:
            phones = list(csv.DictReader(file, delimiter=';'))

        for item in phones:
            Phone.objects.update_or_create(
                id=item['id'],
                defaults={
                    'name': item['name'],
                    'price': item['price'],
                    'image': item['image'],
                    'release_date': item['release_date'],
                    'lte_exists': item['lte_exists'].lower() == 'true',
                },
            )

        self.stdout.write(self.style.SUCCESS(f'Импортировано записей: {len(phones)}'))
