import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill

expo_df = pd.read_csv("data/leads_expo.csv")
fb_df = pd.read_csv("data/leads_facebook.csv")
web_df = pd.read_csv("data/leads_website.csv")

expo_df = expo_df.rename(columns={
    "NOMBRE": "Nombre",
    "TEL": "Telefono",
    "EMAIL": "Email",
})
fb_df = fb_df.rename(columns={
    "Full Name": "Nombre",
    "Phone": "Telefono",
    "Email": "Email",
})
web_df = web_df.rename(columns={
    "nombre": "Nombre",
    "telefono": "Telefono",
    "correo": "Email",
})

expo_df["Fuente"] = "Expo"
fb_df["Fuente"] = "Facebook"
web_df["Fuente"] = "Web"

final_columns = ["Nombre", "Telefono", "Email"]
dirty_report_df = pd.concat([
    expo_df[final_columns],
    fb_df[final_columns],
    web_df[final_columns]
], ignore_index=True)

report_df = dirty_report_df.dropna(subset=["Nombre"])
report_df["Nombre"] = report_df["Nombre"].str.strip().str.title()
report_df["Telefono"] = report_df["Telefono"].astype(str).str.replace(r'\D', '', regex=True)
report_df["Email"] = report_df["Email"].astype(str).str.replace(' ', '').str.lower()

phone_exist = report_df["Telefono"].notna() & (report_df["Telefono"] != '')
without_phone_duplicates_report = report_df[phone_exist].drop_duplicates(subset="Telefono")
withou_email_duplicates_report = report_df[~phone_exist].dropna(subset="Email").drop_duplicates(subset="Email")
final_report = pd.concat([without_phone_duplicates_report, withou_email_duplicates_report], ignore_index=True)

final_report.to_excel("Leads_Report.xlsx", index=False, engine="openpyxl")
print("--- Report is already created ---")


book = load_workbook("Leads_Report.xlsx")
sheet = book.active
bold_header = Font(bold=True, color="FFFFFF")
header_background = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")

for cell in sheet[1]:
    cell.font = bold_header
    cell.fill = header_background

for col in sheet.columns:
    ancho_maximo = max(len(str(cell.value)) for cell in col if cell.value is not None)
    col_letter = col[0].column_letter
    sheet.column_dimensions[col_letter].width = ancho_maximo + 2

sheet.freeze_panes = "A2"

book.save("Leads_Report.xlsx")

print("--- Styles aplicated ---")