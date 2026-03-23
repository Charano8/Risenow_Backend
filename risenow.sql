-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Mar 23, 2026 at 10:46 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `risenow`
--

-- --------------------------------------------------------

--
-- Table structure for table `alarms`
--

CREATE TABLE `alarms` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `alarm_time` varchar(10) DEFAULT NULL,
  `period` varchar(5) DEFAULT NULL,
  `label` varchar(100) DEFAULT NULL,
  `schedule` varchar(50) DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `ringtone_name` varchar(100) DEFAULT NULL,
  `ringtone_res_id` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `alarms`
--

INSERT INTO `alarms` (`id`, `user_id`, `alarm_time`, `period`, `label`, `schedule`, `is_active`, `ringtone_name`, `ringtone_res_id`) VALUES
(5, 0, '06:30', 'every', 'Fitness', 'daily', 1, NULL, NULL),
(6, 1, '06:13', 'PM', 'to bulid myself ', 'Everyday', 1, NULL, NULL),
(7, 1, '05:14', 'AM', 'to bulid myself ', 'Everyday', 1, NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `username` varchar(100) NOT NULL,
  `email` varchar(150) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `identity` varchar(255) DEFAULT NULL,
  `identity_statement` text DEFAULT NULL,
  `streak` int(11) DEFAULT 0,
  `wake_consistency` float DEFAULT 0,
  `onboarding_complete` tinyint(1) DEFAULT 0,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `otp` varchar(6) DEFAULT NULL,
  `otp_expiry` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `username`, `email`, `password_hash`, `identity`, `identity_statement`, `streak`, `wake_consistency`, `onboarding_complete`, `created_at`, `otp`, `otp_expiry`) VALUES
(1, '', 'charandevalapalli@gmail.com', 'scrypt:32768:8:1$UOk0Fmi8opgkMlI0$ea8cd73d08697cafbd800f3ba1c2be5390ee92d838f4dcc97296336534a69ba538937382080afebc72401297f007e092b843d5caad79263ae5e39619aaa80161', NULL, NULL, 3, 85, 0, '2026-03-06 10:26:35', '083815', '2026-03-23 12:41:21'),
(2, 'vyshu', 'vyshnavinarala12@gmail.com', 'scrypt:32768:8:1$2DUFUU2HXgDjVCLs$5941133abbc75cfe23eb03dca7c42cc5d8719faa7b948a4d75ff6a30b12cc994cc0be7ac95699da7a18383ff5eb37790950089f4a723f37ee0c3c439ae549fa9', NULL, NULL, 0, 0, 0, '2026-03-06 10:42:03', '990717', '2026-03-13 14:06:03'),
(3, 'charan2', 'charan2@gmail.com', 'scrypt:32768:8:1$umS4zXvIkQkZE57z$ae7d1deede834693aa72d8811a65a63bbad88a1c3157646fb2dfe57b539f6bae7a23b3cb352aad83b9c63f1dcc147b1f2616047418a10e6b2857030a70a09355', NULL, NULL, 0, 0, 0, '2026-03-10 08:26:23', NULL, NULL),
(4, 'testuser', 'test123@gmail.com', 'scrypt:32768:8:1$FYUxmoZ2eSWlrhpC$3e78ee6fa3113dc25ea307f4486da4d601a3c03b96cd74074ef20da22d8306483616df638d534cdb587ee073547d5d551b68ab9edeacd74920be17346d873438', NULL, NULL, 5, 90, 0, '2026-03-10 08:34:01', NULL, NULL),
(5, 'Charan', 'Koushik@gmail.com', 'scrypt:32768:8:1$4G296IiPq3HNf0jx$bb89306a144a3797ac6b0412ffd044f86f1242d44f35064af3363efb4aa974e6444bd0e4c6e195c691f54541e59398a99d3b7c9c4e713cc8534c90bedad78f6b', NULL, NULL, 0, 0, 0, '2026-03-12 04:07:09', NULL, NULL),
(7, 'Jayaram', 'jayaramklv@gmail.com', 'scrypt:32768:8:1$nBmOtsjWlN8I5IqD$16d9bfc6c53269da6ae14d77d902fc82b2f505fd7ad3ca89b72b169493a2d83c21138c8e8db1e42ab4e3524aaeb12c87124ebbb013a5cc0611f4b63ca2874759', NULL, NULL, 0, 0, 0, '2026-03-12 04:08:23', NULL, NULL),
(8, 'Silly Pups ', 'sillypups7@gmail.com', 'scrypt:32768:8:1$HDlW3iEwYxYd3H5h$b16e674ecfa35059827654700771472d9e5e0046f2a32b86ff830769e83a11b490d53e3dcebc87cfab1b3f6165a4ae748a8ea5c3443f6a029dd7b266870e2b7a', NULL, NULL, 0, 0, 0, '2026-03-23 07:05:42', NULL, NULL);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `alarms`
--
ALTER TABLE `alarms`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`),
  ADD UNIQUE KEY `email` (`email`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `alarms`
--
ALTER TABLE `alarms`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
