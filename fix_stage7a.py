with open("CAOcalc.cbl", "r") as f:
    content = f.read()

# Fix SELECT REPORT-FILE (remove stray REPORT IS / duplicate ORGANIZATION IS LINE SEQUENTIAL inside SELECT)
bad_select = """    SELECT REPORT-FILE ASSIGN TO "CAO-REPORT.rpt"
        ORGANIZATION IS LINE SEQUENTIAL
        REPORT IS COUNTY-REPORT.
        ORGANIZATION IS LINE SEQUENTIAL."""

good_select = """    SELECT REPORT-FILE ASSIGN TO "CAO-REPORT.rpt"
        ORGANIZATION IS LINE SEQUENTIAL."""

if bad_select in content:
    content = content.replace(bad_select, good_select, 1)

# Also fix if REPORT IS COUNTY-REPORT. appeared inside SELECT without duplicate ORGANIZATION
alt_bad = """    SELECT REPORT-FILE ASSIGN TO "CAO-REPORT.rpt"
        ORGANIZATION IS LINE SEQUENTIAL
        REPORT IS COUNTY-REPORT."""
if alt_bad in content:
    content = content.replace(alt_bad, good_select, 1)

# Ensure FD REPORT-FILE has REPORT IS COUNTY-REPORT.
bad_fd = """FD  REPORT-FILE
    REPORT IS COUNTY-REPORT."""
good_fd = """FD  REPORT-FILE
    REPORT IS COUNTY-REPORT."""
if "FD  REPORT-FILE" in content and "REPORT IS COUNTY-REPORT." not in content[content.find("FD  REPORT-FILE"):content.find("FD  REPORT-FILE")+120]:
    content = content.replace("FD  REPORT-FILE.", good_fd, 1)

with open("CAOcalc.cbl", "w") as f:
    f.write(content)
print("Fixed SELECT/FD for REPORT-FILE.")
