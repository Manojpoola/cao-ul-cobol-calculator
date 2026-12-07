# CAO UL COBOL Calculator

A GnuCOBOL project that processes Irish Central Applications Office
(CAO) application and Leaving Certificate result records for University
of Limerick (UL) course-points processing.

The main COBOL program reads applicant and examination-result files,
matches records by CAO number, checks general and course-specific
requirements, calculates course points, and writes course-points output
and a report.

## Project objectives

-   Read CAO application records and Leaving Certificate results.
-   Match application and results records using the CAO number.
-   Evaluate general entry requirements and course-specific
    requirements.
-   Calculate course points, including the Leaving Certificate
    Mathematics bonus logic implemented in the source.
-   Generate a course-points output file and a text report.
-   Produce summary information, including applicant counts and county /
    UL first-choice statistics.

> **Note:** Results depend on the input data and the rules encoded in
> the COBOL source. This project is an educational/software project and
> should not be treated as an official CAO or University of Limerick
> admissions decision service.

## Technologies

-   **GnuCOBOL / COBOL** --- core processing logic
-   **Python** --- project stage and patch helper scripts
-   **HTML** --- accompanying CAO calculator exercise/reference page
-   **Flat files** --- application, results, course-points and report
    data

## Repository structure

  -----------------------------------------------------------------------
  File                                Description
  ----------------------------------- -----------------------------------
  `CAOcalc.cbl`                       Main COBOL calculator program

  `CAOcalc_stage2.cbl`                Stage 2 COBOL source

  `CAOcalc_stage3.cbl`                Stage 3 COBOL source

  `GENPTS.cbl`                        Separate COBOL source for
                                      points-related processing

  `caograde.cpy`                      COBOL copybook used for
                                      grade/points definitions

  `caosubj.cpy`                       COBOL subject-related copybook

  `CAOAPPS.dat`                       CAO applications input data

  `LC-Results.dat`                    Leaving Certificate results input
                                      data

  `COURSE-POINTS.dat`                 Course-points output data

  `CAO-REPORT.rpt`                    Generated report file

  `Prj-CAOcalculator.html`            Accompanying exercise/reference
                                      HTML page

  `apply_stage7a.py`,                 Stage-related helper scripts
  `apply_stage7b.py`                  

  `fix_stage7a.py`,                   Stage-related fix scripts
  `fix_stage7a_clean.py`              

  `patch_stage6.py`,                  Stage-related patch scripts
  `patch_stage7a.py`                  

  `.gitignore`                        Git ignore rules
  -----------------------------------------------------------------------

## Main program workflow

1.  Open the CAO applications and Leaving Certificate results files.
2.  Read and compare records using the CAO number.
3.  For matched applicants, evaluate general and special course
    requirements.
4.  Calculate the relevant course points.
5.  Write course-points records.
6.  Display processing totals and write the report, including the
    statistics implemented in the program.

## Requirements

-   A Windows, Linux, or macOS environment with **GnuCOBOL** installed.
-   The COBOL source files and required copybooks.
-   Input data files in the record layout expected by the program.

## Build and run

The following is a typical GnuCOBOL build command for the main source
file. Run it from the project directory after installing GnuCOBOL:

``` bash
cobc -x -free -I. -o caocalc CAOcalc.cbl
```

Run the resulting program from the same directory so it can find its
data files:

**Windows**

``` cmd
caocalc.exe
```

**Linux / macOS**

``` bash
./caocalc
```

The main program expects these files in its working directory:

-   `CAOAPPS.dat`
-   `LC-Results.dat`

It writes:

-   `COURSE-POINTS.dat`
-   `CAO-REPORT.rpt`

Use test data that follows the record layouts expected by the COBOL
program. Keep backups of any input files before running the program,
because output files may be created or replaced.

> The repository also contains staged COBOL sources and helper scripts.
> Their individual build/run procedures may differ from the main
> program; check the relevant source before executing them.

## Getting started

1.  Clone this repository:

    ``` bash
    git clone https://github.com/Manojpoola/cao-ul-cobol-calculator.git
    ```

2.  Open the project folder:

    ``` bash
    cd cao-ul-cobol-calculator
    ```

3.  Install GnuCOBOL for your operating system.

4.  Review the input record layouts and provide suitable test data.

5.  Build and run the main program using the commands above.

## Author

**Poola Manoj**

-   GitHub: [@Manojpoola](https://github.com/Manojpoola)
-   Project repository:
    [cao-ul-cobol-calculator](https://github.com/Manojpoola/cao-ul-cobol-calculator)

## Disclaimer

This repository is an independent educational project. It is not
affiliated with, endorsed by, or an official product of the Central
Applications Office or the University of Limerick. Always refer to
official sources for current admissions rules and decisions.
## Project Output

![CAO Calculator Output](output.jpeg)
