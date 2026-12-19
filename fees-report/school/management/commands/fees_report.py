from decimal import Decimal

from django.core.management.base import BaseCommand

from school.models import Student


class Command(BaseCommand):
    help = "School fees collected per class for one term"

    def add_arguments(self, parser):
        parser.add_argument("term")

    def handle(self, *args, **options):
        term = options["term"]
        classes = {}
        for student in Student.objects.all():
            for invoice in student.invoices.all():
                if invoice.term != term:
                    continue
                row = classes.setdefault(
                    student.class_name, {"students": set(), "billed": Decimal("0"), "paid": Decimal("0")}
                )
                row["students"].add(student.id)
                row["billed"] += invoice.amount
                for payment in invoice.payments.all():
                    row["paid"] += payment.amount

        for class_name in sorted(classes):
            row = classes[class_name]
            outstanding = row["billed"] - row["paid"]
            rate = row["paid"] / row["billed"] * 100
            self.stdout.write(
                f"{class_name:<6} students={len(row['students']):>3} billed={row['billed']:>12} "
                f"paid={row['paid']:>12} outstanding={outstanding:>11} collected={rate:5.1f}%"
            )
