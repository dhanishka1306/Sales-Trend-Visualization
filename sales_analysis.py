import pandas as pd
import matplotlib.pyplot as plt

data=pd.read_csv('sales_data.csv')
print(data)
print("Total Sales:",data['Sales'].sum())
print("Average Sales:",round(data['Sales'].mean(),2))

plt.figure(figsize=(10,5))
plt.plot(data['Month'],data['Sales'],marker='o')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig('sales_trend.png')
plt.show()
