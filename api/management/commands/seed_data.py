from django.core.management.base import BaseCommand

from api.models import Category, Product

DATA = {
    "Laptops": [("LAP-001", "Laptop Lenovo ThinkPad E14", "3299.00", 12),
                ("LAP-002", "Laptop ASUS Vivobook 15", "2199.00", 4)],
    "Periféricos": [("PER-001", "Teclado mecánico Redragon", "189.90", 35),
                    ("PER-002", "Mouse Logitech G203", "99.90", 3)],
    "Monitores": [("MON-001", "Monitor LG 24 pulgadas IPS", "549.00", 18)],
}


class Command(BaseCommand):
    help = "Carga datos de ejemplo del inventario"

    def handle(self, *args, **options):
        for category_name, products in DATA.items():
            category, _ = Category.objects.get_or_create(name=category_name)
            for sku, name, price, stock in products:
                Product.objects.get_or_create(
                    sku=sku,
                    defaults={"name": name, "price": price,
                              "stock": stock, "category": category},
                )
        self.stdout.write(self.style.SUCCESS("Datos de ejemplo cargados"))
