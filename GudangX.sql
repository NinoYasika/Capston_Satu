-- MySQL dump 10.13  Distrib 8.0.42, for Win64 (x86_64)
--
-- Host: localhost    Database: gudang_data
-- ------------------------------------------------------
-- Server version	8.0.42

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `gudangx`
--

DROP TABLE IF EXISTS `gudangx`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `gudangx` (
  `NOMOR` int DEFAULT NULL,
  `ID` int NOT NULL AUTO_INCREMENT,
  `NAMA_BARANG` varchar(50) DEFAULT NULL,
  `CATEGORY` varchar(50) DEFAULT NULL,
  `TANGGAL_BELI` date DEFAULT NULL,
  `JUMLAH_BARANG` int DEFAULT NULL,
  `HARGA_SATUAN` int DEFAULT NULL,
  PRIMARY KEY (`ID`)
) ENGINE=InnoDB AUTO_INCREMENT=28 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `gudangx`
--

LOCK TABLES `gudangx` WRITE;
/*!40000 ALTER TABLE `gudangx` DISABLE KEYS */;
INSERT INTO `gudangx` VALUES (1,1,'yonex1','raket','2025-01-01',10,1000000),(2,2,'victor','raket','2025-02-01',10,1500000),(3,3,'lining','raket','2025-03-01',10,2000000),(4,4,'wilson','bola','2025-04-01',15,50000),(5,5,'dunlop','bola','2025-05-01',15,100000),(6,6,'pen','bola','2025-06-01',15,150000),(7,7,'adidas','sepatu','2025-07-01',20,1000000),(8,8,'nike','sepatu','2025-08-01',25,1500000),(9,9,'diadora','sepatu','2025-08-01',30,3000000),(10,10,'yonex2','raket','2025-02-02',14,1100000),(11,11,'yonex3','raket','2025-03-04',10,1200000),(12,12,'yonex4','raket','2025-04-05',15,1300000),(13,14,'yonex5','raket','2025-05-06',10,1400000),(15,15,'dunlop1','bola','2025-01-04',15,1200000),(16,16,'pen1','bola','2025-03-03',10,1200000),(17,17,'pen2','bola','2025-03-05',15,1200000),(18,18,'dunlop2','bola','2025-07-04',10,1200000),(19,19,'wilson2','bola','2025-08-04',15,1200000),(20,20,'nike1','sepatu','2025-01-04',10,1000000),(21,21,'nike2','sepatu','2025-01-04',15,1100000),(22,22,'nike3','sepatu','2025-01-04',10,1300000),(23,23,'nike4','sepatu','2025-01-04',15,1200000),(24,24,'nike5','sepatu','2025-01-04',10,1500000),(25,25,'adidas1','sepatu','2025-04-04',10,1000000),(26,26,'adidas2','sepatu','2025-04-04',15,1100000),(27,27,'adidas3','sepatu','2025-04-04',10,1300000);
/*!40000 ALTER TABLE `gudangx` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-09-03 12:11:58
