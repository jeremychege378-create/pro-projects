from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

print(" === COST YA NYUMBA - Inaandika Excel ===")


items_list = []

while True:
    item = input("Ingiza Item (ama 'isha'):")
    if item.lower() == "Isha":
        break


    qty = int(input(f"QTY ya {item}:"))
    bei = int(input(f"Bei ya moja ya {item}:"))
    lipwa = int(input(f"Umeshalipa ngapi kwa {item}?:"))

    jumla = qty*bei
    imebaki = jumla - lipwa
    status = "Ghali" if jumla > 20000 else "Nafuu"

    items_list.append([item,qty,bei,jumla,status,lipwa,imebaki])
    print(f"-> {item} imeongezwa! Jumla; {jumla}\n")

    wb = Workbook()
    ws = wb.active
    ws.title = "Cost"

    headers = ["Item", "QTY", "Bei ya moja", "Jumla","Status", "Imelipwa", "Imebaki"]
    ws.append(headers)

    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(start_color="2E86DE", end_color="2E86DE", fill_tpe="solid")

        for row in items_list:
            ws.append(row)

            total_jumla = sum(r[3] for r in items_list)
            total_lipwa = sum(r[5] for r in items_list)
            total_baki = sum(r[6] for r in items_list)
            ws.append(["TOTAL","", "",total_jumla,"",total_lipwa, total_baki])

            for col in ["A","B","C","D","E","G"]:
                ws.column_dimensions[col].width =15

                wb.save("cost_ya_nyumba.xlsx")
                print("\n IMEFANYIKA! Fungua file 'cost_ya_nyumba.xlsx' kwa folder ya converter")
                print(f"TOTAL Jumla: {total_jumla} - TOTAL Imebaki: {total_baki}")

    