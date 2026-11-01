-- 1. Выборка: Все документы (сортировка по дате)
SELECT id, title, date_added FROM documents ORDER BY date_added DESC;

-- 2. Выборка: Все семьи
SELECT id, name FROM families ORDER BY name;

-- 3. Фильтрация (WHERE): Документы с доступом "Приватный" (предположим, access_id = 1)
SELECT id, title FROM documents WHERE access_id = 1;

-- 4. Фильтрация (WHERE + LIKE): Поиск документа по части названия
SELECT id, title FROM documents WHERE title LIKE '%Паспорт%';

-- 5. Соединение (JOIN): Полная информация о документе (с названиями семьи, категории и доступа)
SELECT 
    d.id, 
    d.title, 
    d.date_added,
    f.name AS family_name,
    c.name AS category_name,
    a.level AS access_level
FROM documents d
JOIN families f ON d.family_id = f.id
JOIN categories c ON d.category_id = c.id
JOIN accesses a ON d.access_id = a.id
ORDER BY d.id;

-- 6. Агрегатная функция (COUNT): Общее количество документов
SELECT COUNT(*) AS total_documents FROM documents;

-- 7. Агрегатная функция (COUNT): Количество приватных документов
SELECT COUNT(*) AS private_documents FROM documents WHERE access_id = 1;

-- 8. Группировка (GROUP BY): Сколько документов у каждой семьи
SELECT f.name AS family_name, COUNT(d.id) AS doc_count
FROM families f
LEFT JOIN documents d ON f.id = d.family_id
GROUP BY f.id, f.name
ORDER BY doc_count DESC;

-- 9. Группировка (GROUP BY): Сколько документов в каждой категории
SELECT c.name AS category_name, COUNT(d.id) AS doc_count
FROM categories c
LEFT JOIN documents d ON c.id = d.category_id
GROUP BY c.id, c.name
ORDER BY doc_count DESC;

-- 10. Фильтрация групп (HAVING): Семьи, у которых больше 1 документа
SELECT f.name AS family_name, COUNT(d.id) AS doc_count
FROM families f
JOIN documents d ON f.id = d.family_id
GROUP BY f.id, f.name
HAVING COUNT(d.id) > 1;