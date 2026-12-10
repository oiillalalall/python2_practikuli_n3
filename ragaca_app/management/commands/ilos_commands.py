from django.core.management import BaseCommand
from ragaca_app.models import *

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        print(Item.item_objects.expensive_items())
        print(Item.item_objects.cheap_items())