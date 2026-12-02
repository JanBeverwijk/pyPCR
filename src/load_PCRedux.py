import pyreadr
import pandas as pd

result = pyreadr.read_r('C:/Users/Jacob B/AppData/Local/R/win-library/4.6/PCRedux', 'PCRedux')

df = result[None]

print(df.head())

#

