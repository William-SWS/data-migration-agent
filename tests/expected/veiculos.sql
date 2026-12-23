CREATE TABLE `tmp_veiculos` (`carro_id` TEXT, `marca` TEXT, `modelo` TEXT, `ano_fab` TEXT, `placa` TEXT);
LOAD DATA LOCAL INFILE 'veiculos.csv' INTO TABLE `tmp_veiculos`
  CHARACTER SET utf8mb4
  FIELDS TERMINATED BY ';' OPTIONALLY ENCLOSED BY '"' ESCAPED BY ''
  LINES TERMINATED BY '\n'
  IGNORE 1 LINES;
INSERT INTO `Veiculo` (`NomMarca`, `NomModelo`, `AnoFabricacao`, `Placa`)
SELECT `marca`, `modelo`, `ano_fab`, `placa` FROM `tmp_veiculos`;
DROP TABLE `tmp_veiculos`;
