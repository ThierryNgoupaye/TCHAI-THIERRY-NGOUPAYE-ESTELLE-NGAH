
-- =========================================
-- INSERTION DES DONNEES DE TEST
-- =========================================

-- 1. INSERTION DES UTILISATEURS

INSERT INTO users (
    id_user, name, surname, email, balance, password_hash
)
VALUES
(
    'USR001',
    'Thierry',
    'Ngoupaye',
    'thierry@gmail.com',
    1500.00,
    'HASH_A_REMPLACER_1'
),
(
    'USR002',
    'Estelle',
    'Ngah',
    'estelle@gmail.com',
    800.00,
    'HASH_A_REMPLACER_2'
),
(
    'USR003',
    'Jean',
    'Dupont',
    'jean@gmail.com',
    500.00,
    'HASH_A_REMPLACER_3'
);


-- 2. INSERTION DES TRANSACTIONS

INSERT INTO transactions (
    id_transaction, amount, date
)
VALUES
('TR001', 100.00, '2026-11-25'),
('TR002', 200.00, '2026-11-26'),
('TR003', 50.00, '2026-11-27'),
('TR004', 150.00, '2026-11-28');


-- 3. INSERTION DES LIGNES DE TRANSACTIONS

INSERT INTO ligne_transaction (
    id_sender, id_receiver, id_transaction
)
VALUES
-- Thierry envoie 100 à Estelle
('USR001', 'USR002', 'TR001'),

-- Estelle envoie 200 à Jean
('USR002', 'USR003', 'TR002'),

-- Jean envoie 50 à Thierry
('USR003', 'USR001', 'TR003'),

-- Thierry envoie 150 à Jean
('USR001', 'USR003', 'TR004');


-- =========================================
-- FIN DES INSERTIONS
-- =========================================
