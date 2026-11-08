"""
RECORD CHECK - my version
========================
Name  : Mariam Aamir
Lane  : AI / Data Science
Date  : 08-11-2026

Run it: python template.py

Work through the numbered sections in order.
"""

import pandas as pd

# ============================================================= LOAD
# 1. Read your data file with pd.read_csv().
#    Make your own CSV with a header row plus at least 5 data rows.

df = pd.read_csv("survey_results.csv")


# ============================================================= PROCESS
# 2. Add a "percent" column: (value / limit) * 100.
#
#    Typical and above: also add a "status" column using .apply()
#    with a lambda - "OVER LIMIT", "WARNING", otherwise "OK".

df["percent"] = (df["rows_loaded"] / df["rows_expected"]) * 100

df["status"] = df["percent"].apply(
    lambda x: "OVER LIMIT" if x >= 100
    else "WARNING" if x >= 90
    else "OK"
)


# ============================================================= OUTPUT
# 3. Print the DataFrame.
#
#    Threshold : print it as-is, with the percent column.
#    Typical   : also filter to show only the rows that are not "OK",
#                using a boolean condition in [] - not a loop.
#    Excellent : also group by status and save the full DataFrame.

print(df)

print("\nRows that are not OK:")
print(df[df["status"] != "OK"])


# =============================================================
# 4. Before you finish:
#    [x] Run it and check the percent/status columns by hand.
#    [x] Check you used & (not "and") if combining conditions.
#    [x] Check every column your code refers to actually exists.