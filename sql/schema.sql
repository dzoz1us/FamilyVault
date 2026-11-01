-- ============================================
-- FamilyVault: структура базы данных
-- ============================================

CREATE TABLE IF NOT EXISTS families (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS accesses (
    id INTEGER PRIMARY KEY,
    level TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    family_id INTEGER NOT NULL,
    category_id INTEGER NOT NULL,
    access_id INTEGER NOT NULL,
    date_added TEXT NOT NULL,
    FOREIGN KEY (family_id) REFERENCES families(id),
    FOREIGN KEY (category_id) REFERENCES categories(id),
    FOREIGN KEY (access_id) REFERENCES accesses(id)
);