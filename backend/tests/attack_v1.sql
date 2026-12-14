/*  Attaquer la BD en modifiant le montant d'unz transaction */

UPDATE transactions
SET amount = 200.00
WHERE id_transaction= 'ac9f6b61-8cc8-474b-b911-71f025e8b226';