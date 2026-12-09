# Pandas - Data Correlations

# Finding Relationships
# A great aspect of the Pandas module is the corr() method.

# The corr() method calculates the relationship between each column in your data set.

# The examples in this page uses a CSV file called: 'data_correlation.csv'.

# Example
# Show the relationship between the columns:

import pandas as pd

df = pd.read_csv('data_correlation.csv')

print(df.corr())

"""
Result:

          Duration     Pulse  Maxpulse  Calories
Duration  1.000000 -0.155408  0.009403  0.922717
Pulse    -0.155408  1.000000  0.786535  0.025121
Maxpulse  0.009403  0.786535  1.000000  0.203813
Calories  0.922717  0.025121  0.203813  1.000000

"""