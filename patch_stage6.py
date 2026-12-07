with open("CAOcalc.cbl", "r") as f:
    lines = f.read().splitlines()

ws_insert = [
    "01  CP-IDX             PIC 99.",
    "01  CP-RAND-FLOAT      PIC V9(6).",
    "01  CP-CALC-PTS        PIC 999.",
]

if not any("CP-CALC-PTS" in line for line in lines):
    for i, line in enumerate(lines):
        if "WORKING-STORAGE SECTION" in line.upper():
            lines[i + 1 : i + 1] = ws_insert
            break

filtered = []
in_write_block = False
for line in lines:
    stripped = line.strip()
    if stripped == "WRITE-COURSE-POINTS.":
        in_write_block = True
        continue
    if in_write_block and stripped.endswith("END-PERFORM."):
        in_write_block = False
        continue
    if not in_write_block:
        filtered.append(line)
lines = filtered

write_para = [
    "",
    "WRITE-COURSE-POINTS.",
    "    PERFORM VARYING CP-IDX FROM 1 BY 1 UNTIL CP-IDX > 10",
    "        MOVE 0 TO CP-CALC-PTS",
    '        IF GENERAL-PASS AND COURSE-CODE(CP-IDX)(1:2) = "LM"',
    '            CALL "CHECK-SPECIAL" USING LC-TABLE COURSE-CODE(CP-IDX) SPECIAL-FLAG',
    "            IF SPECIAL-PASS",
    "                COMPUTE CP-CALC-PTS = BASE-PTS + BONUS-PTS",
    "            END-IF",
    "        END-IF",
    "        COMPUTE CP-RAND-FLOAT = FUNCTION RANDOM",
    "        COMPUTE CP-RAND-NUM = FUNCTION INTEGER(CP-RAND-FLOAT * 900) + 100",
    "        MOVE CAO-NUMBER TO CP-CAO-NUMBER",
    "        MOVE COURSE-CODE(CP-IDX) TO CP-COURSE-CODE",
    "        MOVE CP-CALC-PTS TO CP-POINTS",
    "        WRITE CP-REC",
    "    END-PERFORM.",
]

inserted = False
for i, line in enumerate(lines):
    if 'DISPLAY " ".' in line and i > 175:
        lines[i + 1 : i + 1] = write_para
        inserted = True
        break

with open("CAOcalc.cbl", "w") as f:
    f.write("\n".join(lines) + "\n")

print("WS added:", any("CP-CALC-PTS" in l for l in lines), "| WRITE inserted:", inserted)
