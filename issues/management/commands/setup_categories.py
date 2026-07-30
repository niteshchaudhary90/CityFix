from django.core.management.base import BaseCommand
from issues.models import Category

class Command(BaseCommand):
    help = 'Setup default categories'

    def handle(self, *args, **kwargs):
        categories = [
            '🛣️ Road & Pothole Problem',
            '💧 Water Supply Problem',
            '🗑️ Garbage & Waste Problem',
            '💡 Electricity & Streetlight',
            '🌳 Park & Public Space',
            '🚰 Drainage & Sewage',
            '🏗️ Construction & Building',
            '🚦 Traffic & Signal Problem',
            '🏥 Health & Sanitation',
            '📶 Internet & Communication',
            '🏫 School & Education Facility',
            '🚌 Public Transport Problem',
            '⚠️ Safety & Security',
            '🌊 Flood & Natural Disaster',
            '📋 Other Issue',
        ]

        created = 0
        for name in categories:
            obj, was_created = Category.objects.get_or_create(name=name)
            if was_created:
                created += 1
                self.stdout.write(f'✅ Created: {name}')
            else:
                self.stdout.write(f'⏭️ Already exists: {name}')

        self.stdout.write(
            self.style.SUCCESS(
                f'\n🎉 Done! {created} categories created!'
            )
        )