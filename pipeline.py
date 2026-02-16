import sys
# MUST RUN python3 pipeline.py 12    -> 12 is the argument passed
print("argment",sys.argv)
import pandas as pd
from pathlib import Path

month = int(sys.argv[1])

output_dir = Path("output")
output_dir.mkdir(exist_ok=True)

df = pd.DataFrame({"day": [1, 2, 3], "passenger": [4, 5, 6]})
print(df.head())

df.to_parquet(f"{output_dir}/pipeline_{month}.parquet")

print( f"Pipeline script executed successfully, month={month}" )