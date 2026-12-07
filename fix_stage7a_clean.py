with open("CAOcalc.cbl", "r") as f:
    text = f.read()

# 1. Remove any REPORT SECTION block and prior Step 7a report vars/perform
import re
text = re.sub(r"(?ms)^REPORT SECTION\..*?^WORKING-STORAGE SECTION\.\n?", "WORKING-STORAGE SECTION.\n", text)
text = re.sub(r"(?m)^01\s+RPT-C-(NAME|CNT)\s+PIC.*\n", "", text)
text = re.sub(r"(?ms)^\s*INITIATE COUNTY-REPORT.*?^\s*TERMINATE COUNTY-REPORT\n?", "", text)

# 2. Ensure FD REPORT-FILE is a standard LINE SEQUENTIAL FD before WORKING-STORAGE SECTION.
if "FD  REPORT-FILE" not in text:
    fd_rep = """FD  REPORT-FILE.
01  RPT-REC              PIC X(80).

"""
    text = text.replace("WORKING-STORAGE SECTION.", fd_rep + "WORKING-STORAGE SECTION.", 1)
else:
    text = re.sub(
        r"(?ms)^FD\s+REPORT-FILE\b.*?(?=^(?:FD\s+|WORKING-STORAGE\s+SECTION\.))",
        "FD  REPORT-FILE.\n01  RPT-REC              PIC X(80).\n\n",
        text,
        flags=re.M,
    )

# 3. Add report helper fields in WORKING-STORAGE right before COUNTY-COUNTS.
if "RPT-LINE-OUT" not in text and "COUNTY-COUNTS." in text:
    helpers = """01  RPT-LINE-OUT         PIC X(80).
01  RPT-CNT-DISP         PIC Z9.
01  RPT-TOT-DISP         PIC Z9.
"""
    text = text.replace("COUNTY-COUNTS.", helpers + "COUNTY-COUNTS.", 1)

# 4. Open / Close REPORT-FILE alongside COURSE-POINTS-FILE
if "OPEN OUTPUT REPORT-FILE" not in text:
    text = text.replace(
        "OPEN OUTPUT COURSE-POINTS-FILE",
        "OPEN OUTPUT COURSE-POINTS-FILE\n        OPEN OUTPUT REPORT-FILE",
        1,
    )
if "CLOSE REPORT-FILE" not in text:
    text = text.replace(
        "CLOSE COURSE-POINTS-FILE",
        "CLOSE COURSE-POINTS-FILE\n        CLOSE REPORT-FILE",
        1,
    )

# 5. Call WRITE-COUNTY-REPORT after county summary and define it in main PROCEDURE DIVISION
if "PERFORM WRITE-COUNTY-REPORT" not in text and "Total counted :" in text:
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if "Total counted :" in l:
            lines.insert(i + 1, "    PERFORM WRITE-COUNTY-REPORT")
            break
    text = "\n".join(lines) + "\n"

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
    # Insert right before first contained sub-program (after END PROGRAM or second PROCEDURE DIVISION)
    m = re.search(r"(?m)^IDENTIFICATION DIVISION\.", text)
    # Find second IDENTIFICATION DIVISION (first contained sub-program)
    first_id = text.find("IDENTIFICATION DIVISION.")
    second_id = text.find("IDENTIFICATION DIVISION.", first_id + 1) if first_id != -1 else -1
    if second_id != -1:
        text = text[:second_id] + para + "\n" + text[second_id:]
    else:
        text = text + para

with open("CAOcalc.cbl", "w") as f:
    f.write(text)
print("Clean Step 7a applied.")
