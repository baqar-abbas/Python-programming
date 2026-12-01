# Pandas - Cleaning Empty Cells

# Empty Cells
# Empty cells can potentially give you a wrong result when you analyze data.

# Remove Rows
# One way to deal with empty cells is to remove rows that contain empty cells.

# This is usually OK, since data sets can be very big, and removing a few rows will not have a big impact on the result.

# Example
# Return a new Data Frame with no empty cells:

import pandas as pd

df = pd.read_csv('data2.csv')

new_df = df.dropna()

print(new_df.to_string())

# Note: By default, the dropna() method returns a new DataFrame, and will not change the original.

# If you want to change the original DataFrame, use the inplace = True argument:

# Example
# Remove all rows with NULL values:

import pandas as pd

df = pd.read_csv('data3.csv')

df.dropna(inplace = True)

print(df.to_string())

# Note: Now, the dropna(inplace = True) will NOT return a new DataFrame, but it will remove all rows containing NULL values from the original DataFrame.

# Replace Empty Values
# Another way of dealing with empty cells is to insert a new value instead.

# This way you do not have to delete entire rows just because of some empty cells.

# The fillna() method allows us to replace empty cells with a value:

# Example
# Replace NULL values with the number 130:

import pandas as pd

df = pd.read_csv('data3.csv')

df.fillna(130, inplace = True)