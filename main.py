#BondarievViacheslav 221 OFF
#імпорт необхідних бібліотек
import pandas as pd
#завантаження даних з CSV файлів
payments = pd.read_csv('payments.csv')
rates = pd.read_csv('rates.csv')
#об'єднання даних про платежі з курсами валют
rate_series = rates.set_index(['date', 'currency'])['rate_to_uah']
#додавання колонки з конвертованими сумами в UAH
merged = payments.set_index(['date', 'currency']).join(rate_series, how='left')
#скидання індексу для зручності подальшої роботи
merged = merged.reset_index()
#розрахунок суми в UAH
merged['amount_uah'] = merged['amount'] * merged['rate_to_uah']
#вибір необхідних колонок
payments = merged[['pay_id', 'date', 'amount', 'currency', 'amount_uah']]

#групування платежів за датою та підрахунок загальної суми в UAH
groupby_date = payments.groupby('date')['amount_uah'].sum().reset_index()

#виявлення відхилень за допомогою статистичного методу
mean = groupby_date['amount_uah'].mean()
std = groupby_date['amount_uah'].std()
threshold = mean + 1.5 * std

#виявлення днів з відхиленнями
outliers = groupby_date[groupby_date['amount_uah'] > threshold]
if outliers.empty:
    outliers = 'Відхилень не виявлено'

#виведення результатів
print('Платежі з конвертацією в UAH:')
print(payments)
print('Платежі за день в UAH:')
print(groupby_date)
print('Відхилення:')
print(outliers)

