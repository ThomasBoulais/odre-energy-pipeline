import os 
from pathlib import Path
# import pandas as pd

# CATALOG_FOLDER_PATH = Path(__file__)+"/data/catalog"

# pd.read_csv(CATALOG_FOLDER_PATH+"/catalog_datasets.csv")

import csv2pdf

CATALOG_SUM_CSV_PATH = Path(__file__) + '/data/catalog/catalog_summary_datasets.csv'
CATALOG_SUM_CSV2_PATH = Path(__file__) + '/data/catalog/catalog_summary_datasets2.csv'
CATALOG_SUM_PDF_PATH = Path(__file__) + '/data/catalog/catalog_summary_datasets.pdf'

with open(CATALOG_SUM_CSV_PATH, 'r', encoding='utf-8') as file1:
    with open(CATALOG_SUM_CSV2_PATH, 'w', encoding="utf-8") as file2:
        text = file1.read()
        file2.write(text.encode("ascii", "ignore").decode("ascii"))

print(len(text))
print(len(text.encode("ascii", "ignore").decode("ascii")))

csv2pdf.convert(CATALOG_SUM_CSV2_PATH, CATALOG_SUM_PDF_PATH, size=1)