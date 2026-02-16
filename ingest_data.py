#!/usr/bin/env python
# coding: utf-8

# In[3]:


import pandas as pd
import click
from sqlalchemy import create_engine
from tqdm.auto import tqdm


# In[4]:


prefix = 'https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow/'
url = f'{prefix}yellow_tripdata_2021-01.csv.gz'
url


# In[21]:


dtype = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64"
}

parse_dates = [
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime"
]

# recreate a function to run the script of ingestion:

@click.command()
@click.option('--pg-user', default='root', help='PostgreSQL user')
@click.option('--pg-pass', default='root', help='PostgreSQL password')
@click.option('--pg-host', default='localhost', help='PostgreSQL host')
@click.option('--pg-port', default=5432, type=int, help='PostgreSQL port')
@click.option('--pg-db', default='ny_taxi', help='PostgreSQL database name')
@click.option('--year', default=2021, type=int, help='Year of the data')
@click.option('--month', default=1, type=int, help='Month of the data')
@click.option('--target-table', default='yellow_taxi_data', help='Target table name')
@click.option('--chunksize', default=100000, type=int, help='Chunk size for reading CSV')
# def run(pg_user, pg_pass, pg_host, pg_port, pg_db, year, month, target_table, chunksize):
def run_ingestion(pg_user, pg_pass, pg_host, pg_port, pg_db, year, month, target_table, chunksize):
    engine = create_engine('postgresql://root:root@localhost:5433/ny_taxi')

    df_iterator = pd.read_csv(
    url,
    dtype=dtype,
    parse_dates= parse_dates,
    iterator=True,
    chunksize=100000)

     
    first = True
    for dat_chunk in tqdm(df_iterator):
        if first:
            df = next(df_iterator)
            df.to_sql(name='yellow_taxi_data', con=engine, if_exists='replace')
            first = False

   
        dat_chunk.to_sql(name='yellow_taxi_data', con=engine,if_exists="append")

    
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


print(pd.io.sql.get_schema(df, name='yellow_taxi_data', con=engine))


# In[30]:





# In[37]:


# df_iterator = pd.read_csv(
#     url,
#     dtype=dtype,
#     parse_dates= parse_dates,
#     iterator=True,
#     chunksize=100000)


# In[38]:


# for dat_chunk in tqdm(df_iterator):
#     dat_chunk.to_sql(name='yellow_taxi_data', con=engine,if_exists="append")


# In[ ]:




