import csv


def import_visits(file, add_visit):
    for row in csv.reader(file):
        add_visit(card=row[0], came=row[3], left=row[4], door=row[7])
