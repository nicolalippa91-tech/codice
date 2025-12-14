-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Creato il: Dic 14, 2025 alle 11:08
-- Versione del server: 10.4.32-MariaDB
-- Versione PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `marsica_bank`
--

-- --------------------------------------------------------

--
-- Struttura della tabella `audit_logs`
--

CREATE TABLE `audit_logs` (
  `id` bigint(20) NOT NULL,
  `entity_type` varchar(50) NOT NULL,
  `entity_id` varchar(128) DEFAULT NULL,
  `action` varchar(64) NOT NULL,
  `user_cf` varchar(16) DEFAULT NULL,
  `payload` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`payload`)),
  `ip` varchar(45) DEFAULT NULL,
  `user_agent` varchar(255) DEFAULT NULL,
  `created_at` datetime NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dump dei dati per la tabella `audit_logs`
--

INSERT INTO `audit_logs` (`id`, `entity_type`, `entity_id`, `action`, `user_cf`, `payload`, `ip`, `user_agent`, `created_at`) VALUES
(1, 'movimento', '2', 'CREATE_RICARICA', NULL, '{\"nConto\": \"ACCT-2DF7B5851EF3\", \"numero\": \"3397108256\", \"importo\": \"10\"}', NULL, NULL, '2025-11-26 11:21:57'),
(2, 'movimento', '3', 'CREATE_RICARICA', NULL, '{\"nConto\": \"ACCT-2DF7B5851EF3\", \"numero\": \"3519324664\", \"importo\": \"25\"}', NULL, NULL, '2025-11-26 11:23:25'),
(3, 'movimento', '6', 'CREATE_BONIFICO', NULL, '{\"nConto_sorgente\": \"ACCT-2DF7B5851EF3\", \"iban_destinatario\": \"ITFD32885BC6C341F8994AF6D77\", \"interno\": true, \"importo\": \"500\", \"commissione\": \"0.00\", \"timestamp\": \"2025-12-10T10:12:08.152463\"}', NULL, NULL, '2025-12-10 10:12:08'),
(4, 'movimento', '8', 'CREATE_BONIFICO', NULL, '{\"nConto_sorgente\": \"ACCT-2DF7B5851EF3\", \"iban_destinatario\": \"ITFD32885BC6C341F8994AF6D77\", \"interno\": true, \"importo\": \"100\", \"commissione\": \"0.00\", \"timestamp\": \"2025-12-10T10:17:58.546202\"}', NULL, NULL, '2025-12-10 10:17:58'),
(5, 'movimento', '10', 'CREATE_BONIFICO', NULL, '{\"nConto_sorgente\": \"ACCT-2DF7B5851EF3\", \"iban_destinatario\": \"ITFD32885BC6C341F8994AF6D77\", \"interno\": true, \"importo\": \"100\", \"commissione\": \"0.00\", \"timestamp\": \"2025-12-10T10:26:51.694021\"}', NULL, NULL, '2025-12-10 10:26:51'),
(6, 'movimento', '12', 'CREATE_BONIFICO', NULL, '{\"nConto_sorgente\": \"ACCT-2DF7B5851EF3\", \"iban_destinatario\": \"ITFD32885BC6C341F8994AF6D77\", \"interno\": true, \"importo\": \"30\", \"commissione\": \"0.00\", \"timestamp\": \"2025-12-10T10:28:47.910404\"}', NULL, NULL, '2025-12-10 10:28:47'),
(7, 'movimento', '14', 'CREATE_BONIFICO', NULL, '{\"nConto_sorgente\": \"ACCT-2DF7B5851EF3\", \"iban_destinatario\": \"ITFD32885BC6C341F8994AF6D77\", \"interno\": true, \"importo\": \"70\", \"commissione\": \"0.00\", \"timestamp\": \"2025-12-10T10:34:54.695410\"}', NULL, NULL, '2025-12-10 10:34:54'),
(8, 'movimento', '17', 'CREATE_BONIFICO', NULL, '{\"nConto_sorgente\": \"ACCT-248E34547A9E\", \"iban_destinatario\": \"IT98F08352513D4859B56650659\", \"interno\": true, \"importo\": \"100\", \"commissione\": \"0.00\", \"timestamp\": \"2025-12-11T20:01:16.208436\"}', NULL, NULL, '2025-12-11 20:01:16'),
(9, 'movimento', '19', 'CREATE_BONIFICO', NULL, '{\"nConto_sorgente\": \"ACCT-248E34547A9E\", \"iban_destinatario\": \"IT60X0542811101000000123456\", \"interno\": false, \"importo\": \"50\", \"commissione\": \"2.00\", \"timestamp\": \"2025-12-12T13:04:52.259527\"}', NULL, NULL, '2025-12-12 13:04:52'),
(10, 'movimento', '21', 'WEBHOOK_IN', NULL, '{\"iban_destinatario\": \"IT08C3334E52AA4C78B658DC73D\", \"iban_mittente\": \"IT11FAKE0000000000000000000\", \"importo\": \"3000.0\", \"categoria\": \"bonifico\", \"descrizione\": \"Stipendio\"}', '127.0.0.1', 'python-requests/2.32.5', '2025-12-13 12:21:42'),
(11, 'movimento', '22', 'WEBHOOK_IN', NULL, '{\"iban_destinatario\": \"IT08C3334E52AA4C78B658DC73D\", \"iban_mittente\": \"IT11FAKE0000000000000000000\", \"importo\": \"3000.0\", \"categoria\": \"bonifico\", \"descrizione\": \"Stipendio\"}', '127.0.0.1', 'python-requests/2.32.5', '2025-12-13 12:23:42'),
(12, 'movimento', '23', 'WEBHOOK_IN', NULL, '{\"iban_destinatario\": \"IT08C3334E52AA4C78B658DC73D\", \"iban_mittente\": \"IT11FAKE0000000000000000000\", \"importo\": \"3000.0\", \"categoria\": \"bonifico\", \"descrizione\": \"Stipendio\"}', '127.0.0.1', 'python-requests/2.32.5', '2025-12-13 12:24:16'),
(13, 'movimento', '24', 'WEBHOOK_IN', NULL, '{\"iban_destinatario\": \"IT08C3334E52AA4C78B658DC73D\", \"iban_mittente\": \"IT11FAKE0000000000000000000\", \"importo\": \"3000.0\", \"categoria\": \"bonifico\", \"descrizione\": \"Stipendio\"}', '127.0.0.1', 'python-requests/2.32.5', '2025-12-13 12:58:00'),
(14, 'movimento', '25', 'WEBHOOK_IN', NULL, '{\"iban_destinatario\": \"IT08C3334E52AA4C78B658DC73D\", \"iban_mittente\": \"IT11FAKE0000000000000000000\", \"importo\": \"3000.0\", \"categoria\": \"bonifico\", \"descrizione\": \"Stipendio\"}', '127.0.0.1', 'python-requests/2.32.5', '2025-12-13 13:13:47'),
(15, 'movimento', '26', 'WEBHOOK_IN', NULL, '{\"iban_destinatario\": \"IT08C3334E52AA4C78B658DC73D\", \"iban_mittente\": \"IT11FAKE0000000000000000000\", \"importo\": \"3000.0\", \"categoria\": \"bonifico\", \"descrizione\": \"Stipendio\"}', '127.0.0.1', 'python-requests/2.32.5', '2025-12-13 13:14:22'),
(16, 'movimento', '27', 'WEBHOOK_IN', NULL, '{\"iban_destinatario\": \"IT08C3334E52AA4C78B658DC73D\", \"iban_mittente\": \"IT11FAKE0000000000000000000\", \"importo\": \"3000.0\", \"categoria\": \"bonifico\", \"descrizione\": \"Stipendio\"}', '127.0.0.1', 'python-requests/2.32.5', '2025-12-13 13:15:27'),
(17, 'movimento', '28', 'CREATE_BONIFICO', NULL, '{\"nConto_sorgente\": \"ACCT-0697D004665C\", \"iban_destinatario\": \"IT2D03A2E50E954A6BBF8C81479\", \"interno\": true, \"importo\": \"1000\", \"commissione\": \"0.00\", \"timestamp\": \"2025-12-13T13:35:19.210776\"}', NULL, NULL, '2025-12-13 13:35:19'),
(18, 'movimento', '30', 'CREATE_BONIFICO', NULL, '{\"nConto_sorgente\": \"ACCT-0697D004665C\", \"iban_destinatario\": \"IT11FAKE0000000000000000000\", \"interno\": false, \"importo\": \"500\", \"commissione\": \"2.00\", \"timestamp\": \"2025-12-13T13:48:12.025313\"}', NULL, NULL, '2025-12-13 13:48:12'),
(19, 'movimento', '33', 'CREATE_BONIFICO', NULL, '{\"nConto_sorgente\": \"ACCT-248E34547A9E\", \"iban_destinatario\": \"IT60X0542811101000000123456\", \"interno\": false, \"importo\": \"148\", \"commissione\": \"2.00\", \"timestamp\": \"2025-12-13T21:28:14.820858\"}', NULL, NULL, '2025-12-13 21:28:14');

-- --------------------------------------------------------

--
-- Struttura della tabella `conti`
--

CREATE TABLE `conti` (
  `nConto` varchar(32) NOT NULL,
  `iban` varchar(34) NOT NULL,
  `cfProprietario` char(16) NOT NULL,
  `saldo` decimal(12,2) NOT NULL DEFAULT 0.00,
  `tipo` varchar(20) NOT NULL DEFAULT 'corrente',
  `dataApertura` datetime NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dump dei dati per la tabella `conti`
--

INSERT INTO `conti` (`nConto`, `iban`, `cfProprietario`, `saldo`, `tipo`, `dataApertura`) VALUES
('ACCT-0697D004665C', 'IT08C3334E52AA4C78B658DC73D', 'NERMRC95B17F205X', 1478.00, 'corrente', '2025-12-13 11:38:49'),
('ACCT-0D47C158F061', 'IT2D03A2E50E954A6BBF8C81479', 'BNCLCU90D12H501R', 1000.00, 'corrente', '2025-12-13 13:30:38'),
('ACCT-248E34547A9E', 'ITFD32885BC6C341F8994AF6D77', 'LPPNCL91B20H501S', 498.00, 'deposito', '2025-12-10 09:56:48'),
('ACCT-2DF7B5851EF3', 'ITA7CB6E806A034C6C9CF772D4F', 'RSSMRA85C41F205B', 1060.00, 'corrente', '2025-10-18 18:48:53'),
('ACCT-92990599D01B', 'IT98F08352513D4859B56650659', 'LPPNCL91B20H501S', 100.00, 'corrente', '2025-10-18 17:31:32'),
('ACCT-992609E13171', 'IT01F4D39A304B4889805099EF7', 'RSSMRA85C41F205B', 0.00, 'risparmio', '2025-10-19 10:58:07');

-- --------------------------------------------------------

--
-- Struttura della tabella `log_errori`
--

CREATE TABLE `log_errori` (
  `id` bigint(20) NOT NULL,
  `timestamp` datetime NOT NULL DEFAULT current_timestamp(),
  `tipo` varchar(50) NOT NULL,
  `messaggio` text NOT NULL,
  `dati_originali` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Struttura della tabella `movimenti`
--

CREATE TABLE `movimenti` (
  `id` bigint(20) NOT NULL,
  `nConto` varchar(32) NOT NULL,
  `data_ora` datetime NOT NULL DEFAULT current_timestamp(),
  `verso` enum('entrata','uscita') NOT NULL,
  `categoria` enum('bonifico','giroconto','prelievo','versamento','altro') NOT NULL DEFAULT 'altro',
  `descrizione` varchar(255) DEFAULT '',
  `importo` decimal(12,2) NOT NULL DEFAULT 0.00,
  `contropartita` varchar(64) DEFAULT '',
  `iban_contropartita` varchar(34) DEFAULT NULL,
  `canale` enum('SEPA','POS','ATM','INTERNAL','WEBHOOK') NOT NULL DEFAULT 'INTERNAL',
  `stato` enum('AUTORIZZATO','CONTABILIZZATO','STORNATO') NOT NULL DEFAULT 'AUTORIZZATO'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dump dei dati per la tabella `movimenti`
--

INSERT INTO `movimenti` (`id`, `nConto`, `data_ora`, `verso`, `categoria`, `descrizione`, `importo`, `contropartita`, `iban_contropartita`, `canale`, `stato`) VALUES
(1, 'ACCT-2DF7B5851EF3', '2025-10-18 19:56:44', 'entrata', 'bonifico', 'Stipendio', 2000.00, 'ESTERNO', '', 'WEBHOOK', 'CONTABILIZZATO'),
(2, 'ACCT-2DF7B5851EF3', '2025-11-26 11:21:57', 'uscita', '', 'Ricarica tim 3397108256', 10.00, '3397108256', NULL, 'POS', 'CONTABILIZZATO'),
(3, 'ACCT-2DF7B5851EF3', '2025-11-26 11:23:25', 'uscita', '', 'Ricarica Vodafone 3519324664', 25.00, '3519324664', NULL, 'POS', 'CONTABILIZZATO'),
(4, 'ACCT-2DF7B5851EF3', '2025-11-26 11:48:25', 'uscita', '', 'Ricarica wind 3397108256', 30.00, '3397108256', '', 'POS', 'CONTABILIZZATO'),
(5, 'ACCT-2DF7B5851EF3', '2025-12-08 21:40:59', 'uscita', '', 'Ricarica tim 3669501003', 50.00, '3669501003', '', 'POS', 'CONTABILIZZATO'),
(6, 'ACCT-2DF7B5851EF3', '2025-12-10 10:12:08', 'uscita', 'bonifico', 'Affitto', 500.00, 'ACCT-248E34547A9E', 'ITFD32885BC6C341F8994AF6D77', 'INTERNAL', 'CONTABILIZZATO'),
(7, 'ACCT-248E34547A9E', '2025-12-10 10:12:08', 'entrata', 'bonifico', 'Affitto', 500.00, 'ACCT-2DF7B5851EF3', 'ITA7CB6E806A034C6C9CF772D4F', 'INTERNAL', 'CONTABILIZZATO'),
(8, 'ACCT-2DF7B5851EF3', '2025-12-10 10:17:58', 'uscita', 'bonifico', 'altro', 100.00, 'ACCT-248E34547A9E', 'ITFD32885BC6C341F8994AF6D77', 'INTERNAL', 'CONTABILIZZATO'),
(9, 'ACCT-248E34547A9E', '2025-12-10 10:17:58', 'entrata', 'bonifico', 'altro', 100.00, 'ACCT-2DF7B5851EF3', 'ITA7CB6E806A034C6C9CF772D4F', 'INTERNAL', 'CONTABILIZZATO'),
(10, 'ACCT-2DF7B5851EF3', '2025-12-10 10:26:51', 'uscita', 'bonifico', 'Affitto', 100.00, 'ACCT-248E34547A9E', 'ITFD32885BC6C341F8994AF6D77', 'INTERNAL', 'CONTABILIZZATO'),
(11, 'ACCT-248E34547A9E', '2025-12-10 10:26:51', 'entrata', 'bonifico', 'Affitto', 100.00, 'ACCT-2DF7B5851EF3', 'ITA7CB6E806A034C6C9CF772D4F', 'INTERNAL', 'CONTABILIZZATO'),
(12, 'ACCT-2DF7B5851EF3', '2025-12-10 10:28:47', 'uscita', 'bonifico', 'altro', 30.00, 'ACCT-248E34547A9E', 'ITFD32885BC6C341F8994AF6D77', 'INTERNAL', 'CONTABILIZZATO'),
(13, 'ACCT-248E34547A9E', '2025-12-10 10:28:47', 'entrata', 'bonifico', 'altro', 30.00, 'ACCT-2DF7B5851EF3', 'ITA7CB6E806A034C6C9CF772D4F', 'INTERNAL', 'CONTABILIZZATO'),
(14, 'ACCT-2DF7B5851EF3', '2025-12-10 10:34:54', 'uscita', 'bonifico', 'Affitto', 70.00, 'ACCT-248E34547A9E', 'ITFD32885BC6C341F8994AF6D77', 'INTERNAL', 'CONTABILIZZATO'),
(15, 'ACCT-248E34547A9E', '2025-12-10 10:34:54', 'entrata', 'bonifico', 'Affitto', 70.00, 'ACCT-2DF7B5851EF3', 'ITA7CB6E806A034C6C9CF772D4F', 'INTERNAL', 'CONTABILIZZATO'),
(16, 'ACCT-2DF7B5851EF3', '2025-12-10 10:36:30', 'uscita', '', 'Ricarica iliad 3519324664', 25.00, '3519324664', '', 'POS', 'CONTABILIZZATO'),
(17, 'ACCT-248E34547A9E', '2025-12-11 20:01:16', 'uscita', 'bonifico', 'Trasferimento', 100.00, 'ACCT-92990599D01B', 'IT98F08352513D4859B56650659', 'INTERNAL', 'CONTABILIZZATO'),
(18, 'ACCT-92990599D01B', '2025-12-11 20:01:16', 'entrata', 'bonifico', 'Trasferimento', 100.00, 'ACCT-248E34547A9E', 'ITFD32885BC6C341F8994AF6D77', 'INTERNAL', 'CONTABILIZZATO'),
(19, 'ACCT-248E34547A9E', '2025-12-12 13:04:52', 'uscita', 'bonifico', 'altro', 50.00, 'ESTERNO', 'IT60X0542811101000000123456', 'SEPA', 'CONTABILIZZATO'),
(20, 'ACCT-248E34547A9E', '2025-12-12 13:04:52', 'uscita', 'altro', 'Commissione bonifico esterno', 2.00, 'COMMISSIONI', NULL, 'INTERNAL', 'CONTABILIZZATO'),
(27, 'ACCT-0697D004665C', '2025-12-13 13:15:27', 'entrata', 'bonifico', 'Stipendio', 3000.00, 'IT11FAKE0000000000000000000', 'IT11FAKE0000000000000000000', 'WEBHOOK', 'CONTABILIZZATO'),
(28, 'ACCT-0697D004665C', '2025-12-13 13:35:19', 'uscita', 'bonifico', 'Test', 1000.00, 'ACCT-0D47C158F061', 'IT2D03A2E50E954A6BBF8C81479', 'INTERNAL', 'CONTABILIZZATO'),
(29, 'ACCT-0D47C158F061', '2025-12-13 13:35:19', 'entrata', 'bonifico', 'Test', 1000.00, 'ACCT-0697D004665C', 'IT08C3334E52AA4C78B658DC73D', 'INTERNAL', 'CONTABILIZZATO'),
(30, 'ACCT-0697D004665C', '2025-12-13 13:48:12', 'uscita', 'bonifico', 'Test2', 500.00, 'ESTERNO', 'IT11FAKE0000000000000000000', 'SEPA', 'CONTABILIZZATO'),
(31, 'ACCT-0697D004665C', '2025-12-13 13:48:12', 'uscita', 'altro', 'Commissione bonifico esterno', 2.00, 'COMMISSIONI', NULL, 'INTERNAL', 'CONTABILIZZATO'),
(32, 'ACCT-0697D004665C', '2025-12-13 14:05:52', 'uscita', '', 'Ricarica XXX 3335678987', 20.00, '3335678987', '', 'POS', 'CONTABILIZZATO'),
(33, 'ACCT-248E34547A9E', '2025-12-13 21:28:14', 'uscita', 'bonifico', 'Test', 148.00, 'ESTERNO', 'IT60X0542811101000000123456', 'SEPA', 'CONTABILIZZATO'),
(34, 'ACCT-248E34547A9E', '2025-12-13 21:28:14', 'uscita', 'altro', 'Commissione bonifico esterno', 2.00, 'COMMISSIONI', NULL, 'INTERNAL', 'CONTABILIZZATO');

-- --------------------------------------------------------

--
-- Struttura della tabella `stati_conto`
--

CREATE TABLE `stati_conto` (
  `codice` varchar(20) NOT NULL,
  `descrizione` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dump dei dati per la tabella `stati_conto`
--

INSERT INTO `stati_conto` (`codice`, `descrizione`) VALUES
('aperto', 'Conto attivo'),
('chiuso', 'Conto chiuso definitivamente'),
('sospeso', 'Operazioni temporaneamente bloccate');

-- --------------------------------------------------------

--
-- Struttura della tabella `utenti`
--

CREATE TABLE `utenti` (
  `codiceFiscale` char(16) NOT NULL,
  `nome` varchar(50) NOT NULL,
  `cognome` varchar(50) NOT NULL,
  `email` varchar(100) NOT NULL,
  `telefono` varchar(20) DEFAULT NULL,
  `dataNascita` date DEFAULT NULL,
  `passwordHash` varchar(255) NOT NULL,
  `dataRegistrazione` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dump dei dati per la tabella `utenti`
--

INSERT INTO `utenti` (`codiceFiscale`, `nome`, `cognome`, `email`, `telefono`, `dataNascita`, `passwordHash`, `dataRegistrazione`) VALUES
('BNCLCU90D12H501R', 'Luca', 'Bianchi', 'luca.bianchi.90@gmail.com', NULL, NULL, 'scrypt:32768:8:1$BRULfKbt6WahK6Zy$07b7b8c19dc899cd942fe882110c0efeecb637dd48f18e4d96e902c68247d8693aa2d59971a03db2db1a09a0ffde9b378f88161533efbf4a07324a92762c101c', '2025-12-08 21:38:29'),
('LPPNCL91B20H501S', 'Nicola', 'Lippa', 'nicola.lippa.91@gmail.com', NULL, NULL, 'scrypt:32768:8:1$yGfU1kdUGt9cezBS$58a220c077af50006735ab81d6be32693b4fcf5e1c318d29dbf16d3518d0afb8e3ace6369b559e3af4b94d00ed3227af5ec37e22fb1a4d7180ba87467ab0df5c', '2025-10-18 17:31:04'),
('NERMRC95B17F205X', 'Marco', 'Neri', 'marco.neri.95@gmail.com', NULL, NULL, 'scrypt:32768:8:1$V8JKI7vgav5Sab8y$081e485e28a05fa6f3a38804ed2cfac1235dc6089e99e2322ca264222f787c79f8c3f14ed73870275acf396160d166fb4f439505c6d7add07bbe6ad5b1fc206b', '2025-12-13 11:03:29'),
('RSSMRA85C41F205B', 'Maria', 'Rossi', 'maria.rossi.85@gmail.com', NULL, NULL, 'scrypt:32768:8:1$zPFLQUwAcgCNfk2o$85ddab309fed746d085fbd53ad819a123b6dd707462196b54b34525055c993e2103a20fd976f8765fe5aabfd9cbc3594b3466726f0e841f7d5a3435eb501812b', '2025-10-18 18:47:41');

--
-- Indici per le tabelle scaricate
--

--
-- Indici per le tabelle `audit_logs`
--
ALTER TABLE `audit_logs`
  ADD PRIMARY KEY (`id`),
  ADD KEY `ix_audit_entity` (`entity_type`,`entity_id`),
  ADD KEY `ix_audit_user` (`user_cf`,`created_at`);

--
-- Indici per le tabelle `conti`
--
ALTER TABLE `conti`
  ADD PRIMARY KEY (`nConto`),
  ADD UNIQUE KEY `iban` (`iban`),
  ADD KEY `cfProprietario` (`cfProprietario`);

--
-- Indici per le tabelle `log_errori`
--
ALTER TABLE `log_errori`
  ADD PRIMARY KEY (`id`);

--
-- Indici per le tabelle `movimenti`
--
ALTER TABLE `movimenti`
  ADD PRIMARY KEY (`id`),
  ADD KEY `nConto` (`nConto`);

--
-- Indici per le tabelle `stati_conto`
--
ALTER TABLE `stati_conto`
  ADD PRIMARY KEY (`codice`);

--
-- Indici per le tabelle `utenti`
--
ALTER TABLE `utenti`
  ADD PRIMARY KEY (`codiceFiscale`),
  ADD UNIQUE KEY `email` (`email`);

--
-- AUTO_INCREMENT per le tabelle scaricate
--

--
-- AUTO_INCREMENT per la tabella `audit_logs`
--
ALTER TABLE `audit_logs`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=20;

--
-- AUTO_INCREMENT per la tabella `log_errori`
--
ALTER TABLE `log_errori`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT per la tabella `movimenti`
--
ALTER TABLE `movimenti`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=35;

--
-- Limiti per le tabelle scaricate
--

--
-- Limiti per la tabella `conti`
--
ALTER TABLE `conti`
  ADD CONSTRAINT `conti_ibfk_1` FOREIGN KEY (`cfProprietario`) REFERENCES `utenti` (`codiceFiscale`) ON DELETE CASCADE;

--
-- Limiti per la tabella `movimenti`
--
ALTER TABLE `movimenti`
  ADD CONSTRAINT `movimenti_ibfk_1` FOREIGN KEY (`nConto`) REFERENCES `conti` (`nConto`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
