CREATE DATABASE pato_branco_db;
USE pato_branco_db;

CREATE TABLE bairros (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100),
    populacao INT,
    descricao TEXT
);

INSERT INTO bairros (nome, populacao, descricao) VALUES
('Centro', 12000, 'Centro da cidade com comércio e serviços.'),
('Bortot', 8000, 'Bairro residencial com escolas e praças.'),
('La Salle', 7000, 'Bairro com acesso ao centro e áreas verdes.');
