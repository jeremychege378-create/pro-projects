items = [
    ("Ukuta", 4, 12000,20000),
    ("Pia", 1, 25000,0),
    ("Mlango", 2,8000,0),
    ("Dirisha", 4,5000,0),
    ("Sakafu", 1,18000,0),
    ("Rangi", 1,4000,0),
]

total_jumla = 0
total_lipwa = 0

for item,qty,bei,lipwa in items:
    jumla = qty*bei
    imebaki = jumla-lipwa
    status = "Ghali" if jumla > 20000 else "Nafuu"

    print(f"{item} - Jumla: {jumla} - Status: {status} - Imebaki: {imebaki}")

    total_jumla += jumla
    total_lipwa += lipwa


    print(f"\nTOTAL Jumla: {total_jumla}")
    print(f"TOTAL Imebaki: {total_jumla - total_lipwa}")