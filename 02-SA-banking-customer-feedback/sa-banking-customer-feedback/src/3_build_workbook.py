"""Step 3: build customer_feedback_analysis.xlsx with live Excel formulas and charts.

Run from the project folder:  python src/3_build_workbook.py
Running this replaces the workbook, including any changes made in Excel.
"""
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.chart.series import DataPoint
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.table import Table, TableStyleInfo

PROJECT = Path(__file__).resolve().parents[1]
BANKS = ["Bank A", "Bank B", "Bank C", "Bank D", "Bank E"]
ISSUES = [
    "Login & verification", "App won't open or crashes", "Install, update & device",
    "Payments, cards & accounts", "Lotto, ads & notifications", "Speed & ease of use",
    "Branch & customer support", "Fees & data costs", "No specific issue given",
]
NOTES = [
    ("Purpose", "Find what drives low ratings for five South African banking apps, and what the banks should look at first."),
    ("Data", "2,500 real public Google Play reviews, the newest 500 for each of five anonymised banks, 25 September to 16 December 2026."),
    ("Source", "github.com/ImTshepi98/sa-banking-sentiment. The review text is not included here; it can be downloaded from the source."),
    ("Review_Data", "One row per review. Formatted as an Excel Table named Reviews."),
    ("Analysis", "KPI, bank and issue tables. Every number is a formula that reads Review_Data."),
    ("Dashboard", "KPI cards and charts linked to the Analysis sheet."),
    ("Low-star review", "A review with 1 or 2 stars. This project treats these as complaints."),
    ("App access issue", "Login & verification, App won't open or crashes, or Install, update & device."),
    ("Issue category", "Set by keyword rules on low-star reviews only. In a check of 100 reviews the rules matched a separate reading 75 times."),
    ("Caution", "Each bank has 500 reviews but over different dates, so do not read counts as customer numbers or as a monthly trend."),
]
BLUE, GREY, HEADER = "2A78D6", "B9B8B2", "1C5CAB"


def font(size=10, **options):
    return Font(name="Arial", size=size, **options)


def write_header(sheet, row, labels):
    for column, label in enumerate(labels, 1):
        cell = sheet.cell(row, column, label)
        cell.font = font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor=HEADER)
        cell.alignment = Alignment(vertical="center", wrap_text=True)


def add_start_sheet(sheet):
    sheet.title = "Start_Here"
    sheet["A1"] = "SOUTH AFRICAN BANKING APPS: CUSTOMER FEEDBACK ANALYSIS"
    sheet["A1"].font = font(14, bold=True)
    for row, (label, text) in enumerate(NOTES, 2):
        sheet.cell(row, 1, label).font = font(bold=True)
        sheet.cell(row, 2, text).font = font()
        sheet.cell(row, 1).alignment = Alignment(vertical="top")
        sheet.cell(row, 2).alignment = Alignment(vertical="top", wrap_text=True)
        sheet.row_dimensions[row].height = 30
    sheet.column_dimensions["A"].width = 22
    sheet.column_dimensions["B"].width = 95


def add_data_sheet(book, data):
    sheet = book.create_sheet("Review_Data")
    write_header(sheet, 1, data.columns)
    for row, record in enumerate(data.itertuples(index=False), 2):
        for column, value in enumerate(record, 1):
            if isinstance(value, pd.Timestamp):
                value = value.to_pydatetime()
            sheet.cell(row, column, value).font = font()
        sheet.cell(row, 2).number_format = "yyyy-mm-dd"
    for letter, width in zip("ABCDEFGH", (20, 13, 10, 12, 14, 28, 14, 12)):
        sheet.column_dimensions[letter].width = width
    table = Table(displayName="Reviews", ref=f"A1:H{len(data) + 1}")
    table.tableStyleInfo = TableStyleInfo(name="TableStyleLight1", showRowStripes=False)
    sheet.add_table(table)
    sheet.freeze_panes = "A2"


def add_analysis_sheet(book, last_row):
    sheet = book.create_sheet("Analysis")

    def data_range(letter):
        return f"Review_Data!${letter}$2:${letter}${last_row}"

    ids, dates, banks, stars, issues = (data_range(x) for x in "ABCDF")

    def put(row, column, value, number_format="General", **style):
        cell = sheet.cell(row, column, value)
        cell.number_format = number_format
        cell.font = font(**style)
        return cell

    put(1, 1, "CUSTOMER FEEDBACK KPI ANALYSIS", bold=True, size=14)
    write_header(sheet, 3, ["KPI", "Value", "How it is calculated"])
    kpis = [
        ("Total reviews", f"=COUNTA({ids})", "0", "Count of review IDs"),
        ("Average star rating", f"=AVERAGE({stars})", "0.00", "All reviews"),
        ("Low-star reviews", f'=COUNTIF({stars},"<=2")', "0", "1 or 2 stars"),
        ("Low-star rate", "=B6/B4", "0.0%", "Low-star reviews / all reviews"),
        ("5-star rate", f"=COUNTIF({stars},5)/B4", "0.0%", "5-star reviews / all reviews"),
        ("App access share of complaints", "=SUM(G23:G25)/B6", "0.0%",
         "Login, crash and install complaints / low-star reviews"),
        ("Complaints with no specific issue", "=G31/B6", "0.0%",
         "Low-star reviews where the rules found no specific issue"),
    ]
    for row, (label, formula, number_format, note) in enumerate(kpis, 4):
        put(row, 1, label)
        put(row, 2, formula, number_format, bold=True)
        put(row, 3, note, color="666666")

    put(12, 1, "By bank", bold=True, size=12)
    write_header(sheet, 13, ["Bank", "Reviews", "Average rating", "Low-star reviews", "Low-star rate",
                             "App access complaints", "Access share of complaints", "First review in sample"])
    for row, (bank, letter) in enumerate(zip(BANKS, "BCDEF"), 14):
        put(row, 1, bank)
        put(row, 2, f"=COUNTIF({banks},A{row})", "0")
        put(row, 3, f"=AVERAGEIF({banks},A{row},{stars})", "0.00")
        put(row, 4, f'=COUNTIFS({banks},A{row},{stars},"<=2")', "0")
        put(row, 5, f"=D{row}/B{row}", "0.0%")
        put(row, 6, f"=SUM({letter}23:{letter}25)", "0")
        put(row, 7, f"=F{row}/D{row}", "0.0%")
        put(row, 8, f"=_xlfn.MINIFS({dates},{banks},A{row})", "yyyy-mm-dd")

    put(21, 1, "Low-star reviews by issue and bank", bold=True, size=12)
    write_header(sheet, 22, ["Issue category", *BANKS, "Total", "Share of complaints"])
    for row, issue in enumerate(ISSUES, 23):
        put(row, 1, issue)
        for column, letter in enumerate("BCDEF", 2):
            put(row, column, f"=COUNTIFS({issues},$A{row},{banks},{letter}$22)", "0")
        put(row, 7, f"=SUM(B{row}:F{row})", "0")
        put(row, 8, f"=G{row}/$G$32", "0.0%")
    put(32, 1, "Total", bold=True)
    for column, letter in enumerate("BCDEFG", 2):
        put(32, column, f"=SUM({letter}23:{letter}31)", "0", bold=True)
    put(32, 8, "=G32/$G$32", "0.0%", bold=True)
    for column in range(1, 9):
        sheet.cell(32, column).border = Border(top=Side(style="thin"))
    put(33, 1, "Check: total equals low-star reviews", color="666666")
    put(33, 2, '=IF(G32=B6,"OK","CHECK")', color="666666")

    sheet.conditional_formatting.add("B23:F31", ColorScaleRule(
        start_type="num", start_value=0, start_color="FFFFFF", end_type="max", end_color="6FA3E0"))
    sheet.column_dimensions["A"].width = 36
    for letter in "BCDEFGH":
        sheet.column_dimensions[letter].width = 15
    sheet.row_dimensions[13].height = sheet.row_dimensions[22].height = 30
    return sheet


def add_bar_chart(dashboard, analysis, anchor, title, values, labels, highlight, number_format, width):
    chart = BarChart()
    chart.type, chart.title = "bar", title
    chart.add_data(Reference(analysis, range_string=f"Analysis!{values}"))
    chart.set_categories(Reference(analysis, range_string=f"Analysis!{labels}"))
    chart.legend, chart.gapWidth, chart.roundedCorners = None, 50, False
    chart.title.overlay = False
    chart.x_axis.delete, chart.y_axis.delete = False, True
    chart.x_axis.scaling.orientation = "maxMin"
    chart.y_axis.majorGridlines, chart.y_axis.scaling.min = None, 0
    series = chart.series[0]
    series.graphicalProperties.solidFill = GREY
    for index in highlight:
        point = DataPoint(idx=index)
        point.graphicalProperties.solidFill = BLUE
        series.dPt.append(point)
    series.dLbls = DataLabelList(showVal=True, showSerName=False, showCatName=False,
                                 showLegendKey=False, showPercent=False, numFmt=number_format)
    chart.width, chart.height = width, 9.5
    dashboard.add_chart(chart, anchor)


def add_dashboard_sheet(book, analysis):
    sheet = book.create_sheet("Dashboard")
    sheet.sheet_view.showGridLines = False
    sheet["A1"] = "SOUTH AFRICAN BANKING APPS: CUSTOMER FEEDBACK DASHBOARD"
    sheet["A1"].font = font(16, bold=True)
    sheet["A2"] = "Google Play reviews, newest 500 for each of five anonymised banks, 25 Sep to 16 Dec 2026"
    sheet["A2"].font = font(color="666666")
    cards = [("A", "Reviews", "B4", "#,##0"), ("D", "Average rating", "B5", "0.00"),
             ("G", "Low-star rate", "B7", "0.0%"), ("J", "App access share of complaints", "B9", "0%")]
    for letter, label, source, number_format in cards:
        sheet[f"{letter}4"] = label
        sheet[f"{letter}4"].font = font(color="666666")
        value = sheet[f"{letter}5"]
        value.value, value.number_format = f"=Analysis!{source}", number_format
        value.font, value.alignment = font(20, bold=True), Alignment(horizontal="left")
    sheet.row_dimensions[5].height = 30
    for letter in "ABCDEFGHIJKLMNO":
        sheet.column_dimensions[letter].width = 11

    add_bar_chart(sheet, analysis, "A7", "Low-star reviews by issue", "$G$23:$G$31", "$A$23:$A$31", (0, 1, 2), "0", 16)
    add_bar_chart(sheet, analysis, "I7", "Low-star rate by bank", "$E$14:$E$18", "$A$14:$A$18", (3,), "0.0%", 14)
    add_bar_chart(sheet, analysis, "A28", "App access complaints by bank", "$F$14:$F$18", "$A$14:$A$18", (3,), "0", 16)

    sheet["I29"] = "What this shows"
    sheet["I29"].font = font(12, bold=True)
    summary = [
        (30, "About half of complaints are about getting into the app: logging in, opening it or installing it."),
        (32, "Bank D has the highest low-star rate, and most of its complaints are access problems."),
        (34, "Next step: ask support teams for login and crash logs to confirm the causes before changing anything."),
    ]
    for row, text in summary:
        sheet.merge_cells(f"I{row}:O{row + 1}")
        sheet[f"I{row}"] = text
        sheet[f"I{row}"].font = font()
        sheet[f"I{row}"].alignment = Alignment(wrap_text=True, vertical="top")
    sheet.page_setup.orientation = "landscape"
    sheet.page_setup.fitToWidth = sheet.page_setup.fitToHeight = 1
    sheet.sheet_properties.pageSetUpPr.fitToPage = True


if __name__ == "__main__":
    reviews = pd.read_csv(PROJECT / "data" / "customer_feedback.csv", parse_dates=["Review_Date"])
    workbook = Workbook()
    add_start_sheet(workbook.active)
    add_data_sheet(workbook, reviews)
    analysis_sheet = add_analysis_sheet(workbook, len(reviews) + 1)
    add_dashboard_sheet(workbook, analysis_sheet)
    workbook.save(PROJECT / "excel" / "customer_feedback_analysis.xlsx")
    print("Saved customer_feedback_analysis.xlsx")
