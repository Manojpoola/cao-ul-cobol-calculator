with open("CAOcalc.cbl", "r") as f:
    lines = f.read().splitlines()

# 1. Add SELECT REPORT-FILE in FILE-CONTROL after COURSE-POINTS-FILE
if not any("REPORT-FILE" in l for l in lines):
    for i, l in enumerate(lines):
        if "SELECT COURSE-POINTS-FILE" in l:
            # Find the period ending SELECT COURSE-POINTS-FILE
            j = i
            while j < len(lines) and "." not in lines[j]:
                j += 1
            sel_lines = [
                '    SELECT REPORT-FILE ASSIGN TO "CAO-REPORT.rpt"',
                "        ORGANIZATION IS LINE SEQUENTIAL",
                "        REPORT IS COUNTY-REPORT.",
            ]
            lines[j + 1 : j + 1] = sel_lines
            break

# 2. Add FD REPORT-FILE and REPORT SECTION before WORKING-STORAGE SECTION (first occurrence)
if not any("FD  REPORT-FILE" in l for l in lines):
    for i, l in enumerate(lines):
        if "WORKING-STORAGE SECTION" in l.upper():
            rep_blocks = [
                "FD  REPORT-FILE",
                "    REPORT IS COUNTY-REPORT.",
                "",
                "REPORT SECTION.",
                "RD  COUNTY-REPORT",
                "    PAGE LIMIT IS 60 LINES",
                "    HEADING 1",
                "    FIRST DETAIL 5",
                "    LAST DETAIL 52.",
                "",
                "01  TYPE IS REPORT HEADING.",
                "    02 LINE 1.",
                '        03 COLUMN 1 PIC X(38) VALUE "UL CAO ADMISSIONS & POINTS REPORT".',
                "",
                "01  RPT-COUNTY-LINE TYPE IS DETAIL.",
                "    02 LINE PLUS 1.",
                "        03 COLUMN 5  PIC X(15) SOURCE RPT-C-NAME.",
                "        03 COLUMN 22 PIC Z9     SOURCE RPT-C-CNT.",
                "",
                "01  TYPE IS REPORT FOOTING.",
                "    02 LINE PLUS 2.",
                '        03 COLUMN 5  PIC X(25) VALUE "TOTAL COUNTED APPLICANTS:".',
                "        03 COLUMN 32 PIC Z9     SOURCE TOTAL-COUNTED.",
                "",
            ]
            lines[i:i] = rep_blocks
            break

# 3. Add RPT-C-NAME and RPT-C-CNT right before COUNTY-COUNTS.
if not any("RPT-C-NAME" in l for l in lines):
    for i, l in enumerate(lines):
        if "COUNTY-COUNTS." in l:
            rpt_vars = [
                "01  RPT-C-NAME         PIC X(15).",
                "01  RPT-C-CNT          PIC 99.",
            ]
            lines[i:i] = rpt_vars
            break

# 4. INITIATE / GENERATE / TERMINATE county report right after county display loop
if not any("INITIATE COUNTY-REPORT" in l for l in lines):
    for i, l in enumerate(lines):
        if "Total counted :" in l:
            gen_lines = [
                "    INITIATE COUNTY-REPORT",
                "    PERFORM VARYING IDX FROM 1 BY 1 UNTIL IDX > 26",
                "        MOVE COUNTY-NAME(IDX) TO RPT-C-NAME",
                "        MOVE COUNTY-COUNT(IDX) TO RPT-C-CNT",
                "        GENERATE RPT-COUNTY-LINE",
                "    END-PERFORM",
                "    TERMINATE COUNTY-REPORT",
            ]
            lines[i + 1 : i + 1] = gen_lines
            break

with open("CAOcalc.cbl", "w") as f:
    f.write("\n".join(lines) + "\n")

print("Patched Step 7a successfully.")
