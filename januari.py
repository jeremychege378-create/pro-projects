from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.chart import BarChart, Reference

wb = Workbook()
ws = wb.active
ws.title = "Januari"
ws["A1"] = "BUDGET YA JANUARI 2027"
ws["A1"].font = Font(bold=True, size=14)


headers = ["Wiki", "Matumizi", "Budget"]
for i, h in enumerate(headers, start=1):
    c = ws.cell(row=3, column=i, value=h)
    c.font = Font(bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor="548235")

    data= [
        ["Wiki 1",8000, 10000],
        ["Wiki 2",9500, 10000],
        ["Wiki 3",7000, 10000],
        ["Wiki 4",12000, 10000],
    ]

    row = 4
    for wiki, matumizi, budget in data:
        ws.cell(row=row, column=1, value=wiki)
        ws.cell(row=row, column=2, value=matumizi)
        ws.cell(row=row, column=3, value=budget)
        ws.cell(row=row, column=4, value=f"=B{row}-C{row}")
        row += 1
        
        ws.cell(row=row, column=1, value= "TOTAL").font = Font(bold=True)
        ws.cell(row=row, column=2, value=f"=SUM(B4:B{row-1})").font = Font(bold=True)
        ws.cell(row=row, column=3, value=f"=SUM(C4:C{row-1})").font = Font(bold=True)
        
        
        chart = BarChart()
        chart.title = "Matumizi vs Budget - Januari"
        chart_data = Reference(ws, min_col=2, min_row=3, max_row=7, max_col=3)
        cats = Reference(ws, min_col=1, min_row=4, max_row=7)
        chart.add_data(chart_data, titles_from_data=True)
        chart.set_categories(cats)
        ws.add_chart(chart, "E3")

        wb.save("januari.xlsx")
        print("JANUARI IMEFANYIKA")
        
