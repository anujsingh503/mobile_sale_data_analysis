import numpy as np 
import pandas as pd
from sqlalchemy import create_engine
import psycopg2
import warnings
warnings.filterwarnings("ignore")
import matplotlib.pyplot as plt 
import seaborn as sns
from scipy.stats import ttest_ind
import scipy.stats as stats
import time
import logging

logging.basicConfig(
    filename="Data/logs/Mobile_Sale.log",
    level=logging.DEBUG,
    format="%(asctime)s-%(levelname)s-%(message)s",
    filemode="a"
)
def data_cleaning():
	df=pd.read_excel(r'Mobile Sales Data.xlsx')
	logging.info("Read the excel file from source.")
	df.shape
	df.isnull().sum()
	df.info()
	df.describe()
	df.columns
	df.columns=df.columns.str.lower()
	df.columns=df.columns.str.replace(" ","_")
	df.columns
	df['total_sale']=df['units_sold']*df['price_per_unit']

	database_connection()

def solveResharch_question(data):
	#How do total units sold by Brand?
	unit_sold_by_brand=data.groupby('brand')['units_sold'].sum().sort_values(ascending=False)
	#Which Mobile Models generate the highest revenue?
	mm=data.groupby('mobile_model')['total_sale'].sum().sort_values(ascending=False).head(5)
	#What is the monthly and yearly sales trend?
	sc=data.groupby(['year','month'])['total_sale'].sum()
	#On which day of the week are mobile sales highest?
	dayname=data.groupby('day_name')['total_sale'].sum().round(1).sort_values(ascending=False).head()
	#Which city has the highest mobile sales?
	city=data.groupby('city')['total_sale'].sum().round(1)
	#How does average revenue per transaction vary by city?
	data.groupby('city')['total_sale'].mean().round(2).sort_values(ascending=False)
	#Which numeric variable shows the strongest correlation with total sales?
	numeric_data = data.select_dtypes(include=['int64', 'float64'])
	corr_matrix = numeric_data.corr()
	total_sale_corr = corr_matrix[['total_sale']].sort_values(by='total_sale', ascending=False)
	#Which payment method is most commonly used?
	payment=data['payment_method'].value_counts()
	#Which brands receive the highest customer ratings?
	data.groupby('brand')['customer_ratings'].sum().sort_values(ascending=False).head(1)
	#Do certain mobile models consistently receive higher ratings?
	data.groupby('mobile_model')['customer_ratings'].mean().round(2).sort_values(ascending=False)
	#Remove outliers from Total_Sale column.
	Q1 = data['total_sale'].quantile(0.25)
	Q3 = data['total_sale'].quantile(0.75)
	IQR = Q3 - Q1
	lower_limit = Q1 - 1.5 * IQR
	upper_limit = Q3 + 1.5 * IQR
	no_outliyer=data[
    	(data['total_sale'] >= lower_limit) &
    	(data['total_sale'] <= upper_limit)
	#Are repeat customer names present in the dataset?
	repeat_customers = data['customer_name'].value_counts()
	repeat_customers = repeat_customers[repeat_customers > 1]
	repeat_customers.count()
	#Is there a statistically reliable range for average total_sale in 2022 vs 2023?
	hythesis_test(data)
confidence_level = 0.95
alpha = 1 - confidence_level

def confidence_interval(data, confidence=0.95):
    	n = len(data)
   	 mean = data.mean()
    	std = data.std(ddof=1)
    
    	t_critical = stats.t.ppf((1 + confidence) / 2, df=n - 1)
    	margin_error = t_critical * (std / np.sqrt(n))
    	logging.info("Achive the confidence intrval.")
    	return mean, mean - margin_error, mean + margin_error
def hythesis_test(data):
	sales_2022 = data[data['year'] == 2022]['total_sale']
	sales_2023 = data[data['year'] == 2023]['total_sale']

	mean_2022, lower_2022, upper_2022 = confidence_interval(sales_2022)
	mean_2023, lower_2023, upper_2023 = confidence_interval(sales_2023)

	t_stat, p_value = stats.ttest_ind(sales_2022,sales_2023,equal_var=False)

	print(f"T-statistic: {t_stat:.4f}")
	print(f"P-value: {p_value:.4f}")

	alpha = 0.05

	if p_value < alpha:
    		print("Reject null hypothesis: Significant difference between 2022 and 2023 total sales.")
	else:
    		print(" Accept null hypothesis No significant difference between 2022 and 2023 total sales.")
	logging.info("Complete the hypothesis. And Accept the null hypothesis")
def database_connection():
	conn_string='postgresql://postgres:123456@localhost:5432/mobile_sale'
	conn=psycopg2.connect(
   	dbname='mobile_sale',
    	user='postgres',
    	password='123456',
    	host='localhost',
    	port='5432')
	logging.info("Create the database connection.")
	engine=create_engine(conn_string)
	cur=conn.cursor()
	logging.info("Create cursor Object.")
	table_name="mobile_data"
	df.to_sql(table_name,engine,index=False,if_exists='replace')
	print("Table Upload the sccessfully in database.")
	logging.info("Table Upload the sccessfully in database.")
	data=pd.read_sql_query("select * from mobile_data",conn)
	solveResharch_question(data)
	logging.info("Read the data sccessfully from database.")

if __name__=="__main__":
	data_cleaning()
	