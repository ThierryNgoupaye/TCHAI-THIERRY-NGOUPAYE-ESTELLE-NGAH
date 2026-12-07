
-- =========================================
-- CREATION DES TABLES
-- Projet : API de transfert d'argent
-- SGBD : PostgreSQL
-- =========================================

-- 1. TABLE USER
CREATE TABLE users (
    id_user INTEGER PRIMARY KEY AUTOINCREMENT ,
    name VARCHAR(100) NOT NULL,
    surname VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    balance DECIMAL(15,2) NOT NULL DEFAULT 0.00,
    password_hash VARCHAR(255) NOT NULL,

    CONSTRAINT check_balance
        CHECK (balance >= 0)
);


-- 2. TABLE TRANSACTIONS
CREATE TABLE transactions (
    id_transaction VARCHAR(50) PRIMARY KEY,
    amount DECIMAL(15,2) NOT NULL,
    date DATETIME NOT NULL DEFAULT CURRENT_DATE,

    CONSTRAINT check_amount
        CHECK (amount > 0)
);


-- 3. TABLE LIGNE_TRANSACTION
CREATE TABLE ligne_transaction (
    id_sender INTEGER NOT NULL,
    id_receiver INTEGER NOT NULL,
    id_transaction VARCHAR(50) NOT NULL UNIQUE,

    -- Clé étrangère vers l'expéditeur
    CONSTRAINT fk_sender
        FOREIGN KEY (id_sender)
        REFERENCES users(id_user),

    -- Clé étrangère vers le destinataire
    CONSTRAINT fk_receiver
        FOREIGN KEY (id_receiver)
        REFERENCES users(id_user),

    -- Clé étrangère vers la transaction
    CONSTRAINT fk_transaction
        FOREIGN KEY (id_transaction)
        REFERENCES transactions(id_transaction),

    -- Un utilisateur ne peut pas s'envoyer de l'argent
    CONSTRAINT check_different_users
        CHECK (id_sender <> id_receiver),

    PRIMARY KEY (id_transaction)
);


-- 4. INDEX POUR OPTIMISER LES RECHERCHES
CREATE INDEX idx_sender
ON ligne_transaction(id_sender);

CREATE INDEX idx_receiver
ON ligne_transaction(id_receiver);

CREATE INDEX idx_transaction_date
ON transactions(date);
