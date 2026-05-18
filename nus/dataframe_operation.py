
import pandas as pd

# 如何找到dataframe里na的行
df[df.isna().any(axis=1)]

# 指定某一列有NA：
df[df['列名'].isna()]