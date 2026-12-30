from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from  openpyxl.chart import BarChart, Reference

wb = Workbook()
ws = wb.active
ws.title = "Costs"
ws["A1"] = "COST YA NYUMBA - PRO DASHBOARD"
ws["A1"].font = Font(bold=True, size=14)

headers = ["Item", "Budget", "Halisi", "Imebaki"]
for i, h in enumerate(headers, start=1):
    c = ws.cell(row=3, column=i, value=h)
    c.font = Font(bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor="4472C4")

    data = [
        ["Ukuta", 50000, 48000],
        ["Pia", 30000, 25000],
        ["Mlango", 20000, 16000],
        ["Dirisha", 25000, 20000],
        ["Sakafu", 20000, 18000],
        ["Rangi", 5000, 4000],
    ]

    row = 4
    for item, budget, halisi in data:
        ws.cell(row=row, column=1, value=item)
        ws.cell(row=row, column=2, value=budget)
        ws.cell(row=row, column=3, value=halisi)
        ws.cell(row=row, column=4, value=f"=B{row}-C{row}")
        row += 1

    ws.cell(row=row, column=1, value= "TOTAL").font = Font(bold=True)
    ws.cell(row=row, column=2, value=f"=SUM(B4:B{row-1})").font = Font(bold=True)
    ws.cell(row=row, column=3, value=f"=SUM(C4:C{row-1})").font = Font(bold=True)
    ws.cell(row=row, column=4, value=f"=SUM(D4:D{row-1})").font = Font(bold=True)


    chart = BarChart()
    chart.title = "Budget vs Halisi"
    chart.y_axis.title = "Ksh"
    chart_data = Reference(ws, min_col=2, min_row=3, max_row=9,max_col=3)
    cats = Reference(ws, min_col=1, min_row=4, max_row=9)
    chart.add_data(chart_data, titles_from_data=True)
    chart.set_categories(cats)
    ws.add_chart(chart, "F3")

    dash = wb.create_sheet("Dashboard")
    dash["A1"] = "MUHTASARI"
    dash["A1"].font = Font(bold=True, size=14)
    dash["A3"] = "Jumla Budget"
    dash["B3"] = "=SUM(Costs!B4:B9)"
    dash["A4"] = "Jumla Halisi"
    dash["B4"] = "=SUM(Costs!C4:C9)"
    dash["A5"] = "Imebaki"
    dash["B5"] = "=SUM(Costs!D4:D9)"
    dash["A7"] = "Item Ghali Zaidi"
    dash["B7"] = "Ukuta - 50000"

    from openpyxl.chart import PieChart
    pie = PieChart()
    pie.title = "Wapi Pesa Imeenda - Halisi"
    labels= Reference(ws, min_col=1, min_row=4, max_row=9)
    data_pie = Reference(ws, min_col=3, min_row=4, max_row=9)
    pie.add_data(data_pie, titles_from_data=False)
    pie.set_categories(labels)
    dash.add_chart(pie,"A9")

    wb.save("pro_dashboard.xlsx")
    print("IMEFANYIKA! Fungua pro_dashboard.xlsx")

    
        
        
        

