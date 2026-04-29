# Pandas

import pandas as pd

Sequence type: a cross between list and dict

pd.Series([1, 2, 3])

series are more efficient than lists
it also deals with None type, try:

pd.Series([1, 2, 3, None]) # None would be changed to nan

in pandas NaN is not equivalent to None.

np.nan == np.nan # is false!

use np.isnan() instead of comaprison

a = pd.Series({'Nabi': 40, 'Fufu': 48, 'Lia': 0.33}) # index of series would be dict key

Series has an index parameter and can be used to be given a list as an explicit index. it is possibel for the index to have mismatch with the data being passed to it. in which case some items may be expluded from the dict as they are not in the index and for new index entries the series would contain None.

a.iloc[2] # -> a[2]
a.loc['Nabi'] # -> a['Nabi']

numpy functions operate on Series.

n = pd.Sereis(np.random.randint(0, 1000, 100))
n.head()
len(n)
np.sum(n)

importance of using np functions for efficiency

%%timeit -n 100
#code with loop and compare with vectorisation

index of a Series need not be of the same type

.iloc can be used to insert new data.


newseries = n.append(series2) # n is unchanged.

Note: series index need to be unique so it can have duplicates.


DataFrame: it is two dimensional
we can create individual records using a Series or dictionary object and create a DF from it.

pd.DataFrame([rec1, rec2, rec3], index=[i1, i2, i3])

.loc can be used on DF and if a single record is return the type would be Series otherwise if there multiple rows with the same index a DF is returned.

.loc['index', 'col']

df['col'] # returns a series object

we can also chain: DF.loc['index']['col'] but chaining is costly as it returns a copy each time it is queried
instead: DF[:, ['col2', 'col1']]

.drop('index') # to drop a row but returns a copy and the original is intact

df2 = df.copy()


df2.drop('col2', inplace=True, axis=1)

del df2['col'] # removes col and affects df2

df2['newcol'] = None # adds newcol and broadcasts None to all the rows.

df.read_cvs(path)
df.read_cvs(path, index_col=0) # to set the first col as index

df.rename(columns={oldcolname:newcolname, oldcol2: newcol2})

applying a function for columnames:

df.rename(mapper=str.strip, axis='columns')

cols = list(df.columns)
cols = [x.lower().strip() for x in cols]
df.columns = cols


bolean masking

mask = df['colm'] > 0.7

df.where(mask) # does that don't match the condition would be set to nan
df.where(mask).dropna()

df[df['col'] > 0.7] # does the job of where and dropna.

boolean operations to combine various condictions

df[(df['col] > 0.7) & (df['col'] < 0.9)] # note the paranthesis otherwise there's an error

df['oldindex] = df.index # copies index into a new column ot preserve it
df.set_index('col_to_be_index')

df.reset_index() # makes the current index a normal colmumn and generates an integer index

df['column'].unique() # returns unique vals of the column

multi index df:

df.set_index(['col1', 'col2']) # multi index

df.loc['indval1', 'indval2'] # multi index query

df.loc[[('indval1', 'indval2'), ('indval1', 'indval3')]]

missing values

mask = df.isnull()

df.dropna()

df.fillna(0)

df.ffill
df.bfill

df.set_index('colname')
df.sort_index()

df.fillna(method='ffill')

df.replace(aval, bval) # replaces a with b
df.replace([aval, bval], [cval, dval])

df.replace(to_replace="regex_expr", value="test", regex=True)

note: stats functions ignore missing values by default

df.apply(func_to_be_applied, axis='columns')

df.str.extract(regex_expr)

explore df.str and see what functions it has


DF merge

pd.merge(df1, df2, how='outer', left_index=True, right_index=True)
pd.merge(df1, df2, how='inner', left_index=True, right_index=True)
pd.merge(df1, df2, how='left', left_index=True, right_index=True)
pd.merge(df1, df2, how='right', left_index=True, right_index=True)

pd.merge(df1, df2, how='right', on='colname')

pd.merge(df1, df2, how='right', on=['colname1', 'colname2'])

pd.concat([df1, df2, df3])
pd.concat([df1, df2, df3], keys=['dfindexname1', 'dfindexname2', 'dfindexname3'])


df.apply(func, axis='column)

read more about df.groupby()

groupby also accepts a function to do the spliting but does this on the current index of the df

read more about: Aggregation, Transformation, Filtering, Applying

read more about .agg()

Scales

converging a column to categorical data type:

df['col'].astype('category')

sometimes pandas detect that the categorical data is also ordinal.

we can define a categorical data type and pass it to astype:

mycat = pd.CategoricalDtype(categories=['D', 'D+', 'C-', 'C', 'C+', 'B-'], ordered=True)
df['col'].astype(mycat)


read more pandas' get_dummy() function for dummy variables as it is very relevant to finance and econometrics.
also df.cut() for binning

read more about: df.pivot_table
df.pivot_table(values='col1', index='col2', columns='col3', aggfunc=[np.mean, np.max], margins=True)


we can access pivot tables like any other DF.

df['col'].idxmax()

read more about stacking and unstacking

df.stack()


DATE and TIME

pandas date/time classes: Timestamp, DatetimeIndex, Period, PeriodIndex

pd.Timestamp('string of the time')
ts = pd.Timestamp(y, m, d, m, h)

ts.isoweekday()
ts.second

p1 = pd.Period('1/2016')
p2 = pd.Period('3/1/2016')

p1 + 5 # would be May

read more about PeriodIndex and DatetimeIndex

pd.to_datetime(.)

Timedelta # is not Period

it is the difference of two timestamps
we can also create Timedelta:
pd.Timedelta('12D 3H')

Offset:

check: pd.offsets.MonthEnd() OR pd.offsets.Week()

pd.date_range('1/1/2024', periods=9, freq='2W-SUN') # check docs for freq param this means bi-weekly on Sundays

df.diff() # difference of the dates on the DF itself

df.resample('M').mean() # goes from biweekly to monthly

we can do slicing on a df datatime column and it understadns the meaning of it e.g:

df['2017']
df['2018-02']
df['2018-02:']
