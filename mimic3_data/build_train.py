import pandas as pd
import os.path

# build
if(not os.path.isfile('mimic3_data/mimic3_train.csv')):
    df1 = pd.read_csv('mimic3_data/mimic3_train_1.csv', sep=';')
    df2 = pd.read_csv('mimic3_data/mimic3_train_2.csv', sep=';')
    pd.concat([df1,df2]).to_csv('mimic3_data/mimic3_train.csv')

# destroy
#df = pd.read_csv('mimic3_data/mimic3_train.csv', sep=';')
#idx = df.shape[0]//2
#temp = df.iloc[:idx]
#temp.to_csv('mimic3_data/mimic3_train_1.csv', sep=";", index=False)
#temp = df.iloc[idx:]
#temp.to_csv('mimic3_data/mimic3_train_2.csv', sep=";", index=False)