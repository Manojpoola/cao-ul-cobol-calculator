with open("CAOcalc.cbl", "r") as f:
    text = f.read()

# 1. Add SELECT REPORT-FILE in FILE-CONTROL after COURSE-POINTS-FILE
if "REPORT-FILE" not in text:
    idx = text.find("SELECT COURSE-POINTS-FILE")
    if idx != -1:
        dot = text.find(".", idx)
        if dot != -1:
            sel = '\n    SELECT REPORT-FILE ASSIGN TO "CAO-REPORT.rpt"\n        ORGANIZATION IS LINE SEQUENTIAL.'
            text = text[:dot + 1] + sel + text[dot + 1:]

# 2. Add FD REPORT-FILE right before WORKING-STORAGE SECTION.
if "FD  REPORT-FILE" not in text and "WORKING-STORAGE SECTION." in text:
    fd = "FD  REPORT-FILE.\n01  RPT-REC              PIC X(80).\n\n"
    text = text.replace("WORKING-STORAGE SECTION.", fd + "WORKING-STORAGE SECTION.", 1)

# 3. Add report display helper variables right before 01  COUNTY-COUNTS.
if "01  RPT-CNT-DISP" not in text and "01  COUNTY-COUNTS." in text:
    ws_vars = "01  RPT-CNT-DISP         PIC Z9.\n01  RPT-TOT-DISP         PIC Z9.\n"
    text = text.replace("01  COUNTY-COUNTS.", ws_vars + "01  COUNTY-COUNTS.", 1)

# 4. OPEN OUTPUT and CLOSE REPORT-FILE alongside COURSE-POINTS-FILE
if "OPEN OUTPUT REPORT-FILE" not in text and "OPEN OUTPUT COURSE-POINTS-FILE" in text:
    text = text.replace(
        "OPEN OUTPUT COURSE-POINTS-FILE",
        "OPEN OUTPUT COURSE-POINTS-FILE\n        OPEN OUTPUT REPORT-FILE",
        1,
    )
if "CLOSE REPORT-FILE" not in text and "CLOSE COURSE-POINTS-FILE" in text:
    text = text.replace(
        "CLOSE COURSE-POINTS-FILE",
        "CLOSE COURSE-POINTS-FILE\n        CLOSE REPORT-FILE",
        1,
    )

# 5. Call PERFORM WRITE-COUNTY-REPORT after county summary line
if "PERFORM WRITE-COUNTY-REPORT" not in text:
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if "Total counted :" in l:
            lines.insert(i + 1, "    PERFORM WRITE-COUNTY-REPORT")
            break
    text = "\n".join(lines) + "\n"

# 6. Define WRITE-COUNTY-REPORT right before second IDENTIFICATION DIVISION (first nested sub-program)
if "WRITE-COUNTY-REPORT." not in text:
    para = """
WRITE-COUNTY-REPORT.
    MOVE SPACES TO RPT-REC
    MOVE "UL CAO ADMISSIONS & POINTS REPORT" TO RPT-REC(1:33)
    WRITE RPT-REC
    MOVE SPACES TO RPT-REC
    WRITE RPT-REC
    MOVE "APPLICANTS PER COUNTY" TO RPT-REC(1:22)
    WRITE RPT-REC
    PERFORM VARYING IDX FROM 1 BY 1 UNTIL IDX > 26
        MOVE SPACES TO RPT-REC
        MOVE COUNTY-NAME(IDX) TO RPT-REC(5:15)
        MOVE COUNTY-COUNT(IDX) TO RPT-CNT-DISP
        MOVE RPT-CNT-DISP TO RPT-REC(22:2)
        WRITE RPT-REC
    END-PERFORM
    MOVE SPACES TO RPT-REC
    WRITE RPT-REC
    MOVE TOTAL-COUNTED TO RPT-TOT-DISP
    STRING "TOTAL COUNTED APPLICANTS: " DELIMITED BY SIZE
           RPT-TOT-DISP DELIMITED BY SIZE
           INTO RPT-REC
    END-STRING
    WRITE RPT-REC.
"""
    first_id = text.find("IDENTIFICATION DIVISION.")
    second_id = text.find("IDENTIFICATION DIVISION.", first_id + 1) if first_id != -1 else -1
    if second_id != -1:
        text = text[:second_id] + para + "\n" + text[second_id:]
    else:
        text = text + para

with open("CAOcalc.cbl", "w") as f:
    f.write(text)
print("Applied clean Step 7a on top of Stage 6 backup.")
