-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Tempo de geração: 11-Dez-2026 às 11:45
-- Versão do servidor: 10.4.32-MariaDB
-- versão do PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Banco de dados: `turma35`
--

-- --------------------------------------------------------

--
-- Estrutura da tabela `cliente`
--

CREATE TABLE `cliente` (
  `id` int(11) NOT NULL,
  `nome` varchar(150) NOT NULL,
  `morada` varchar(200) DEFAULT NULL,
  `localidade` varchar(100) DEFAULT NULL,
  `zona` varchar(100) DEFAULT NULL,
  `contacto` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Extraindo dados da tabela `cliente`
--

INSERT INTO `cliente` (`id`, `nome`, `morada`, `localidade`, `zona`, `contacto`) VALUES
(1, 'Francisca Gouveia', 'Rua das Flores, 12', 'Porto', 'Norte', '912345601'),
(2, 'Patricia Marujo', 'Av. da Liberdade, 45', 'Lisboa', 'Centro', '912345602'),
(3, 'Fernanda Melo', 'Rua do Sol, 8', 'Coimbra', 'Centro', '912345603'),
(4, 'Diogo Ferreira', 'Travessa do Monte, 3', 'Braga', 'Norte', '912345604'),
(5, 'Ana Rita Monteiro', 'Rua de Santa Catarina, 142', 'Porto', 'Norte', '912345605'),
(6, 'Tiago Almeida', 'Av. da República, 88', 'Vila Nova de Gaia', 'Norte', '912345606'),
(7, 'Beatriz Carvalho', 'Rua da Constituição, 310', 'Porto', 'Norte', '912345607'),
(8, 'Henrique Dias', 'Rua 25 de Abril, 54', 'Braga', 'Norte', '912345608'),
(9, 'Mariana Lopes', 'Av. Marechal Gomes da Costa, 219', 'Porto', 'Norte', '912345609'),
(10, 'Rafael Teixeira', 'Rua do Comércio, 19', 'Aveiro', 'Centro', '912345610'),
(11, 'Inês Ferreira', 'Rua Visconde da Luz, 73', 'Coimbra', 'Centro', '912345611'),
(12, 'Gonçalo Pinto', 'Av. João XXI, 105', 'Lisboa', 'Centro', '912345612'),
(13, 'Sofia Martins', 'Rua do Carmo, 27', 'Leiria', 'Centro', '912345613'),
(14, 'Diogo Rodrigues', 'Av. da Liberdade, 412', 'Lisboa', 'Sul', '912345614'),
(15, 'Catarina Neves', 'Rua de Cedofeita, 65', 'Porto', 'Norte', '912345615'),
(16, 'Pedro Machado', 'Rua Dom Afonso Henriques, 120', 'Guimarães', 'Norte', '912345616'),
(17, 'Helena Marques', 'Av. Boavista, 980', 'Porto', 'Norte', '912345617'),
(18, 'Miguel Soares', 'Rua Direita, 41', 'Viseu', 'Centro', '912345618'),
(19, 'Leonor Nunes', 'Rua da Sofia, 188', 'Coimbra', 'Centro', '912345619'),
(20, 'André Santos', 'Av. Fontes Pereira de Melo, 230', 'Lisboa', 'Sul', '912345620'),
(21, 'Matilde Pereira', 'Rua de Santo António, 15', 'Funchal', 'Ilhas', '912345621'),
(22, 'João Pedro Silva', 'Rua do Infante, 62', 'Faro', 'Sul', '912345622'),
(23, 'Patrícia Gomes', 'Av. da Boavista, 410', 'Matosinhos', 'Norte', '912345623'),
(24, 'Rui Oliveira', 'Rua Mouzinho da Silveira, 91', 'Porto', 'Norte', '912345624'),
(25, 'Cláudia Ribeiro', 'Rua de São João, 34', 'Braga', 'Norte', '912345625'),
(26, 'Vasco Correia', 'Av. da Igreja, 77', 'Lisboa', 'Sul', '912345626'),
(27, 'Joana Azevedo', 'Rua de Sá da Bandeira, 255', 'Porto', 'Norte', '912345627'),
(28, 'Duarte Mendes', 'Rua Ferreira Borges, 108', 'Coimbra', 'Centro', '912345628'),
(29, 'Teresa Antunes', 'Av. de Berna, 52', 'Lisboa', 'Sul', '912345629'),
(30, 'Nuno Barros', 'Rua da Alegria, 194', 'Porto', 'Norte', '912345630'),
(31, 'Vera Cruz', 'Rua do Teatro, 29', 'Aveiro', 'Centro', '912345631'),
(33, 'Mafalda Vieira', 'Rua de Gondarém, 418', 'Porto', 'Norte', '912345633'),
(34, 'Carlos Eduardo Fonseca', 'Rua de Passos Manuel, 84', 'Porto', 'Norte', '912345634');

--
-- Índices para tabelas despejadas
--

--
-- Índices para tabela `cliente`
--
ALTER TABLE `cliente`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT de tabelas despejadas
--

--
-- AUTO_INCREMENT de tabela `cliente`
--
ALTER TABLE `cliente`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=35;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
