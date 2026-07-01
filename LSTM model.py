import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import pandas_datareader as data
start= '2010-01-01'
end= '2023-01-01'

df=data.DataReader('AAPL','yahoo',start,end)
df.head()