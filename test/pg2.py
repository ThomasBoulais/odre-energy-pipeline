import json 
import os
from pathlib import Path


with open(Path(__file__)+'/get_catalog_datasets.json', 'r') as file:
    j_cat = json.loads(file.read())


print(j_cat.get("total_count"))

l_cat = []
nb_ds = 0

with open(Path(__file__)+'/catalog_datasets_summary.txt', 'w') as file:

    for dataset in j_cat.get("results"):
        nb_ds += 1
        dataset_id = dataset.get("dataset_id")
        dataset_title = dataset.get("metas").get("default").get("title")
        dataset_descr = dataset.get("metas").get("default").get("description_fr")
        l_cat.append((dataset_id, dataset_title, dataset_descr))

        file.write(dataset_id + '\n' + dataset_title + '\n' + dataset_descr[:120] + '\n' + '-'*80 + '\n\n')

print(nb_ds)