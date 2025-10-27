import os, sys, pandas as pd
if not os.path.exists('data.csv'):
    print('ERROR: data.csv not found in container. Mount or include it in the image.', file=sys.stderr)
    sys.exit(2)
df = pd.read_csv('data.csv')
print(df.describe())