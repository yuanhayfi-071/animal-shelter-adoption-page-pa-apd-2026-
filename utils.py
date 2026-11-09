from tabulate import tabulate
from data import animal_data

ANI_HEADER = ("Animal ID", "Name", "Species", "Variety", "Sex")
ANIDETAIL_HEADER = ("Animal ID", "Name", "Species", "Variety", "Age", "Sex", "Notes")

def show_table(rows, headers):
    print(tabulate(rows, headers=headers, tablefmt="grid"))

def allAnimal_format():
    return [
        [key, item['name'], item['species'], item['variety'], item['sex']]
        for key, item in animal_data.items()
    ]

def aniDetail_format(aniID):
    item = animal_data[aniID]
    return [
        [aniID, item['name'], item['species'], item['variety'], item['age'], item['sex'], item['notes']]
    ]

print(f"""
    all animal:
    {show_table(allAnimal_format(), ANI_HEADER)}
""")

aniID = input("ketik id (contoh: cat1)\n> ")
print(f"""
    {show_table(aniDetail_format(aniID), ANIDETAIL_HEADER)}
""")