# Иерархия сотрудников: среднее число подчинённых
# # яндекс
# Дана таблица employees:

# Имя колонки Тип Описание
# emp_id int Идентификатор сотрудника
# salary int Зарплата
# manager_id int Идентификатор менеджера
# Необходимо определить среднее количество прямых подчиненных у руководителей в компании.
# Руководителем считается сотрудник, который имеет хотя бы одного прямого подчиненного.

# Пример входных данных:

# emp_id salary manager_id
# 1 150000 NULL
# 2 80000 1
# 3 90000 1
# 4 50000 2
# 5 55000 2
# Ожидаемый результат:

# avg_subordinates_per_boss
# 2

# CREATE TABLE employees (
#     emp_id INTEGER PRIMARY KEY,
#     salary INTEGER,
#     manager_id INTEGER
# );
#
# INSERT INTO employees (emp_id, salary, manager_id) VALUES
# (1, 150000, NULL),
# (2, 80000, 1),
# (3, 90000, 1),
# (4, 50000, 2),
# (5, 55000, 2);
#
# WITH cte_employees AS (
#   SELECT manager_id, COUNT(*) AS count
#   FROM employees
#   WHERE manager_id IS NOT NULL
#   GROUP BY manager_id
# )
#
# SELECT AVG(count) AS avg_subordinates_per_boss
# FROM cte_employees;