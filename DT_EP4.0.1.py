#LEER ARCHIVO CSV

import csv

with open("D:\\Migue\\Downloads\\business-operations-survey-2022-business-finance.csv") as document:
    lector = csv.reader(document)
    for row in lector:
        print(row)
