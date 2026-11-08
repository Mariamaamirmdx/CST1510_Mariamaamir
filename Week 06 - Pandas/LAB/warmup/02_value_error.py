# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.

import pandas as pd

df = pd.DataFrame({
    "label": ["R-001", "R-002", "R-003"], #label have 3 things, so value should also have 3 numbers
    "value": [87, 120, 95],
    "limit": [100, 100, 100]
})
print(df)