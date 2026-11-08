# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.

import pandas as pd

df = pd.DataFrame({"value": [87, 120, 45], "limit": [100, 100, 100]}) #numbers does noy have quote otherviseit will be text

df["percent"] = (df["value"] / df["limit"]) * 100
