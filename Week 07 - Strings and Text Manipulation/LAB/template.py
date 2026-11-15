"""
RECORD CHECK  -  my version
===========================

Name : MARIAM AAMIR 
Lane : IT      (delete two)
Date : 13 November 2026

Run it:  python template.py

Work through the numbered sections in order. Each one tells you what it must do.
Delete these instructions as you replace them with your code.
"""

# ====================================================================== FUNCTIONS
# 1. Write parse_line(raw_line) that cleans and parses one raw, messy line
#    into a dict. Handle inconsistent spacing and case - that is the whole
#    point of this week.
#
#    Typical and above: also write status_of(...), shaped for your lane
#    (e.g. OVER LIMIT / WARNING / OK, or FLAGGED / OK). Give both a
#    one-line docstring.

# your function(s) go here

def parse_line(raw_line):
    """Clean one messy line and turn it into a dict with converted values."""
    # strip() removes spaces at both ends and lower() makes everything lowercase,
    # so "  Srv-01 , USED=87 " becomes "srv-01 , used=87".
    cleaned = raw_line.strip().lower()

    # split(",") cuts the line into pieces at every comma.
    # Each piece can still have spaces around it, e.g. " used=87 ".
    pieces = cleaned.split(",")

    # The first piece is the hostname (it has no "="), so I store it directly.
    record = {"hostname": pieces[0].strip()}

    # Every other piece is key=value. I split it at "=" and strip both sides,
    # so "used = 87" and "used=87" end up the same.
    for piece in pieces[1:]:
        key, value = piece.split("=")
        record[key.strip()] = value.strip()

    # Convert the numbers from text to float. If the value is something like
    # "unknown" this raises a ValueError. I don't catch it here, because this
    # function only parses. The loop below decides what to do about bad records.
    record["used"] = float(record["used"])
    record["total"] = float(record["total"])

    return record


def status_of(record):
    """Return OVER LIMIT, WARNING or OK depending on how full the server is."""
    # I compare used with total directly instead of dividing,
    # so a total of 0 can never cause a ZeroDivisionError.
    if record["used"] > record["total"]:
        return "OVER LIMIT"     # more used than the total allows
    elif record["used"] >= 0.8 * record["total"]:
        return "WARNING"        # 80% or more is full, so it is getting close
    else:
        return "OK"             # plenty of space left


# ========================================================================== INPUT
# 2. Your raw, messy records - at least 5, deliberately varied in spacing
#    and case. Match the shape to your lane:
#
#    AI / Data Science : "  Survey_2026 , rating=4 , age=23  "
#    Cyber Security    : "SRC=10.0.0.5,ATTEMPTS=12,RESULT=FAILED"
#    IT                : "  Srv-01 , used=87 , total=100  "
#
#    Excellent: save these lines to a file and load them with open() /
#    a for loop over the file, instead of writing them directly here.

# My records are written directly here (not loaded from a file).
# I changed the spacing and the case on purpose in every line.
# The last one is broken on purpose to test the error handling.
raw_records = [
    "  Srv-01 , used=87 , total=100  ",    # extra spaces at both ends and around commas
    "SRV-02,USED=50,TOTAL=100",            # all uppercase, no spaces at all
    "srv-03 , Used = 120 , Total = 100",   # spaces around "=" too, and over the limit
    "   sRv-04,used=10,total=200   ",      # mixed case with many leading spaces
    "Srv-05 ,used=79.5 , TOTAL=100",       # decimal number, just under the warning line
    "srv-06,used=unknown,total=100",       # BAD: "unknown" cannot become a number
]


# ================================================================ PROCESS + OUTPUT
# 3. Parse and report on every record.
#
#    Threshold : parse each record, print the cleaned dict.
#    Typical   : also call status_of(...) for each, print it alongside.
#    Excellent : print a one-line summary at the end - how many records,
#                how many flagged.

# Counters for the summary at the end.
flagged_count = 0   # records that were WARNING or OVER LIMIT
failed_count = 0    # records that could not be parsed

for raw_record in raw_records:
    # try/except so one bad line does not crash the whole program.
    try:
        record = parse_line(raw_record)      # clean the line and get the dict
        status = status_of(record)           # get the status for that dict
        print(record, "->", status)          # print the dict with the status next to it
        if status != "OK":                   # anything that is not OK counts as flagged
            flagged_count += 1
    except ValueError as error:
        # The broken line ends up here, gets reported, and the loop moves on.
        print("Could not parse:", raw_record.strip(), "|", error)
        failed_count += 1

# One-line summary: how many records in total, how many flagged.
print(f"Summary: {len(raw_records)} records, {flagged_count} flagged, {failed_count} failed to parse")


# ======================================================================
# 4. Before you finish:
#
#    [x] Run it against at least 5 genuinely messy raw records
#        -> I used 6 lines with different spacing and case (extra spaces,
#           UPPERCASE, mixed case, spaces around "=", and a decimal number).
#    [x] Run it with a value that will not convert to a number - write the
#        error down
#        -> "srv-06,used=unknown,total=100" gives:
#           ValueError: could not convert string to float: 'unknown'
#           It happens on the float(record["used"]) line inside parse_line.
#           The try/except in the loop catches it and the program keeps going.
#    [x] Check every function does one job, with a docstring
#        -> parse_line only cleans and converts a line.
#        -> status_of only decides the status, it never prints or parses.