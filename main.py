import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt

db_url = 'postgresql+psycopg2://postgres:zloi1212@localhost:5432/practice'
engine = create_engine(db_url)

query = '''
    SELECT sale_date, total_amount
    FROM sales
    ORDER BY sale_date asc;
'''

df = pd.read_sql(query, engine)

df['sale_date'] = pd.to_datetime(df['sale_date'])
df.set_index('sale_date', inplace=True)

daily_sales = df['total_amount'].resample('D').sum().fillna(0)

print("--- 1. Дневная выручка (последние 5 дней) ---")
print(daily_sales.tail(5))
print("\n")



cumulative_sales = daily_sales.cumsum()

print("--- 2. Накопительная выручка (последние 5 дней) ---")
print(cumulative_sales.tail(5))
print("\n")


rolling_avg = daily_sales.rolling(window=7).mean().fillna(0)

print("--- 3. Скользящая средняя за 7 дней (последние 5 дней) ---")
print(rolling_avg.tail(5))
print("\n")


analytics_df = pd.DataFrame({
    'Дневная выручка': daily_sales,
    'Накопительная итог': cumulative_sales,
    'Тренд (7 дней)': rolling_avg
})

analytics_df = analytics_df.round(2)

print("--- Итоговая таблица Динамики (фрагмент) ---")
print(analytics_df.tail(10))



plt.figure(figsize=(12, 8))

plt.subplot(2, 1, 1)


plt.bar(analytics_df.index, analytics_df['Дневная выручка'], label='Дневная выручка')


plt.plot(analytics_df.index, analytics_df['Тренд (7 дней)'], linewidth=2, label='Тренд (7 дней)')

plt.title('Дневная выручка и тренд')
plt.xlabel('Дата')
plt.ylabel('Сумма')
plt.legend()
plt.grid(True)


plt.subplot(2, 1, 2)

plt.plot(analytics_df.index, analytics_df['Накопительная итог'], label='Накопительная выручка')


plt.fill_between(
    analytics_df.index,
    analytics_df['Накопительная итог'],
    alpha=0.3
)

plt.title('Накопительная выручка')
plt.xlabel('Дата')
plt.ylabel('Сумма')
plt.legend()
plt.grid(True)


plt.tight_layout()
plt.show()