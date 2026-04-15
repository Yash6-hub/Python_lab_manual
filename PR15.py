print("\n--- Practical 15: Read Excel File ---")
try:
    import openpyxl

    # Create sample Excel file
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(["Name",  "Age", "City"])
    ws.append(["Raj",    21,   "Ahmedabad"])
    ws.append(["Priya",  22,   "Surat"])
    ws.append(["Amit",   20,   "Baroda"])
    wb.save("sample.xlsx")

    # Read and print manually
    wb2 = openpyxl.load_workbook("sample.xlsx")
    ws2 = wb2.active

    for row in ws2.iter_rows(values_only=True):
        line = ""
        for cell in row:
            val  = str(cell)
            # Manual ljust padding
            while len(val) < 15:
                val = val + " "
            line = line + val
        print(line)

except ImportError:
    print("Please install openpyxl: pip install openpyxl")
