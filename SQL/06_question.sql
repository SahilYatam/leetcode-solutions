
-- 1378. Replace Employee ID With The Unique Identifier

SELECT eUNI.unique_id, e.name
FROM Employees AS e
LEFT JOIN EmployeeUNI AS eUNI
    ON e.id = eUNI.id
ORDER BY eUNI.unique_id DESC;
