# Доход города
# # яндекс
# Дана таблица sales:

# Имя колонки Тип Описание
# city text Название города
# dt date Дата выручки
# amount int Суммы выручки
# Для каждого города нужно посчитать, как накапливалась выручка по датам, с учётом разбиения по годам.
# То есть на каждой дате показать общую сумму выручки этого города с начала соответствующего года.

# Пример входных данных:

# city dt amount
# Montreal 01-01-2025 300
# Montreal 02-01-2025 200
# Montreal 03-01-2025 250
# Montreal 01-01-2026 100
# Montreal 02-01-2026 0
# Montreal 03-01-2026 700
# Ожидаемый результат:

# city dt cumulative_revenue
# Montreal 01-01-2025 300
# Montreal 02-01-2025 500
# Montreal 03-01-2025 750
# Montreal 01-01-2026 100
# Montreal 02-01-2026 100
# Montreal 03-01-2026 800

# CREATE TABLE sales (
#     city TEXT,
#     dt DATE,
#     amount INTEGER
# );
#
# INSERT INTO sales (city, dt, amount) VALUES
# ('Montreal', '2025-01-01', 300),
# ('Montreal', '2025-01-02', 200),
# ('Montreal', '2025-01-03', 250),
# ('Montreal', '2026-01-01', 100),
# ('Montreal', '2026-01-02', 0),
# ('Montreal', '2026-01-03', 700);
#
# WITH cte_sales AS (SELECT
#     city,
#     dt,
#     SUM(amount) OVER (
#         PARTITION BY city, strftime('%Y', dt)
#         ORDER BY dt
#         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
#     ) AS cumulative_revenue
# FROM sales
# ORDER BY city, dt
# )
#
# SELECT
#     city,
#     strftime('%d-%m-%Y', dt) AS dt,
#     cumulative_revenue
# FROM cte_sales;