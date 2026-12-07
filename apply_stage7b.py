with open("CAOcalc.cbl", "r") as f:
    text = f.read()

code_arr = "COURSE-CODE"

# 1. Add UL first-choice table in WORKING-STORAGE right before 01  COUNTY-COUNTS.
if "01  UL-FC-TABLE." not in text and "01  COUNTY-COUNTS." in text:
    ws_fc = """01  UL-FC-TABLE.
    02  UL-FC-MAX          PIC 99 VALUE 50.
    02  UL-FC-COUNT-TOTAL  PIC 99 VALUE 0.
    02  UL-FC-USED         PIC 99 VALUE 0.
    02  UL-FC-IDX          PIC 99.
    02  UL-FC-FOUND        PIC 9.
    02  UL-FC-ENTRY OCCURS 50 TIMES.
        03  UL-FC-CODE     PIC X(5).
        03  UL-FC-CNT      PIC 99.
01  RPT-FC-DISP          PIC Z9.
01  RPT-FC-TOT-DISP      PIC Z9.
"""
    text = text.replace("01  COUNTY-COUNTS.", ws_fc + "01  COUNTY-COUNTS.", 1)

# 2. Count UL first choice when processing each applicant (right after PERFORM COUNT-COUNTY)
if "PERFORM COUNT-UL-FIRST-CHOICE" not in text and "PERFORM COUNT-COUNTY" in text:
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if "PERFORM COUNT-COUNTY" in l:
            lines.insert(i + 1, "        PERFORM COUNT-UL-FIRST-CHOICE")
            break
    text = "\n".join(lines) + "\n"

# 3. Append UL first-choice report section at the end of WRITE-COUNTY-REPORT
if "PERFORM WRITE-UL-FIRST-CHOICES" not in text and "WRITE-COUNTY-REPORT." in text:
    idx_wcr = text.find("WRITE-COUNTY-REPORT.")
    end_wcr = text.find("WRITE RPT-REC.", idx_wcr)
    if end_wcr != -1:
        text = (
            text[:end_wcr]
            + "    WRITE RPT-REC\n    PERFORM WRITE-UL-FIRST-CHOICES."
            + text[end_wcr + len("WRITE RPT-REC."):]
        )

# 4. Add COUNT-UL-FIRST-CHOICE and WRITE-UL-FIRST-CHOICES paragraphs before second IDENTIFICATION DIVISION
if "COUNT-UL-FIRST-CHOICE." not in text:
    paras = f"""
COUNT-UL-FIRST-CHOICE.
    IF {code_arr}(1)(1:2) = "LM"
        ADD 1 TO UL-FC-COUNT-TOTAL
        MOVE 0 TO UL-FC-FOUND
        PERFORM VARYING UL-FC-IDX FROM 1 BY 1
            UNTIL UL-FC-IDX > UL-FC-USED OR UL-FC-FOUND = 1
            IF UL-FC-CODE(UL-FC-IDX) = {code_arr}(1)
                ADD 1 TO UL-FC-CNT(UL-FC-IDX)
                MOVE 1 TO UL-FC-FOUND
            END-IF
        END-PERFORM
        IF UL-FC-FOUND = 0 AND UL-FC-USED < UL-FC-MAX
            ADD 1 TO UL-FC-USED
            MOVE {code_arr}(1) TO UL-FC-CODE(UL-FC-USED)
            MOVE 1 TO UL-FC-CNT(UL-FC-USED)
        END-IF
    END-IF.

WRITE-UL-FIRST-CHOICES.
    MOVE SPACES TO RPT-REC
    WRITE RPT-REC
    MOVE "FIRST CHOICES PER UL COURSE" TO RPT-REC(1:28)
    WRITE RPT-REC
    PERFORM VARYING UL-FC-IDX FROM 1 BY 1 UNTIL UL-FC-IDX > UL-FC-USED
        MOVE SPACES TO RPT-REC
        MOVE UL-FC-CODE(UL-FC-IDX) TO RPT-REC(5:5)
        MOVE UL-FC-CNT(UL-FC-IDX) TO RPT-FC-DISP
        MOVE RPT-FC-DISP TO RPT-REC(14:2)
        WRITE RPT-REC
    END-PERFORM
    MOVE SPACES TO RPT-REC
    WRITE RPT-REC
    MOVE UL-FC-COUNT-TOTAL TO RPT-FC-TOT-DISP
    STRING "TOTAL UL FIRST CHOICES: " DELIMITED BY SIZE
           RPT-FC-TOT-DISP DELIMITED BY SIZE
           INTO RPT-REC
    END-STRING
    WRITE RPT-REC.
"""
    first_id = text.find("IDENTIFICATION DIVISION.")
    second_id = text.find("IDENTIFICATION DIVISION.", first_id + 1) if first_id != -1 else -1
    if second_id != -1:
        text = text[:second_id] + paras + "\n" + text[second_id:]
    else:
        text = text + paras

with open("CAOcalc.cbl", "w") as f:
    f.write(text)
print("Patched Step 7b successfully.")
