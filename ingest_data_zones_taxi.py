

import pandas as pd
import click
from sqlalchemy import create_engine
from tqdm.auto import tqdm


prefix = 'https://github.com/DataTalksClub/nyc-tlc-data/releases/download/misc/'
url = f'{prefix}taxi_zone_lookup.csv'
url

dtype = {
    "LocationID": "Int64",
    "Borough": "string",
    "Zone": "string",
    "service_zone": "string"
}


df = pd.read_csv(
    url,
    dtype=dtype,
    engine='python',
    on_bad_lines='skip'
)


def run_ingestion():

    engine = create_engine('postgresql://root:root@localhost:5433/ny_taxi')

    df_iterator = pd.read_csv(
    url,
    dtype=dtype,
    nrows=1000000,
    iterator=True,
    chunksize=100000)

     
    first = True
    for dat_chunk in tqdm(df_iterator):
        if first:
            # df = next(df_iterator) -> this line is not nessesary
            dat_chunk.to_sql(name='zones', con=engine, if_exists='replace')
            first = False

   
        dat_chunk.to_sql(name='zones', con=engine, if_exists="append")

    
if __name__ == '__main__':
    run_ingestion()  


# In[22]:


# df = pd.read_csv(
#     url,
#     dtype=dtype,
#     parse_dates= parse_dates)


# In[24]:


#df.head()


# In[25]:


# df['tpep_pickup_datetime']


# In[26]:





# In[27]:




# In[30]:





# In[37]:


# df_iterator = pd.read_csv(
#     url,
#     dtype=dtype,
#     parse_dates= parse_dates,
#     iterator=True,
#     chunksize=100000)
# )

# engine = create_engine('postgresql://root:root@localhost:5432/ny_taxi')

# print(pd.io.sql.get_schema(df, name='yellow_taxi_data', con=engine))