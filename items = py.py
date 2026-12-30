print("=== COST YA NYUMBA ===")
print("Andika 'isha' kwa Item ili kumaliza\n")

total_jumla = 0
total_lipwa = 0

while Trust:
    item = input("Ingiza Item (ama 'isha'):")
    if item.lower() == "isha":
        break

    qty = int(input(f"QTY ya {item}:"))
    bei = int(input(f"Bei ya moja ya {item}:"))
    lipwa = int(input(f"Umeshalipa ngapi kwa {item}? (0 kama bado):"))

    jumla = qty*bei
    imebaki = jumla - lipwa
    status = "Ghali" if jumla > 20000 else "Nafuu"

    print(f" -> {item} - Jumla: {jumla} - Status: {status} - Imebaki: {imebaki}\n")

    total_jumla += jumla
    total_lipwa += lipwa


    print("\n ===MUHTASARI ===")
    print(f"TOTAL Jumla: {total_jumla}")
    print(f"TOTAL Imelipwa: {total_lipwa}")
    print(f"TOTAL Imebaki: {total_jumla - total_lipwa}")
    