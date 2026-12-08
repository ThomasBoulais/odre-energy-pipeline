import os 
import requests 
import json
from pathlib import Path

DATASET_FOLDER_PATH = Path(__file__).parent / "data" / "datasets"

l_datasets = [
    "equilibre-national-mensuel-rpt-injection-soutirage",
    "soutirages-regionaux-quotidiens-provisoires-rpt",
    "soutirages-quotidiens-provisoires-rpt-par-section",
]

os.makedirs(DATASET_FOLDER_PATH, exist_ok=True)

for e_dataset in l_datasets:
    url = f"https://odre.opendatasoft.com/api/explore/v2.1/catalog/datasets/{e_dataset}/exports/json"

    response = requests.get(url)
    print(f"{e_dataset} - {response.status_code}")


    with open(DATASET_FOLDER_PATH / f'{e_dataset}.json', mode='w', encoding="utf-8") as file:
        j_content = json.loads(response.content)
        json.dump(j_content, file, ensure_ascii=False, indent=4)
        # file.write(response.content)