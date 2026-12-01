-- MySQL dump 10.13  Distrib 8.0.46, for Linux (x86_64)
--
-- Host: localhost    Database: drms_db
-- ------------------------------------------------------
-- Server version	8.0.46-0ubuntu0.24.04.3

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `alembic_version`
--

DROP TABLE IF EXISTS `alembic_version`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `alembic_version` (
  `version_num` varchar(32) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`version_num`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `alembic_version`
--

LOCK TABLES `alembic_version` WRITE;
/*!40000 ALTER TABLE `alembic_version` DISABLE KEYS */;
INSERT INTO `alembic_version` VALUES ('104f93ba91fb');
/*!40000 ALTER TABLE `alembic_version` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `contract_types`
--

DROP TABLE IF EXISTS `contract_types`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `contract_types` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` varchar(500) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `sort_order` int DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `contract_types`
--

LOCK TABLES `contract_types` WRITE;
/*!40000 ALTER TABLE `contract_types` DISABLE KEYS */;
INSERT INTO `contract_types` VALUES ('1cfb669b-e56f-4cc9-9329-c596b56f366d','Freelance',NULL,1,5,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('5af8630a-a514-46ad-84ce-939c7b1d7d67','Temporary',NULL,1,2,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('9281e9a3-5c26-4565-b992-cd00c697493b','Permanent',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('96001b56-f91a-41c8-9499-68cf8c6b57db','Fixed-term',NULL,1,1,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('b652ce18-1c9a-4df8-a839-34b2e2a50622','Casual',NULL,1,3,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('fac33d3a-7f7e-4902-9709-ff294e2bcf68','Internship',NULL,1,4,'2026-08-10 09:53:23','2026-08-10 09:53:23');
/*!40000 ALTER TABLE `contract_types` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `countries`
--

DROP TABLE IF EXISTS `countries`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `countries` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `iso_code_2` varchar(2) COLLATE utf8mb4_unicode_ci NOT NULL,
  `iso_code_3` varchar(3) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `phone_code` varchar(10) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `sort_order` int DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `countries`
--

LOCK TABLES `countries` WRITE;
/*!40000 ALTER TABLE `countries` DISABLE KEYS */;
INSERT INTO `countries` VALUES ('01557ba3-f810-4d9c-8779-658a2baf926c','Slovakia','SK','SVK','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('0226073d-cc66-40d0-8549-b37240983793','Faroe Islands','FO','FRO','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('02809e47-bb31-4714-9769-33bffd7af0fe','New Zealand','NZ','NZL','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('02b8529e-8df6-45f0-8b13-8ff6b2a3dd92','Saint Lucia','LC','LCA','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('03b62818-a3bd-4034-bdaa-d96ca49814d1','Holy See (Vatican City State)','VA','VAT','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('03f4e197-bdab-4531-9b39-93b679228ebd','Myanmar','MM','MMR','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('0487f461-7f12-4695-96db-f9946dfd2f16','Saudi Arabia','SA','SAU','+966',1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('0528fc17-e6a1-4d66-be02-e4e1da63c1b3','Russian Federation','RU','RUS','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('071613d1-a265-4402-8a01-1fbf5ba356ac','Tokelau','TK','TKL','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('0901ce6e-cf0e-4c89-997e-86154ecec3ac','Wallis and Futuna','WF','WLF','',1,0,'2026-08-21 07:42:21','2026-08-21 07:42:21'),('0a9c0002-3874-406e-b241-78f2b07daada','Liechtenstein','LI','LIE','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('0b24611a-e608-4f87-befe-9359c014728f','Guatemala','GT','GTM','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('0be41931-538f-4f64-a631-05290940ab7a','Cambodia','KH','KHM','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('0be58c50-c360-4979-b3ce-29bc816f7dfb','Mauritania','MR','MRT','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('0cd2c7ac-f2e9-447f-bfa0-eacc52bc4634','Virgin Islands, British','VG','VGB','',1,0,'2026-08-21 07:42:21','2026-08-21 07:42:21'),('0d2f2689-59fd-433f-9971-9c84cf8e923c','Chad','TD','TCD','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('0d4f9563-88c9-466d-a9bc-498f694e24d5','Taiwan, Province of China','TW','TWN','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('0f579369-3e83-45f4-bd34-bb85dda59ca9','Thailand','TH','THA','+66',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('1062ab68-ad30-44b2-83a6-1af12061d0e9','Germany','DE','DEU','+49',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('10921e49-3c5e-4b4f-82c0-1b47acd148b9','Norfolk Island','NF','NFK','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('11002c5a-9aa5-418a-a266-9463d8feb612','Romania','RO','ROU','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('113589cd-5c19-465b-9bc7-1d637c818c37','Bulgaria','BG','BGR','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('113bdc15-c0e9-4400-a382-5d3b5236f8de','Cabo Verde','CV','CPV','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('11a42d22-6829-4078-920b-a03c6636a01d','Lesotho','LS','LSO','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('12f2f085-f5bf-4230-87d9-a00e0ca692a0','Bolivia, Plurinational State of','BO','BOL','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('1341d6a7-88dc-4198-8274-a859825afaf5','Sri Lanka','LK','LKA','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('13722f96-1fd2-4ba4-adbf-d6d88c9124d4','Suriname','SR','SUR','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('1395c9d1-6e2a-457b-8a68-c11e502047ad','Benin','BJ','BEN','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('14db3725-a75b-4a20-b940-95a2affcc7a5','South Africa','ZA','ZAF','+27',1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('1525acb5-213a-45ff-97b1-bc249d885836','Nicaragua','NI','NIC','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('153dc4e5-8b1d-4be7-bc2b-b0c09452c4a8','Guinea','GN','GIN','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('19beb407-d617-4e02-94ca-b7497b5067e1','Andorra','AD','AND','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('1a59762a-620c-4655-88e3-b9f4dc355b9f','Côte d\'Ivoire','CI','CIV','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('1aa95898-73e2-46be-9a09-1448c5cc27ad','Bhutan','BT','BTN','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('1c1aa0a1-d32c-484d-8761-2f0d367b26c5','Madagascar','MG','MDG','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('1f2751d8-14d2-4ede-9606-94ebaf6e30a0','Cayman Islands','KY','CYM','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('20affd92-a437-47ad-9470-d66ebeaa6fcb','Tanzania','TZ','TZA','+255',1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('21082415-59d9-4a30-984e-a88d27d49e14','Chile','CL','CHL','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('213ab05d-f102-4f42-95b0-9e86fba79ce8','Kenya','KE','KEN','+254',1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('2171b81a-2779-4d9a-bf21-994b7b56fc01','Greenland','GL','GRL','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('21859edf-427b-4022-8e95-f49bec38db8a','Bosnia and Herzegovina','BA','BIH','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('24b5448d-39fe-404c-bedd-eb08ef305986','Equatorial Guinea','GQ','GNQ','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('24bc5914-51f5-4ed6-8129-4accaa815fa8','Zimbabwe','ZW','ZWE','',1,0,'2026-08-21 07:42:21','2026-08-21 07:42:21'),('24f8a7bd-3517-4697-8443-b5c7dbe7dc12','South Sudan','SS','SSD','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('25533d41-14e1-4bb2-9f4b-2fa0e96eb74c','Paraguay','PY','PRY','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('25c2afe9-acc2-41c9-bd35-7822799cf0b4','Western Sahara','EH','ESH','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('25c998cd-7c00-475d-ae24-8d9d67e9f556','Comoros','KM','COM','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('27b98e63-c423-4842-94ba-2c387ad00daf','Latvia','LV','LVA','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('27c06848-d595-42d8-9a15-1c60e8a3d35c','New Caledonia','NC','NCL','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('27e17885-89fc-4762-adca-f7f9ba7bcd97','Australia','AU','AUS','+61',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('2be43efb-3205-4052-aa07-96eaaeb670a9','Burkina Faso','BF','BFA','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('2eb9fa66-d774-48f5-ae98-7577da8624e1','Guam','GU','GUM','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('2f5a118e-dd34-4946-aec8-d55ec43a8292','Trinidad and Tobago','TT','TTO','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('2f9bf7f6-c9ed-4182-8100-3a9e4db7c57e','Gibraltar','GI','GIB','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('31c90ec9-bacd-49b9-9345-3922b587c7f3','Switzerland','CH','CHE','+41',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('320de77d-d0f8-4406-8e06-132d600f5145','Malaysia','MY','MYS','+60',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('3293bfd1-15c6-4d96-b8db-af108c044ec1','Heard Island and McDonald Islands','HM','HMD','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('3727fec5-16da-41e7-a03c-8e18f602ef4b','Iraq','IQ','IRQ','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('3762dad7-16ed-43da-95f0-4cf1643d411a','Micronesia, Federated States of','FM','FSM','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('3880ff31-e934-4fad-b80e-23ed18887b86','Guinea-Bissau','GW','GNB','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('39bbdc67-f6e5-4bed-8a13-bb54d989f1ac','Mali','ML','MLI','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('3b3a2ae0-edbe-4247-ab74-b0966517db55','Estonia','EE','EST','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('3b6e7dd8-2521-403f-bd2f-c3e819a2d027','Papua New Guinea','PG','PNG','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('3c32d240-8c27-41b6-8620-16a54835513a','Serbia','RS','SRB','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('3cd9f0b8-af18-401a-b0d0-67455d51a176','El Salvador','SV','SLV','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('3e0fee8b-c8c3-43cb-9c6d-0b55d4c056d8','United Kingdom','GB','GBR','+44',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('412c2163-68b8-47ed-8731-efec88c0b482','Armenia','AM','ARM','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('4208bae9-900d-4ea4-ba89-dbf9b20e2898','Congo, The Democratic Republic of the','CD','COD','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('428fa69e-95a6-40f7-8544-3d104e5e5ecc','Bangladesh','BD','BGD','+880',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('433cfc73-a15c-4202-aa55-b814eab38ffe','Canada','CA','CAN','+1',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('434a09be-483e-4de3-95ec-05c89873bc46','Solomon Islands','SB','SLB','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('43e29746-4d56-4e6d-8104-7c4f35caa427','Nigeria','NG','NGA','+234',1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('44855caf-f877-4c1a-85b5-dd8536b24725','Finland','FI','FIN','+358',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('448babf7-89e9-47f6-afee-07736590730d','Turks and Caicos Islands','TC','TCA','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('45247cdf-72f2-4651-a1df-ca47c83366da','Lao People\'s Democratic Republic','LA','LAO','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('463bcc0c-5e8e-4d0c-8d83-5e4f54566778','Panama','PA','PAN','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('46c42d44-90c0-4244-a21f-256e7318d2bb','Morocco','MA','MAR','+212',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('47675082-d0a6-4985-96d0-9af412eb3761','Mongolia','MN','MNG','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('481b4226-8bd2-4b15-8487-115576cbcb7b','Saint Kitts and Nevis','KN','KNA','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('486f68d3-67c1-4131-a945-a033e151e2b7','Eswatini','SZ','SWZ','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('49b22767-1121-4c3e-b88e-a8dcf254ce9f','Denmark','DK','DNK','+45',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('49e75f9a-8bab-4a29-a3b1-88c5a52afe43','French Polynesia','PF','PYF','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('4c0afae0-2b97-4d74-9833-541df3ceb7c1','Cuba','CU','CUB','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('4c15e00e-e2d6-434a-91f7-069bdc40b099','Iran, Islamic Republic of','IR','IRN','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('4cb5cca5-e17c-481e-835c-1984eabb3a56','Maldives','MV','MDV','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('4e226986-3912-4bfe-9702-ee84b463dc2b','Malawi','MW','MWI','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('4fa6d165-cbbd-4bb6-bc16-24335b728abf','Grenada','GD','GRD','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('511bcb92-e754-45b4-9ada-47df2f9376ca','Ireland','IE','IRL','+353',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('51ba2148-b49f-4acb-9eab-5442ffe8bb85','Slovenia','SI','SVN','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('52bf4ecb-4416-4b0f-a140-d45d452b8118','India','IN','IND','+91',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('52e22616-8bcd-4d43-b1e6-0ae763844c86','Seychelles','SC','SYC','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('541d2593-f37d-4719-9e52-deceae27fe61','Bermuda','BM','BMU','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('5525852b-f7e2-4717-b2f0-7c59ae4cdfc2','Guyana','GY','GUY','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('57009550-8913-4813-90bd-046837bb8d77','Cyprus','CY','CYP','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('57c18844-1315-43fa-9273-9c9ff983ebc0','Angola','AO','AGO','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('583a333a-2587-44d9-99aa-0ecd72637699','Iceland','IS','ISL','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('593a742e-2932-494b-a0ac-7c92b3f157dc','Brunei Darussalam','BN','BRN','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('5a55e2c2-75cd-488b-941b-4c1417b1df25','Belgium','BE','BEL','+32',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('5a7d7f73-84b4-4faa-9b68-96317fd64dfa','Saint Vincent and the Grenadines','VC','VCT','',1,0,'2026-08-21 07:42:21','2026-08-21 07:42:21'),('5aa639eb-0f1f-4ae6-902a-7e41d2f0531d','Ghana','GH','GHA','+233',1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('5abb9427-f67e-4c5b-9219-4360c21ca4ee','Kazakhstan','KZ','KAZ','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('5c72b88b-f96d-48a8-817c-1ddddcb3c4a8','Ukraine','UA','UKR','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('5c950a21-811b-44b3-858a-0540e8bf92aa','Eritrea','ER','ERI','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('5ca3f85e-7fa1-49d3-982b-2f75afe50c6a','United States Minor Outlying Islands','UM','UMI','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('5ef52257-679d-46c6-b7a9-22ee9124feea','Falkland Islands (Malvinas)','FK','FLK','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('5fb11bcb-ff57-4f3a-949d-c872070ef7bf','Moldova, Republic of','MD','MDA','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('60f93196-d8f1-43ff-8069-6db7227ce52a','Åland Islands','AX','ALA','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('619704e1-7aa4-4336-968e-9a2c7d3b94d8','Jordan','JO','JOR','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('629f5cb2-3da3-4415-b2e1-1b760a45b1ce','Curaçao','CW','CUW','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('62ee1f52-768a-4306-a2fe-a1a7088119da','Montenegro','ME','MNE','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('6384b925-91a3-4a5a-ac2d-b62e9911f489','Réunion','RE','REU','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('638cbde0-ed40-4441-a99f-3fe61327df35','Jersey','JE','JEY','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('64c8c183-8921-46c2-b2f3-9a02be05dcbc','Czechia','CZ','CZE','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('6664da6f-3d0a-4939-a6a6-fc70e88e586e','United Arab Emirates','AE','ARE','+971',1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('68f2566f-d94c-4d20-988f-6c3af62af449','Luxembourg','LU','LUX','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('6925ab4c-acb5-4823-b185-fbeedba5fca1','Lebanon','LB','LBN','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('6958771d-cd4c-40db-8d4b-30d48489dc6c','American Samoa','AS','ASM','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('6a00c234-8c81-4177-b658-7fc64980b4f4','Indonesia','ID','IDN','+62',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('6c37800f-7e7a-4284-9593-d4b4b01fc8c2','South Korea','KR','KOR','+82',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('6c78f3c7-f3e5-4347-8d55-18db3f790f85','Puerto Rico','PR','PRI','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('6d97de87-15c2-4b5d-a98d-542af5d550aa','Central African Republic','CF','CAF','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('6f5db972-c7ee-4f70-8165-a66bac85c3b0','Costa Rica','CR','CRI','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('706bc25e-1cf0-488f-91ce-2d5e82b4280e','Congo','CG','COG','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('7199581f-925b-490d-a7af-a9d44b6ca87d','Aruba','AW','ABW','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('73da5422-beab-4bc3-9e5c-52e890a57cf2','Monaco','MC','MCO','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('744094b1-7a40-447f-8984-6576c61eac19','Tunisia','TN','TUN','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('746c894a-bdbf-40a0-b6cf-62b9d11998c1','Burundi','BI','BDI','+257',1,0,'2026-08-21 07:40:28','2026-08-21 07:40:28'),('753c623e-c9d9-4b0f-ae50-df41f075ab35','Uruguay','UY','URY','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('76dbe1e8-595b-487e-9a77-77865fbfc6a6','Somalia','SO','SOM','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('7825ff09-a7e1-4c47-a5d0-0876073293a0','Haiti','HT','HTI','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('79f3dca7-9e70-48d0-852b-d05ec51613b5','Oman','OM','OMN','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('7a7bd3a8-7719-4073-ab85-3497538f5423','Azerbaijan','AZ','AZE','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('7d4944e5-b57e-4a83-a6a7-4862f7021626','Philippines','PH','PHL','+63',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('7f580802-62a5-499f-a74c-89f6a2cd1d28','Antarctica','AQ','ATA','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('828e41c9-4214-4757-ad27-7d11be1780e6','Cocos (Keeling) Islands','CC','CCK','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('83c11591-5eee-4b51-9bee-958bf2113e88','Mauritius','MU','MUS','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('849d4f02-37eb-48cb-863f-af6d1821dce7','Malta','MT','MLT','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('84e70a3e-b91c-4910-b262-599af1beec96','Qatar','QA','QAT','+974',1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('8545c6a4-c2dd-4546-b4d1-b500ce837317','Tuvalu','TV','TUV','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('856378cd-50e6-48b8-93f8-1e58de4c98ad','Honduras','HN','HND','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('861fde86-7647-4da5-bb2d-7b6d865980db','Macao','MO','MAC','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('864a15fc-2ecf-4c8a-bc2e-c07b3da446d2','Turkmenistan','TM','TKM','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('86f64e0e-950f-4446-938e-beae46deeb9f','Sint Maarten (Dutch part)','SX','SXM','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('87b15bf2-88c3-46fe-9ba5-7c18f1c4f2ad','Virgin Islands, U.S.','VI','VIR','',1,0,'2026-08-21 07:42:21','2026-08-21 07:42:21'),('8923e329-f096-427b-a369-6063a3831dce','Saint Martin (French part)','MF','MAF','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('89389086-c942-4db7-bbd1-085b4cf4ef0e','France','FR','FRA','+33',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('8946312d-7c61-442c-8dbd-63e7e146b756','Zambia','ZM','ZMB','',1,0,'2026-08-21 07:42:21','2026-08-21 07:42:21'),('8a9051fe-4e8a-4186-b888-893d299f2307','Sweden','SE','SWE','+46',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('8b730904-480a-4eb3-9fa0-441a79205486','Saint Pierre and Miquelon','PM','SPM','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('8bdbea6d-598f-4c3b-81e0-0d5c585d4781','Timor-Leste','TL','TLS','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('8f34ee80-2caa-4079-8628-4e671204ccbf','Singapore','SG','SGP','+65',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('905b9a4d-d58a-461f-a9c8-d53af6d38b79','Egypt','EG','EGY','+20',1,0,'2026-08-21 07:40:28','2026-08-21 07:40:28'),('92c74c0c-1ada-4fa7-935a-1c6c6120813b','Botswana','BW','BWA','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('9366dd66-0946-485b-bafa-6c0fe733d2e2','Senegal','SN','SEN','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('95420bfe-1faa-47d7-be7e-fb5607ae5ed3','Syrian Arab Republic','SY','SYR','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('97063f85-2eff-442e-826a-a056ccb39493','Gambia','GM','GMB','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('9b4f37e0-44cb-40a1-8945-3424d49572d3','Jamaica','JM','JAM','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('9d1d9420-71de-4a56-b36b-a84e1b414849','Kuwait','KW','KWT','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('9df1301c-aa2e-42de-aebb-ae4912455a54','Türkiye','TR','TUR','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('9ec66b94-17da-4e83-8ddd-6f19242cb162','Bahamas','BS','BHS','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('9fc9a936-0418-4def-93aa-c6c2c394bba4','Ethiopia','ET','ETH','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('a094d288-86e0-479d-871d-46a067176dc6','Namibia','NA','NAM','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('a1ce989d-74a4-4900-97ad-69d4d4b7c593','Albania','AL','ALB','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('a207e688-8328-4ffd-b2e9-544203958d0b','French Southern Territories','TF','ATF','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('a26f19ec-c85c-4db3-b827-29a56a65c833','Nauru','NR','NRU','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('a4e0e9c6-f125-44d1-a5ac-9a83b764cbd5','Bouvet Island','BV','BVT','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('a8d2681b-04a3-40e6-8571-6e800f98dfc7','San Marino','SM','SMR','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('aa8a2730-9e89-46db-b0f7-22b8a967ada7','Pakistan','PK','PAK','+92',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('ab218aeb-aedc-4b2f-bd19-c98f0ac3d085','Svalbard and Jan Mayen','SJ','SJM','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('ab4290b3-e621-46f4-9dff-dcc899cdaff9','United States','US','USA','+1',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('ab75ed01-84f1-435e-a069-0cab15bae2d5','Bahrain','BH','BHR','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('abf0f877-b24a-4bea-8f11-e36b1c00477f','Samoa','WS','WSM','',1,0,'2026-08-21 07:42:21','2026-08-21 07:42:21'),('ac27a27b-d26c-412a-b569-21a44d648b1c','Fiji','FJ','FJI','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('ac296b60-ec02-4ea3-b9dc-66e008ea94dc','Kyrgyzstan','KG','KGZ','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('ad0202ae-7810-4814-b803-a4f2223c3ddd','Barbados','BB','BRB','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('ad5913af-70f8-4aa4-a4db-4992eefbf62a','Palau','PW','PLW','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('ae9b0d6d-4a5f-4133-aeb6-ea673351436e','Georgia','GE','GEO','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('aee5de8a-4adc-46cd-84bc-2e50c65a2e16','Mozambique','MZ','MOZ','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('af5aa916-8808-476c-b90c-4b72e063799c','Venezuela, Bolivarian Republic of','VE','VEN','',1,0,'2026-08-21 07:42:21','2026-08-21 07:42:21'),('b012e174-b197-4a27-910b-8732debd4c45','Portugal','PT','PRT','+351',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('b0c8f09b-ff59-4c91-ab76-82208f3ff8b1','Pitcairn','PN','PCN','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('b1319313-e658-48bc-80ac-0666245ab786','Tonga','TO','TON','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('b3c69982-a217-4e9e-96cc-f333d2650a9d','Uganda','UG','UGA','+256',1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('b4db8d43-1777-4831-b37a-4f53b47c6076','Japan','JP','JPN','+81',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('b5f0677c-0f10-4150-afe7-d00aead3b565','Liberia','LR','LBR','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('b68ca349-783d-4bb1-abd7-a8d7a1929616','Greece','GR','GRC','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('b7367a23-90d3-4b7d-b7c0-aa8f8960304a','Sierra Leone','SL','SLE','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('b8161eac-e80c-4e27-bd71-f0709315b068','Peru','PE','PER','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('b8b23538-d37c-4e76-ab91-db251166b184','Norway','NO','NOR','+47',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('b9af7f97-bb28-477d-afe6-6db670e1e8c1','Anguilla','AI','AIA','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('b9c2182e-a6d4-42f7-bfd9-c9fb1a0cfedc','Cook Islands','CK','COK','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('ba250813-ec6e-4df5-a332-88449ab3d091','Kiribati','KI','KIR','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('be470026-6502-4779-99a2-7688f6779f0a','Mexico','MX','MEX','+52',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('bf6afc21-0d18-4d5e-b48c-810dc8068f5f','Montserrat','MS','MSR','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('c0a4a95a-6aed-4265-ab2d-59923fc7ac49','Mayotte','YT','MYT','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('c2bbd602-0d49-4856-820e-9b82306e5633','Vietnam','VN','VNM','+84',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('c45cfb30-af79-42ff-9a56-df40f716a429','Israel','IL','ISR','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('c4aafbae-88d7-4cb3-a083-8b825d9b048e','Vanuatu','VU','VUT','',1,0,'2026-08-21 07:42:21','2026-08-21 07:42:21'),('c4ca8caf-cc92-4326-9530-b32e5edb09d3','Palestine, State of','PS','PSE','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('c4ee4203-e2fd-4f38-9d45-a38844083f40','Argentina','AR','ARG','+54',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('c53fd175-bbcb-4e0b-8f9b-a1c43d540ed0','Northern Mariana Islands','MP','MNP','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('c6932c62-6e57-4b52-8e67-6e1e7b4e84c5','Marshall Islands','MH','MHL','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('c7b98ea0-ce49-4c48-bfb9-bc576f8f53ca','Libya','LY','LBY','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('c871d06e-45d3-48be-b317-cb7368360b7e','Algeria','DZ','DZA','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('c8de7411-a694-4280-8925-e9993cf0db7e','British Indian Ocean Territory','IO','IOT','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('c8e23d49-94e4-46b5-9df8-73ccd5f3a451','Dominican Republic','DO','DOM','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('ca357a6b-3135-4c51-b232-939b7219a222','Poland','PL','POL','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('cacc143e-b502-4bf3-82ec-5ec122cce423','Korea, Democratic People\'s Republic of','KP','PRK','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('cc266343-4354-4955-8878-7aca0d6ac874','Dominica','DM','DMA','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('cc2ff86e-400f-4e75-8107-fe7ecfc643a5','Nepal','NP','NPL','+977',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('cd6f45e5-47e6-4338-8cd5-85b8a12b927e','Afghanistan','AF','AFG','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('ce875bd0-5585-4744-bf88-c48e791e3570','North Macedonia','MK','MKD','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('cf1434d4-5536-43ac-abca-2140232a68a9','Sudan','SD','SDN','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('d740749b-7d72-4604-bd25-449eeea41648','Hong Kong','HK','HKG','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('d7c11285-6d13-4b59-a5eb-9b0da773457e','Antigua and Barbuda','AG','ATG','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('d9c07f39-8db5-4a67-899f-44aa1a864ee0','Italy','IT','ITA','+39',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('d9d802c0-6f0e-4533-9e84-5bf9e7e6f551','Sao Tome and Principe','ST','STP','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('dacfd902-1d03-4a8a-b0dd-cb4c77a45a9c','Austria','AT','AUT','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('dc92f46b-bda6-40f6-b634-bf91b1834e63','Niue','NU','NIU','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('df3b5fcf-b305-4e88-9cec-6e996dbf40f5','Bonaire, Sint Eustatius and Saba','BQ','BES','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('dfceb8f7-cdba-47c2-b4f6-141eeae46323','Togo','TG','TGO','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('e16b1d1d-e89a-40b1-94d3-d4ae9bb93e1c','Croatia','HR','HRV','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('e22d9cc8-4f55-47c8-9bff-f17240c39170','Niger','NE','NER','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('e272029a-0877-4927-8ab2-328416e3db0b','China','CN','CHN','+86',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('e303a32e-ebfd-4217-89e8-3c8b899725e9','Guadeloupe','GP','GLP','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('e4087823-73c4-424e-b06e-971e63fce7ba','Hungary','HU','HUN','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('e44e6198-8c42-4155-84c3-0fe801843760','South Georgia and the South Sandwich Islands','GS','SGS','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('e45b1238-5577-4022-b7ac-c2ebd0d40f01','Belize','BZ','BLZ','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('e4655d1f-f5df-4a8c-ad5a-56c66533e807','Lithuania','LT','LTU','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('e510813a-a54c-4dcd-8d0b-7873b26c99e1','Tajikistan','TJ','TJK','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('e5a2953e-add1-417c-aeaf-7d79c6acb49c','Spain','ES','ESP','+34',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('e63a1f71-649a-4823-b261-4a0d0e96cb49','Brazil','BR','BRA','+55',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('e64d9416-4155-4df8-bd4a-acb117b3c2ac','Gabon','GA','GAB','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('e9bdb118-21e4-4ad5-b54a-9c58de147e49','Isle of Man','IM','IMN','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('e9cf6035-f6e3-4353-8995-02bb9a9fec97','Colombia','CO','COL','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('eb9c00bb-536f-4b48-8cae-75a9862c3ca0','Cameroon','CM','CMR','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('ec3ac922-e358-42f2-826d-b44f3a736fba','Saint Barthélemy','BL','BLM','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('f15810d4-6ca0-4a93-9876-ae1fbe4bbb0a','Guernsey','GG','GGY','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('f2413ea1-c7c6-4c9f-9164-1fb963d2250e','Netherlands','NL','NLD','+31',1,0,'2026-08-21 07:40:29','2026-08-21 07:40:29'),('f2b065b3-18ad-4d2d-b34c-da1032459007','Rwanda','RW','RWA','+250',1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('f2fe0060-3b7a-4454-8065-7e859e3210fd','Ecuador','EC','ECU','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('f3d86a9a-6557-4250-8207-55d4ccf1b401','Saint Helena, Ascension and Tristan da Cunha','SH','SHN','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('f3f6a39c-ec91-4ea5-b479-9673b9ff5320','Christmas Island','CX','CXR','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('f6a5c856-6de3-486b-a18d-04ed7a1f1ef2','Yemen','YE','YEM','',1,0,'2026-08-21 07:42:21','2026-08-21 07:42:21'),('f9483727-5558-4680-b4de-ac99c7a6bd1f','Uzbekistan','UZ','UZB','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('fbbcff97-1187-4f49-b066-37fcab8d73c5','Martinique','MQ','MTQ','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('fc8eb543-2792-4cf6-a8e3-1f1e0a4d6359','Djibouti','DJ','DJI','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('fd1e6b1e-de44-48b1-af3a-caf89a1b9afc','Belarus','BY','BLR','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20'),('fe37a872-3c20-41d6-906d-ff4df86d2078','French Guiana','GF','GUF','',1,0,'2026-08-21 07:42:20','2026-08-21 07:42:20');
/*!40000 ALTER TABLE `countries` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `document_types`
--

DROP TABLE IF EXISTS `document_types`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `document_types` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `code` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `owner_scope` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` varchar(500) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_required` tinyint(1) DEFAULT NULL,
  `has_expiry_date` tinyint(1) DEFAULT NULL,
  `allows_multiple` tinyint(1) DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `sort_order` int DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  `allowed_formats` varchar(500) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`),
  UNIQUE KEY `code` (`code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `document_types`
--

LOCK TABLES `document_types` WRITE;
/*!40000 ALTER TABLE `document_types` DISABLE KEYS */;
INSERT INTO `document_types` VALUES ('018f1fe4-5851-4c7e-b73d-8d4321fd7362','Recommendation Letter','recommendation_letter','employee',NULL,0,0,0,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23',NULL),('1a1d2452-8a47-462e-beab-a0d5aed60931','CV/Resume','cv','employee',NULL,1,0,0,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23',NULL),('46ca503e-957c-46a3-8de4-ea544e100c1a','Payment Receipt','payment_receipt','general',NULL,1,0,0,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23',NULL),('545bfb29-8165-4faf-bd5f-78c175e778b1','Tax Certificate','tax_certificate','employer',NULL,0,1,0,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23',NULL),('6ba77272-aaff-4241-9468-aafd4837e8b5','Passport Photo Page','passport','employee',NULL,1,1,0,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23',NULL),('751ccf50-f61a-43e6-8c74-392b64678d8d','Driving Licence','driving_licence','employee',NULL,1,1,0,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23',NULL),('83c72fa3-d0cc-4597-9ff5-f2cc2ff4c9e1','Business Registration Certificate','business_registration','employer',NULL,1,0,0,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23',NULL),('87d51671-699b-4805-a4c4-e279dc69f79c','Trade Certificate','trade_certificate','employee',NULL,0,0,0,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23',NULL),('940abca1-446b-4e31-8db4-e3b24b3de06d','Academic Certificate','academic_certificate','employee',NULL,0,0,0,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23',NULL),('95f8f22a-4ac0-4f11-afa4-8b6f033243a6','Medical Certificate','medical_certificate','employee',NULL,1,1,0,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23',NULL),('9b7f7000-ba38-4c3b-8540-caa4acbe4eb7','NIDA Back','nida_back','employee',NULL,1,0,0,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23',NULL),('a8c7bd39-efa2-40f2-84ad-c6412622423c','NIDA Front','nida_front','employee',NULL,1,0,0,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23',NULL),('aae75988-3d33-44a2-b2d7-6960c1b9986d','Police Clearance','police_clearance','employee',NULL,1,1,0,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23',NULL),('b5de59f9-6dd8-4935-8ac4-0106b3c212bb','Business Licence','business_licence','employer',NULL,1,1,0,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23',NULL),('d7279f79-0d0d-4a56-b246-ce4ffa2c7b40','Profile Photo','profile_photo','employee',NULL,1,0,0,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23',NULL);
/*!40000 ALTER TABLE `document_types` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `documents`
--

DROP TABLE IF EXISTS `documents`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `documents` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `owner_user_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `document_type_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `file_name` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `stored_file_name` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `storage_path` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `mime_type` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `file_size_bytes` int NOT NULL,
  `checksum` varchar(128) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `document_number` varchar(150) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `issue_date` datetime DEFAULT NULL,
  `expiry_date` datetime DEFAULT NULL,
  `status` varchar(40) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `uploaded_at` datetime DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  `deleted_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `owner_user_id` (`owner_user_id`),
  KEY `document_type_id` (`document_type_id`),
  CONSTRAINT `documents_ibfk_1` FOREIGN KEY (`owner_user_id`) REFERENCES `users` (`id`),
  CONSTRAINT `documents_ibfk_2` FOREIGN KEY (`document_type_id`) REFERENCES `document_types` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `documents`
--

LOCK TABLES `documents` WRITE;
/*!40000 ALTER TABLE `documents` DISABLE KEYS */;
INSERT INTO `documents` VALUES ('3aa659dd-d174-48cf-a1f3-236aa16ce321','119a61e6-8f2e-4b55-8d16-9c816eae97dd','83c72fa3-d0cc-4597-9ff5-f2cc2ff4c9e1','test.pdf','453bfdd6-c34a-4be7-89b8-c50e4c5e267c.pdf','./uploads/documents/119a61e6-8f2e-4b55-8d16-9c816eae97dd/453bfdd6-c34a-4be7-89b8-c50e4c5e267c.pdf','application/pdf',1366,NULL,NULL,NULL,NULL,'uploaded','2026-08-10 13:07:29','2026-08-10 13:07:29','2026-08-10 13:07:29',NULL),('d7e7697c-b731-430d-bbb9-9c38463ce28b','119a61e6-8f2e-4b55-8d16-9c816eae97dd','83c72fa3-d0cc-4597-9ff5-f2cc2ff4c9e1','test.jpg','7dbb30ea-7685-46ec-acc2-4d12b50fe434.jpg','./uploads/documents/119a61e6-8f2e-4b55-8d16-9c816eae97dd/7dbb30ea-7685-46ec-acc2-4d12b50fe434.jpg','image/jpeg',1824,NULL,NULL,NULL,NULL,'uploaded','2026-08-10 13:14:17','2026-08-10 13:14:17','2026-08-10 13:14:17',NULL);
/*!40000 ALTER TABLE `documents` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `driver_categories`
--

DROP TABLE IF EXISTS `driver_categories`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `driver_categories` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `slug` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` varchar(500) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `icon` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `sort_order` int DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`),
  UNIQUE KEY `slug` (`slug`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `driver_categories`
--

LOCK TABLES `driver_categories` WRITE;
/*!40000 ALTER TABLE `driver_categories` DISABLE KEYS */;
INSERT INTO `driver_categories` VALUES ('472bc31d-f61d-45ec-9c8d-5e9408f74e6f','Logistics & Freight Drivers','logistics-freight',NULL,NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('5ceaa43c-109d-4dd6-94b0-2503d8895177','Construction & Mining Drivers','construction-mining',NULL,NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('75559e01-87ba-4b2e-a4f7-fcf03805bbf0','Delivery & Courier Drivers','delivery-courier',NULL,NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('7621d4ab-9cb0-4613-a8c1-38c65631df9a','Industrial & Warehouse Vehicle Operators','industrial-warehouse',NULL,NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('80639f84-3c31-4fb9-b3d6-9af43c050a6e','Agricultural Drivers','agricultural',NULL,NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('8b2d207f-2baa-4fca-a66b-1aaafe081eed','Corporate & Executive Drivers','corporate-executive',NULL,NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('8c57775c-c98c-4612-8edf-04b7973acb62','Specialized Vehicle Drivers','specialized-vehicle',NULL,NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('913994b1-2e58-4bb2-a02d-0b0a192c9f59','Emergency Service Drivers','emergency-service',NULL,NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('944450c8-06ad-4f36-9067-80b0eea22208','Passenger Transport Drivers','passenger-transport',NULL,NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23');
/*!40000 ALTER TABLE `driver_categories` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `driver_positions`
--

DROP TABLE IF EXISTS `driver_positions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `driver_positions` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `category_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `slug` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` varchar(500) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `sort_order` int DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `category_id` (`category_id`),
  CONSTRAINT `driver_positions_ibfk_1` FOREIGN KEY (`category_id`) REFERENCES `driver_categories` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `driver_positions`
--

LOCK TABLES `driver_positions` WRITE;
/*!40000 ALTER TABLE `driver_positions` DISABLE KEYS */;
INSERT INTO `driver_positions` VALUES ('6f577ea6-9e45-11f1-86d8-00155d6b2122','80639f84-3c31-4fb9-b3d6-9af43c050a6e','Agricultural Equipment Operator','agricultural-equipment-operator',NULL,1,NULL,NULL,NULL),('6f579f91-9e45-11f1-86d8-00155d6b2122','80639f84-3c31-4fb9-b3d6-9af43c050a6e','Combine Harvester Driver','combine-harvester-driver',NULL,1,NULL,NULL,NULL),('6f57c1c5-9e45-11f1-86d8-00155d6b2122','80639f84-3c31-4fb9-b3d6-9af43c050a6e','Tractor Driver','tractor-driver',NULL,1,NULL,NULL,NULL),('6f57e8c9-9e45-11f1-86d8-00155d6b2122','80639f84-3c31-4fb9-b3d6-9af43c050a6e','Farm Machinery Operator','farm-machinery-operator',NULL,1,NULL,NULL,NULL),('6f580afa-9e45-11f1-86d8-00155d6b2122','80639f84-3c31-4fb9-b3d6-9af43c050a6e','Plant Driver','plant-driver',NULL,1,NULL,NULL,NULL),('6f582c3a-9e45-11f1-86d8-00155d6b2122','5ceaa43c-109d-4dd6-94b0-2503d8895177','Dump Truck Operator','dump-truck-operator',NULL,1,NULL,NULL,NULL),('6f584eb5-9e45-11f1-86d8-00155d6b2122','5ceaa43c-109d-4dd6-94b0-2503d8895177','Excavator Operator','excavator-operator',NULL,1,NULL,NULL,NULL),('6f586677-9e45-11f1-86d8-00155d6b2122','5ceaa43c-109d-4dd6-94b0-2503d8895177','Bulldozer Operator','bulldozer-operator',NULL,1,NULL,NULL,NULL),('6f5885cf-9e45-11f1-86d8-00155d6b2122','5ceaa43c-109d-4dd6-94b0-2503d8895177','Grader Operator','grader-operator',NULL,1,NULL,NULL,NULL),('6f58da41-9e45-11f1-86d8-00155d6b2122','5ceaa43c-109d-4dd6-94b0-2503d8895177','Road Roller Operator','road-roller-operator',NULL,1,NULL,NULL,NULL),('6f593310-9e45-11f1-86d8-00155d6b2122','5ceaa43c-109d-4dd6-94b0-2503d8895177','Concrete Mixer Driver','concrete-mixer-driver',NULL,1,NULL,NULL,NULL),('6f5976b2-9e45-11f1-86d8-00155d6b2122','5ceaa43c-109d-4dd6-94b0-2503d8895177','Crane Operator','crane-operator',NULL,1,NULL,NULL,NULL),('6f599ce0-9e45-11f1-86d8-00155d6b2122','5ceaa43c-109d-4dd6-94b0-2503d8895177','Heavy Equipment Operator','heavy-equipment-operator',NULL,1,NULL,NULL,NULL),('6f59ca8c-9e45-11f1-86d8-00155d6b2122','8b2d207f-2baa-4fca-a66b-1aaafe081eed','Chauffeur','chauffeur',NULL,1,NULL,NULL,NULL),('6f59f7e7-9e45-11f1-86d8-00155d6b2122','8b2d207f-2baa-4fca-a66b-1aaafe081eed','Limousine Driver','limousine-driver',NULL,1,NULL,NULL,NULL),('6f5a5138-9e45-11f1-86d8-00155d6b2122','8b2d207f-2baa-4fca-a66b-1aaafe081eed','Executive Driver','executive-driver',NULL,1,NULL,NULL,NULL),('6f5a881d-9e45-11f1-86d8-00155d6b2122','75559e01-87ba-4b2e-a4f7-fcf03805bbf0','Courier','courier',NULL,1,NULL,NULL,NULL),('6f5afca1-9e45-11f1-86d8-00155d6b2122','75559e01-87ba-4b2e-a4f7-fcf03805bbf0','Express Delivery Driver','express-delivery-driver',NULL,1,NULL,NULL,NULL),('6f5b2ae2-9e45-11f1-86d8-00155d6b2122','75559e01-87ba-4b2e-a4f7-fcf03805bbf0','Short-haul Delivery Driver','short-haul-delivery-driver',NULL,1,NULL,NULL,NULL),('6f5b5472-9e45-11f1-86d8-00155d6b2122','75559e01-87ba-4b2e-a4f7-fcf03805bbf0','Local Route Driver','local-route-driver',NULL,1,NULL,NULL,NULL),('6f5b7798-9e45-11f1-86d8-00155d6b2122','913994b1-2e58-4bb2-a02d-0b0a192c9f59','Ambulance Driver','ambulance-driver',NULL,1,NULL,NULL,NULL),('6f5b9d24-9e45-11f1-86d8-00155d6b2122','913994b1-2e58-4bb2-a02d-0b0a192c9f59','Fire Truck Driver','fire-truck-driver',NULL,1,NULL,NULL,NULL),('6f5bbd55-9e45-11f1-86d8-00155d6b2122','913994b1-2e58-4bb2-a02d-0b0a192c9f59','Police Vehicle Driver','police-vehicle-driver',NULL,1,NULL,NULL,NULL),('6f5be39b-9e45-11f1-86d8-00155d6b2122','913994b1-2e58-4bb2-a02d-0b0a192c9f59','Security Patrol Driver','security-patrol-driver',NULL,1,NULL,NULL,NULL),('6f5c085f-9e45-11f1-86d8-00155d6b2122','7621d4ab-9cb0-4613-a8c1-38c65631df9a','Forklift Operator','forklift-operator',NULL,1,NULL,NULL,NULL),('6f5c30a0-9e45-11f1-86d8-00155d6b2122','7621d4ab-9cb0-4613-a8c1-38c65631df9a','Warehouse Picker','warehouse-picker',NULL,1,NULL,NULL,NULL),('6f5c5709-9e45-11f1-86d8-00155d6b2122','7621d4ab-9cb0-4613-a8c1-38c65631df9a','Loader','loader',NULL,1,NULL,NULL,NULL),('6f5c720c-9e45-11f1-86d8-00155d6b2122','7621d4ab-9cb0-4613-a8c1-38c65631df9a','Industrial Tugger Operator','industrial-tugger-operator',NULL,1,NULL,NULL,NULL),('6f5c8984-9e45-11f1-86d8-00155d6b2122','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','Long-haul Truck Driver','long-haul-truck-driver',NULL,1,NULL,NULL,NULL),('6f5c9cf0-9e45-11f1-86d8-00155d6b2122','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','Short-haul Truck Driver','short-haul-truck-driver',NULL,1,NULL,NULL,NULL),('6f5cb633-9e45-11f1-86d8-00155d6b2122','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','Class A CDL Driver','class-a-cdl-driver',NULL,1,NULL,NULL,NULL),('6f5ccdd2-9e45-11f1-86d8-00155d6b2122','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','Interstate Driver','interstate-driver',NULL,1,NULL,NULL,NULL),('6f5ce6a4-9e45-11f1-86d8-00155d6b2122','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','Tanker Driver','tanker-driver',NULL,1,NULL,NULL,NULL),('6f5cfa5a-9e45-11f1-86d8-00155d6b2122','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','Fuel Transport Driver','fuel-transport-driver',NULL,1,NULL,NULL,NULL),('6f5d12a6-9e45-11f1-86d8-00155d6b2122','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','Water Truck Driver','water-truck-driver',NULL,1,NULL,NULL,NULL),('6f5d30b9-9e45-11f1-86d8-00155d6b2122','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','Heavy Haul Driver','heavy-haul-driver',NULL,1,NULL,NULL,NULL),('6f5d57ac-9e45-11f1-86d8-00155d6b2122','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','Oversize Load Driver','oversize-load-driver',NULL,1,NULL,NULL,NULL),('6f5d8241-9e45-11f1-86d8-00155d6b2122','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','Flatbed Driver','flatbed-driver',NULL,1,NULL,NULL,NULL),('6f5da31b-9e45-11f1-86d8-00155d6b2122','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','Refrigerated Trailer Driver','refrigerated-trailer-driver',NULL,1,NULL,NULL,NULL),('6f5dc09d-9e45-11f1-86d8-00155d6b2122','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','Dry Van Driver','dry-van-driver',NULL,1,NULL,NULL,NULL),('6f5de205-9e45-11f1-86d8-00155d6b2122','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','Intermodal Driver','intermodal-driver',NULL,1,NULL,NULL,NULL),('6f5e05e3-9e45-11f1-86d8-00155d6b2122','944450c8-06ad-4f36-9067-80b0eea22208','Bus Driver','bus-driver',NULL,1,NULL,NULL,NULL),('6f5e26e8-9e45-11f1-86d8-00155d6b2122','944450c8-06ad-4f36-9067-80b0eea22208','Minibus Driver','minibus-driver',NULL,1,NULL,NULL,NULL),('6f5e4c4c-9e45-11f1-86d8-00155d6b2122','944450c8-06ad-4f36-9067-80b0eea22208','School Bus Driver','school-bus-driver',NULL,1,NULL,NULL,NULL),('6f5e7578-9e45-11f1-86d8-00155d6b2122','944450c8-06ad-4f36-9067-80b0eea22208','Coach Driver','coach-driver',NULL,1,NULL,NULL,NULL),('6f5e97fe-9e45-11f1-86d8-00155d6b2122','944450c8-06ad-4f36-9067-80b0eea22208','Airport Shuttle Driver','airport-shuttle-driver',NULL,1,NULL,NULL,NULL),('6f5ebe6c-9e45-11f1-86d8-00155d6b2122','944450c8-06ad-4f36-9067-80b0eea22208','City Bus Driver','city-bus-driver',NULL,1,NULL,NULL,NULL),('6f5edd00-9e45-11f1-86d8-00155d6b2122','944450c8-06ad-4f36-9067-80b0eea22208','Intercity Bus Driver','intercity-bus-driver',NULL,1,NULL,NULL,NULL),('6f5efe1c-9e45-11f1-86d8-00155d6b2122','8c57775c-c98c-4612-8edf-04b7973acb62','Hazardous Goods Driver','hazardous-goods-driver',NULL,1,NULL,NULL,NULL),('6f5f1b50-9e45-11f1-86d8-00155d6b2122','8c57775c-c98c-4612-8edf-04b7973acb62','Tow Truck Operator','tow-truck-operator',NULL,1,NULL,NULL,NULL),('6f5f35ac-9e45-11f1-86d8-00155d6b2122','8c57775c-c98c-4612-8edf-04b7973acb62','Garbage Truck Driver','garbage-truck-driver',NULL,1,NULL,NULL,NULL);
/*!40000 ALTER TABLE `driver_positions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `education_levels`
--

DROP TABLE IF EXISTS `education_levels`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `education_levels` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `sort_order` int DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `education_levels`
--

LOCK TABLES `education_levels` WRITE;
/*!40000 ALTER TABLE `education_levels` DISABLE KEYS */;
INSERT INTO `education_levels` VALUES ('22084bf0-9879-41c5-9ede-c315cc13aa65','Degree',4,1,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('40f76a42-1bde-48b6-9cc4-bd2aa2a579cb','Postgraduate',5,1,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('49132b48-0037-44d8-8284-c84a4d99486b','Certificate',2,1,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('8629bce4-28be-456a-ae9f-4f716b639986','Secondary',1,1,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('c3fcfa24-f772-4faa-bfe4-c2ca99262eb9','Primary',0,1,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('f119356f-00fa-493b-95ea-f7a72a72cac8','Other',6,1,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('f436e40e-0fec-46a3-a091-166df344a817','Diploma',3,1,'2026-08-10 09:53:23','2026-08-10 09:53:23');
/*!40000 ALTER TABLE `education_levels` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `email_verifications`
--

DROP TABLE IF EXISTS `email_verifications`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `email_verifications` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `user_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `code` varchar(10) COLLATE utf8mb4_unicode_ci NOT NULL,
  `expires_at` datetime NOT NULL,
  `is_verified` tinyint(1) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `email_verifications_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `email_verifications`
--

LOCK TABLES `email_verifications` WRITE;
/*!40000 ALTER TABLE `email_verifications` DISABLE KEYS */;
INSERT INTO `email_verifications` VALUES ('6b0dde38-fc4e-40b2-ae2a-65a548bd28d3','01bfb46d-a667-4e78-be34-ab4e3863e36f','278460','2026-08-22 06:54:47',1,'2026-08-22 06:24:47'),('79e6b124-1811-4f3e-9ac0-04e26351e832','e56663b4-cb7c-4454-b604-e376a85b164a','459236','2026-08-22 07:19:01',1,'2026-08-22 06:49:01'),('7f9ce79e-71fc-42a1-bc5b-4c401a19260c','cd215480-f2d1-493f-9fd8-c05765baef92','953831','2026-08-21 08:17:02',1,'2026-08-21 07:47:02'),('f6581bd8-1879-4d82-8cbb-da592177fd5e','3a4278d5-91d0-4fbd-8b60-9af45c8170ad','672660','2026-08-22 07:54:51',1,'2026-08-22 07:24:51');
/*!40000 ALTER TABLE `email_verifications` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `employee_documents`
--

DROP TABLE IF EXISTS `employee_documents`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `employee_documents` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `employee_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `document_type_code` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `file_path` varchar(500) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `file_name` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `uploaded_at` datetime DEFAULT NULL,
  `verified_status` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `employee_id` (`employee_id`),
  CONSTRAINT `employee_documents_ibfk_1` FOREIGN KEY (`employee_id`) REFERENCES `employee_profiles` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employee_documents`
--

LOCK TABLES `employee_documents` WRITE;
/*!40000 ALTER TABLE `employee_documents` DISABLE KEYS */;
INSERT INTO `employee_documents` VALUES ('22a2b890-0b65-4ed7-9d89-9638a7f758c7','bcac4c53-3370-4a53-ae16-a33647e50736','academic_certificate','uploads/employee/3a4278d5-91d0-4fbd-8b60-9af45c8170ad/e1cd98f6-164e-42f5-8b84-d3f43f236481.pdf','e1cd98f6-164e-42f5-8b84-d3f43f236481.pdf','2026-08-22 13:05:58','pending'),('368d448d-d035-4617-973d-a5b03dfea9ec','bcac4c53-3370-4a53-ae16-a33647e50736','trade_certificate','uploads/employee/3a4278d5-91d0-4fbd-8b60-9af45c8170ad/46a57f07-5313-4ad9-86f5-1a999e6907ce.pdf','46a57f07-5313-4ad9-86f5-1a999e6907ce.pdf','2026-08-22 13:05:58','pending'),('a843b0c9-f9a6-45b7-b082-08d2134cc1fc','bcac4c53-3370-4a53-ae16-a33647e50736','cv','uploads/employee/3a4278d5-91d0-4fbd-8b60-9af45c8170ad/387c3c17-f880-4cd4-a3e8-ea02d44fead1.pdf','387c3c17-f880-4cd4-a3e8-ea02d44fead1.pdf','2026-08-22 13:05:58','pending');
/*!40000 ALTER TABLE `employee_documents` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `employee_driving_information`
--

DROP TABLE IF EXISTS `employee_driving_information`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `employee_driving_information` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `employee_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `licence_number` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `licence_image` varchar(500) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `employee_id` (`employee_id`),
  UNIQUE KEY `licence_number` (`licence_number`),
  CONSTRAINT `employee_driving_information_ibfk_1` FOREIGN KEY (`employee_id`) REFERENCES `employee_profiles` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employee_driving_information`
--

LOCK TABLES `employee_driving_information` WRITE;
/*!40000 ALTER TABLE `employee_driving_information` DISABLE KEYS */;
INSERT INTO `employee_driving_information` VALUES ('63b2fca5-1b69-4b47-896a-7db65b852bc3','bcac4c53-3370-4a53-ae16-a33647e50736','12345678910','/data/user/0/com.drms.drms_employee_app/cache/2a125cb4-9b30-32e8-8be1-b40cde2844e1/20260807_120253.jpg','2026-08-22 09:49:58','2026-08-22 11:39:01');
/*!40000 ALTER TABLE `employee_driving_information` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `employee_identification`
--

DROP TABLE IF EXISTS `employee_identification`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `employee_identification` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `employee_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `nida_number` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `nida_front_image` varchar(500) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `nida_back_image` varchar(500) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `employee_id` (`employee_id`),
  UNIQUE KEY `nida_number` (`nida_number`),
  CONSTRAINT `employee_identification_ibfk_1` FOREIGN KEY (`employee_id`) REFERENCES `employee_profiles` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employee_identification`
--

LOCK TABLES `employee_identification` WRITE;
/*!40000 ALTER TABLE `employee_identification` DISABLE KEYS */;
INSERT INTO `employee_identification` VALUES ('887ef0c0-6f24-4821-b6d0-d82ed72096c9','bcac4c53-3370-4a53-ae16-a33647e50736','20033002111110000021','/data/user/0/com.drms.drms_employee_app/cache/2a125cb4-9b30-32e8-8be1-b40cde2844e1/20260807_120253.jpg','/data/user/0/com.drms.drms_employee_app/cache/2a125cb4-9b30-32e8-8be1-b40cde2844e1/20260807_120253.jpg','2026-08-22 08:28:42','2026-08-22 11:38:20');
/*!40000 ALTER TABLE `employee_identification` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `employee_licence_classes`
--

DROP TABLE IF EXISTS `employee_licence_classes`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `employee_licence_classes` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `employee_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `licence_class_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `employee_id` (`employee_id`),
  KEY `licence_class_id` (`licence_class_id`),
  CONSTRAINT `employee_licence_classes_ibfk_1` FOREIGN KEY (`employee_id`) REFERENCES `employee_profiles` (`id`) ON DELETE CASCADE,
  CONSTRAINT `employee_licence_classes_ibfk_2` FOREIGN KEY (`licence_class_id`) REFERENCES `licence_classes` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employee_licence_classes`
--

LOCK TABLES `employee_licence_classes` WRITE;
/*!40000 ALTER TABLE `employee_licence_classes` DISABLE KEYS */;
INSERT INTO `employee_licence_classes` VALUES ('b098c73a-6e3d-49c4-b9a1-e8890b7cf6a8','bcac4c53-3370-4a53-ae16-a33647e50736','d34b5e1f-fc08-4c06-a945-e568a1cb4ae3','2026-08-22 12:36:32'),('ca0874ea-77f6-4f28-b7df-c525a1e5aa20','bcac4c53-3370-4a53-ae16-a33647e50736','a9bc3207-fc40-4297-9ac8-a8d6161012dc','2026-08-22 12:36:32'),('f26b3dd0-eee8-4d5a-8053-eaa90ad9d8bd','bcac4c53-3370-4a53-ae16-a33647e50736','f390cb70-c48b-4cfb-b085-24104f12bfec','2026-08-22 12:36:32');
/*!40000 ALTER TABLE `employee_licence_classes` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `employee_personal_information`
--

DROP TABLE IF EXISTS `employee_personal_information`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `employee_personal_information` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `employee_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `full_name` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `gender` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `date_of_birth` date DEFAULT NULL,
  `phone` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `email` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `country_id` char(36) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `region_id` char(36) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `physical_address` text COLLATE utf8mb4_unicode_ci,
  `profile_photo_document_id` varchar(500) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  `region_name` varchar(150) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `employee_id` (`employee_id`),
  KEY `country_id` (`country_id`),
  KEY `region_id` (`region_id`),
  CONSTRAINT `employee_personal_information_ibfk_1` FOREIGN KEY (`employee_id`) REFERENCES `employee_profiles` (`id`),
  CONSTRAINT `employee_personal_information_ibfk_2` FOREIGN KEY (`country_id`) REFERENCES `countries` (`id`),
  CONSTRAINT `employee_personal_information_ibfk_3` FOREIGN KEY (`region_id`) REFERENCES `regions` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employee_personal_information`
--

LOCK TABLES `employee_personal_information` WRITE;
/*!40000 ALTER TABLE `employee_personal_information` DISABLE KEYS */;
INSERT INTO `employee_personal_information` VALUES ('ba26882d-4a64-47b1-97af-edb791a8010f','bcac4c53-3370-4a53-ae16-a33647e50736','Valentino ','Male','1995-01-01','+255768147679','valentinojiliwa20@gmail.com','20affd92-a437-47ad-9470-d66ebeaa6fcb',NULL,'nyerere ','/data/user/0/com.drms.drms_employee_app/cache/2a125cb4-9b30-32e8-8be1-b40cde2844e1/20260807_120253.jpg','2026-08-22 08:11:18','2026-08-22 11:37:27','Dar es salaam');
/*!40000 ALTER TABLE `employee_personal_information` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `employee_profiles`
--

DROP TABLE IF EXISTS `employee_profiles`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `employee_profiles` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `user_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `employee_reference` varchar(30) COLLATE utf8mb4_unicode_ci NOT NULL,
  `registration_status` enum('DRAFT','INCOMPLETE','SUBMITTED','UNDER_REVIEW','CORRECTIONS_REQUIRED','APPROVED','REJECTED') COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `verification_status` varchar(40) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `payment_status` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `profile_completion_percent` decimal(5,2) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `user_id` (`user_id`),
  UNIQUE KEY `employee_reference` (`employee_reference`),
  CONSTRAINT `employee_profiles_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employee_profiles`
--

LOCK TABLES `employee_profiles` WRITE;
/*!40000 ALTER TABLE `employee_profiles` DISABLE KEYS */;
INSERT INTO `employee_profiles` VALUES ('bcac4c53-3370-4a53-ae16-a33647e50736','3a4278d5-91d0-4fbd-8b60-9af45c8170ad','DRV-20260822-9373','DRAFT','pending','pending',60.00,'2026-08-22 08:11:18','2026-08-22 12:36:36');
/*!40000 ALTER TABLE `employee_profiles` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `employer_company_profiles`
--

DROP TABLE IF EXISTS `employer_company_profiles`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `employer_company_profiles` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `employer_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `company_name` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `registration_number` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `tax_identification_number` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `business_licence_number` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `industry` varchar(150) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `physical_address` text COLLATE utf8mb4_unicode_ci,
  `company_email` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `company_phone` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `logo_document_id` char(36) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `contact_person_name` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `contact_person_position` varchar(150) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `contact_person_email` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `contact_person_phone` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `contact_person_nida` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `employer_id` (`employer_id`),
  UNIQUE KEY `registration_number` (`registration_number`),
  CONSTRAINT `employer_company_profiles_ibfk_1` FOREIGN KEY (`employer_id`) REFERENCES `employer_profiles` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employer_company_profiles`
--

LOCK TABLES `employer_company_profiles` WRITE;
/*!40000 ALTER TABLE `employer_company_profiles` DISABLE KEYS */;
INSERT INTO `employer_company_profiles` VALUES ('2721d997-2bcc-45a8-aedb-91ee66668aef','2616199a-0d40-453c-a9ae-4bd9bf75256a','ABC Logistics Ltd','REG-987654',NULL,NULL,NULL,NULL,NULL,NULL,NULL,'John Doe',NULL,'john@abclogistics.com','0712345678',NULL,'2026-08-10 12:24:23','2026-08-10 12:24:23');
/*!40000 ALTER TABLE `employer_company_profiles` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `employer_individual_profiles`
--

DROP TABLE IF EXISTS `employer_individual_profiles`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `employer_individual_profiles` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `employer_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `full_name` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `nida_number` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `date_of_birth` datetime DEFAULT NULL,
  `gender` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `nationality` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `physical_address` text COLLATE utf8mb4_unicode_ci,
  `contact_email` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `contact_phone` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `profile_photo_document_id` char(36) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `employer_id` (`employer_id`),
  UNIQUE KEY `nida_number` (`nida_number`),
  CONSTRAINT `employer_individual_profiles_ibfk_1` FOREIGN KEY (`employer_id`) REFERENCES `employer_profiles` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employer_individual_profiles`
--

LOCK TABLES `employer_individual_profiles` WRITE;
/*!40000 ALTER TABLE `employer_individual_profiles` DISABLE KEYS */;
INSERT INTO `employer_individual_profiles` VALUES ('41f4069f-dce0-4a8b-b10e-ddbe035edef6','7ddfe49d-c509-454a-8366-37f5ad4875e8','Jane Smith','12345278330',NULL,NULL,NULL,NULL,'testindividual12@example.com','0712225679',NULL,'2026-08-10 12:32:57','2026-08-10 12:32:57'),('ff4786f7-7e94-48aa-b3b3-1e824275d209','02f08666-f9c7-4c4a-a2c0-60678dab9ba1','Jane Smith','1234567890',NULL,NULL,NULL,NULL,'testindividual@example.com','0712345679',NULL,'2026-08-10 12:25:15','2026-08-10 12:25:15');
/*!40000 ALTER TABLE `employer_individual_profiles` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `employer_profiles`
--

DROP TABLE IF EXISTS `employer_profiles`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `employer_profiles` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `user_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `employer_reference` varchar(30) COLLATE utf8mb4_unicode_ci NOT NULL,
  `employer_type` enum('COMPANY','INDIVIDUAL') COLLATE utf8mb4_unicode_ci NOT NULL,
  `registration_status` enum('DRAFT','SUBMITTED','UNDER_REVIEW','CORRECTIONS_REQUIRED','APPROVED','REJECTED') COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `verification_status` enum('PENDING','VERIFIED','FAILED') COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `payment_status` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `country_id` char(36) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `region_id` char(36) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `submitted_at` datetime DEFAULT NULL,
  `approved_at` datetime DEFAULT NULL,
  `approved_by` char(36) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `rejection_reason` text COLLATE utf8mb4_unicode_ci,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `user_id` (`user_id`),
  UNIQUE KEY `employer_reference` (`employer_reference`),
  KEY `country_id` (`country_id`),
  KEY `region_id` (`region_id`),
  KEY `approved_by` (`approved_by`),
  CONSTRAINT `employer_profiles_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  CONSTRAINT `employer_profiles_ibfk_2` FOREIGN KEY (`country_id`) REFERENCES `countries` (`id`),
  CONSTRAINT `employer_profiles_ibfk_3` FOREIGN KEY (`region_id`) REFERENCES `regions` (`id`),
  CONSTRAINT `employer_profiles_ibfk_4` FOREIGN KEY (`approved_by`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employer_profiles`
--

LOCK TABLES `employer_profiles` WRITE;
/*!40000 ALTER TABLE `employer_profiles` DISABLE KEYS */;
INSERT INTO `employer_profiles` VALUES ('02f08666-f9c7-4c4a-a2c0-60678dab9ba1','1d38d714-a9e4-4fbb-9b78-ac8d767dc3e0','EMP-000002','INDIVIDUAL','DRAFT','PENDING','pending',NULL,NULL,NULL,NULL,NULL,NULL,'2026-08-10 12:25:15','2026-08-10 12:25:15'),('2616199a-0d40-453c-a9ae-4bd9bf75256a','119a61e6-8f2e-4b55-8d16-9c816eae97dd','EMP-000001','COMPANY','SUBMITTED','PENDING','pending',NULL,NULL,'2026-08-10 12:31:00',NULL,NULL,NULL,'2026-08-10 12:24:23','2026-08-10 12:31:00'),('7ddfe49d-c509-454a-8366-37f5ad4875e8','44e89a6b-8b95-4208-8baf-f3394dab7109','EMP-000003','INDIVIDUAL','SUBMITTED','PENDING','pending',NULL,NULL,'2026-08-10 12:34:22',NULL,NULL,NULL,'2026-08-10 12:32:57','2026-08-10 12:34:22');
/*!40000 ALTER TABLE `employer_profiles` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `experience_levels`
--

DROP TABLE IF EXISTS `experience_levels`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `experience_levels` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `minimum_years` decimal(4,1) NOT NULL,
  `maximum_years` decimal(4,1) DEFAULT NULL,
  `sort_order` int DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `experience_levels`
--

LOCK TABLES `experience_levels` WRITE;
/*!40000 ALTER TABLE `experience_levels` DISABLE KEYS */;
INSERT INTO `experience_levels` VALUES ('05f0ad72-fdc4-4130-b2b5-f17fdb661d87','3-5 years',3.0,5.0,0,1,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('4cd42812-9014-444c-b48f-1a56e09cc296','10+ years',10.0,NULL,0,1,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('ae495d31-7df0-4e4f-84af-c9860be21e00','0-1 years',0.0,1.0,0,1,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('e17e2395-6db7-41d4-b3a8-9a8de5fa394b','1-3 years',1.0,3.0,0,1,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('f1f0e9fb-62e6-4340-8be7-20fc292df353','5-10 years',5.0,10.0,0,1,'2026-08-10 09:53:23','2026-08-10 09:53:23');
/*!40000 ALTER TABLE `experience_levels` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `job_applications`
--

DROP TABLE IF EXISTS `job_applications`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `job_applications` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `application_reference` varchar(30) COLLATE utf8mb4_unicode_ci NOT NULL,
  `job_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `employee_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `status` enum('SUBMITTED','UNDER_REVIEW','SHORTLISTED','REJECTED','WITHDRAWN') COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `applied_at` datetime DEFAULT NULL,
  `reviewed_at` datetime DEFAULT NULL,
  `review_notes` text COLLATE utf8mb4_unicode_ci,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `application_reference` (`application_reference`),
  KEY `job_id` (`job_id`),
  KEY `employee_id` (`employee_id`),
  CONSTRAINT `job_applications_ibfk_1` FOREIGN KEY (`job_id`) REFERENCES `jobs` (`id`),
  CONSTRAINT `job_applications_ibfk_2` FOREIGN KEY (`employee_id`) REFERENCES `employee_profiles` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `job_applications`
--

LOCK TABLES `job_applications` WRITE;
/*!40000 ALTER TABLE `job_applications` DISABLE KEYS */;
INSERT INTO `job_applications` VALUES ('78772141-c62f-410c-9559-7147935cd22c','APP-20260825-9426','6f626181-9e45-11f1-86d8-00155d6b2122','bcac4c53-3370-4a53-ae16-a33647e50736','SUBMITTED','2026-08-25 09:25:40',NULL,NULL,'2026-08-25 09:25:40','2026-08-25 09:25:40'),('9f312691-76f3-47a9-a428-cf2e1abba3c0','APP-20260825-0791','6f622fa6-9e45-11f1-86d8-00155d6b2122','bcac4c53-3370-4a53-ae16-a33647e50736','SUBMITTED','2026-08-25 07:18:27',NULL,NULL,'2026-08-25 07:18:27','2026-08-25 07:18:27'),('c280ea35-8e74-4294-8b54-ab15139efb71','APP-20260825-1187','6f6296f3-9e45-11f1-86d8-00155d6b2122','bcac4c53-3370-4a53-ae16-a33647e50736','SUBMITTED','2026-08-25 07:18:14',NULL,NULL,'2026-08-25 07:18:14','2026-08-25 07:18:14'),('c78fc084-9088-48cb-bc8d-ddaa3d6c92cb','APP-20260825-8625','6f616f01-9e45-11f1-86d8-00155d6b2122','bcac4c53-3370-4a53-ae16-a33647e50736','SUBMITTED','2026-08-25 06:50:13',NULL,NULL,'2026-08-25 06:50:13','2026-08-25 06:50:13');
/*!40000 ALTER TABLE `job_applications` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `jobs`
--

DROP TABLE IF EXISTS `jobs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `jobs` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `job_reference` varchar(30) COLLATE utf8mb4_unicode_ci NOT NULL,
  `employer_id` char(36) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `created_by` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `title` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `company_name` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `driver_category_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `driver_position_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `country_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `region_id` char(36) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `location` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `total_vacancies` int NOT NULL,
  `filled_positions` int DEFAULT NULL,
  `remaining_vacancies` int DEFAULT NULL,
  `application_deadline` date NOT NULL,
  `preferred_start_date` date DEFAULT NULL,
  `published_at` datetime DEFAULT NULL,
  `job_summary` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `main_responsibilities` text COLLATE utf8mb4_unicode_ci,
  `requirements_description` text COLLATE utf8mb4_unicode_ci,
  `document_requirements` text COLLATE utf8mb4_unicode_ci,
  `experience_required` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `education_required` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `status` enum('DRAFT','PUBLISHED','APPLICATIONS_OPEN','APPLICATIONS_CLOSED','FILLED','CANCELLED') COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  `deleted_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `job_reference` (`job_reference`),
  KEY `created_by` (`created_by`),
  KEY `driver_category_id` (`driver_category_id`),
  KEY `driver_position_id` (`driver_position_id`),
  KEY `country_id` (`country_id`),
  KEY `region_id` (`region_id`),
  CONSTRAINT `jobs_ibfk_1` FOREIGN KEY (`created_by`) REFERENCES `users` (`id`),
  CONSTRAINT `jobs_ibfk_2` FOREIGN KEY (`driver_category_id`) REFERENCES `driver_categories` (`id`),
  CONSTRAINT `jobs_ibfk_3` FOREIGN KEY (`driver_position_id`) REFERENCES `driver_positions` (`id`),
  CONSTRAINT `jobs_ibfk_4` FOREIGN KEY (`country_id`) REFERENCES `countries` (`id`),
  CONSTRAINT `jobs_ibfk_5` FOREIGN KEY (`region_id`) REFERENCES `regions` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `jobs`
--

LOCK TABLES `jobs` WRITE;
/*!40000 ALTER TABLE `jobs` DISABLE KEYS */;
INSERT INTO `jobs` VALUES ('6f616f01-9e45-11f1-86d8-00155d6b2122','JOB-20260822-3715',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Fuel Transport Driver','East Africa Transport','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5cfa5a-9e45-11f1-86d8-00155d6b2122','c7b98ea0-ce49-4c48-bfb9-bc576f8f53ca',NULL,'Arusha, Tanzania',43,0,43,'2026-09-19',NULL,'2026-08-22 19:20:48','Fuel Transport Driver position at East Africa Transport.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Fuel Transport Driver with valid licence. Entry level experience. Master education required.',NULL,'Entry level','Master','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f61a01a-9e45-11f1-86d8-00155d6b2122','JOB-20260822-7197',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Hazardous Goods Driver','Delta Cargo','8c57775c-c98c-4612-8edf-04b7973acb62','6f5efe1c-9e45-11f1-86d8-00155d6b2122','2eb9fa66-d774-48f5-ae98-7577da8624e1',NULL,'Nairobi, Kenya',57,0,57,'2026-09-14',NULL,'2026-08-22 19:20:48','Hazardous Goods Driver position at Delta Cargo.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Hazardous Goods Driver with valid licence. 3+ years experience. Diploma education required.',NULL,'3+ years','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f61d8aa-9e45-11f1-86d8-00155d6b2122','JOB-20260822-4840',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Tow Truck Operator','Riyadh Fleet','8c57775c-c98c-4612-8edf-04b7973acb62','6f5f1b50-9e45-11f1-86d8-00155d6b2122','6925ab4c-acb5-4823-b185-fbeedba5fca1',NULL,'Arusha, Tanzania',23,0,23,'2026-09-27',NULL,'2026-08-22 19:20:48','Tow Truck Operator position at Riyadh Fleet.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Tow Truck Operator with valid licence. Entry level experience. Bachelor education required.',NULL,'Entry level','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f62043a-9e45-11f1-86d8-00155d6b2122','JOB-20260822-2611',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Chauffeur','Tanzania Haulage','8b2d207f-2baa-4fca-a66b-1aaafe081eed','6f59ca8c-9e45-11f1-86d8-00155d6b2122','0cd2c7ac-f2e9-447f-bfa0-eacc52bc4634',NULL,'Arusha, Tanzania',5,0,5,'2026-09-17',NULL,'2026-08-22 19:20:48','Chauffeur position at Tanzania Haulage.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Chauffeur with valid licence. 3+ years experience. Bachelor education required.',NULL,'3+ years','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f622fa6-9e45-11f1-86d8-00155d6b2122','JOB-20260822-8533',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Water Truck Driver','Dubai Port Services','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5d12a6-9e45-11f1-86d8-00155d6b2122','12f2f085-f5bf-4230-87d9-a00e0ca692a0',NULL,'Aden, Yemen',37,0,37,'2026-09-08',NULL,'2026-08-22 19:20:48','Water Truck Driver position at Dubai Port Services.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Water Truck Driver with valid licence. Entry level experience. Secondary education required.',NULL,'Entry level','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f626181-9e45-11f1-86d8-00155d6b2122','JOB-20260822-4832',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Flatbed Driver','Oasis Freight','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5d8241-9e45-11f1-86d8-00155d6b2122','c0a4a95a-6aed-4265-ab2d-59923fc7ac49',NULL,'Doha, Qatar',11,0,11,'2026-10-18',NULL,'2026-08-22 19:20:48','Flatbed Driver position at Oasis Freight.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Flatbed Driver with valid licence. 1+ year experience. Bachelor education required.',NULL,'1+ year','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6296f3-9e45-11f1-86d8-00155d6b2122','JOB-20260822-8564',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Industrial Tugger Operator','Crown Transport','7621d4ab-9cb0-4613-a8c1-38c65631df9a','6f5c720c-9e45-11f1-86d8-00155d6b2122','864a15fc-2ecf-4c8a-bc2e-c07b3da446d2',NULL,'Mwanza, Tanzania',45,0,45,'2026-10-18',NULL,'2026-08-22 19:20:48','Industrial Tugger Operator position at Crown Transport.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Industrial Tugger Operator with valid licence. 3+ years experience. Bachelor education required.',NULL,'3+ years','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f62d39a-9e45-11f1-86d8-00155d6b2122','JOB-20260822-8322',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Airport Shuttle Driver','Al-Fahad Logistics','944450c8-06ad-4f36-9067-80b0eea22208','6f5e97fe-9e45-11f1-86d8-00155d6b2122','02b8529e-8df6-45f0-8b13-8ff6b2a3dd92',NULL,'Jeddah, Saudi Arabia',7,0,7,'2026-10-06',NULL,'2026-08-22 19:20:48','Airport Shuttle Driver position at Al-Fahad Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Airport Shuttle Driver with valid licence. 3+ years experience. Master education required.',NULL,'3+ years','Master','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f630d31-9e45-11f1-86d8-00155d6b2122','JOB-20260822-5921',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','School Bus Driver','Doha Trucking','944450c8-06ad-4f36-9067-80b0eea22208','6f5e4c4c-9e45-11f1-86d8-00155d6b2122','73da5422-beab-4bc3-9e5c-52e890a57cf2',NULL,'Doha, Qatar',46,0,46,'2026-10-03',NULL,'2026-08-22 19:20:48','School Bus Driver position at Doha Trucking.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','School Bus Driver with valid licence. 5+ years experience. Bachelor education required.',NULL,'5+ years','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f633dd3-9e45-11f1-86d8-00155d6b2122','JOB-20260822-4638',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Security Patrol Driver','Apex Logistics','913994b1-2e58-4bb2-a02d-0b0a192c9f59','6f5be39b-9e45-11f1-86d8-00155d6b2122','593a742e-2932-494b-a0ac-7c92b3f157dc',NULL,'Riyadh, Saudi Arabia',52,0,52,'2026-10-11',NULL,'2026-08-22 19:20:48','Security Patrol Driver position at Apex Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Security Patrol Driver with valid licence. 5+ years experience. Secondary education required.',NULL,'5+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f639521-9e45-11f1-86d8-00155d6b2122','JOB-20260822-5426',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Oversize Load Driver','Uganda Logistics','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5d57ac-9e45-11f1-86d8-00155d6b2122','1a59762a-620c-4655-88e3-b9f4dc355b9f',NULL,'Abu Dhabi, UAE',6,0,6,'2026-09-25',NULL,'2026-08-22 19:20:48','Oversize Load Driver position at Uganda Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Oversize Load Driver with valid licence. 3+ years experience. Master education required.',NULL,'3+ years','Master','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f63dcec-9e45-11f1-86d8-00155d6b2122','JOB-20260822-3217',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Loader','Doha Trucking','7621d4ab-9cb0-4613-a8c1-38c65631df9a','6f5c5709-9e45-11f1-86d8-00155d6b2122','aee5de8a-4adc-46cd-84bc-2e50c65a2e16',NULL,'Manama, Bahrain',61,0,61,'2026-09-27',NULL,'2026-08-22 19:20:48','Loader position at Doha Trucking.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Loader with valid licence. Entry level experience. Bachelor education required.',NULL,'Entry level','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6425cc-9e45-11f1-86d8-00155d6b2122','JOB-20260822-9810',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Ambulance Driver','Emirates Aviation Transport','913994b1-2e58-4bb2-a02d-0b0a192c9f59','6f5b7798-9e45-11f1-86d8-00155d6b2122','89389086-c942-4db7-bbd1-085b4cf4ef0e',NULL,'Mumbai, India',15,0,15,'2026-09-04',NULL,'2026-08-22 19:20:48','Ambulance Driver position at Emirates Aviation Transport.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Ambulance Driver with valid licence. 1+ year experience. PhD education required.',NULL,'1+ year','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6462d1-9e45-11f1-86d8-00155d6b2122','JOB-20260822-9398',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Intermodal Driver','Tanzania Haulage','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5de205-9e45-11f1-86d8-00155d6b2122','b0c8f09b-ff59-4c91-ab76-82208f3ff8b1',NULL,'Mwanza, Tanzania',13,0,13,'2026-09-14',NULL,'2026-08-22 19:20:48','Intermodal Driver position at Tanzania Haulage.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Intermodal Driver with valid licence. 3+ years experience. PhD education required.',NULL,'3+ years','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f649ed5-9e45-11f1-86d8-00155d6b2122','JOB-20260822-7560',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Oversize Load Driver','Abu Dhabi Shipping','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5d57ac-9e45-11f1-86d8-00155d6b2122','19beb407-d617-4e02-94ca-b7497b5067e1',NULL,'Dar es Salaam, Tanzania',40,0,40,'2026-10-04',NULL,'2026-08-22 19:20:48','Oversize Load Driver position at Abu Dhabi Shipping.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Oversize Load Driver with valid licence. 5+ years experience. Secondary education required.',NULL,'5+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f64d6f9-9e45-11f1-86d8-00155d6b2122','JOB-20260822-9605',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Excavator Operator','Doha Trucking','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f584eb5-9e45-11f1-86d8-00155d6b2122','b9c2182e-a6d4-42f7-bfd9-c9fb1a0cfedc',NULL,'Nairobi, Kenya',38,0,38,'2026-10-20',NULL,'2026-08-22 19:20:48','Excavator Operator position at Doha Trucking.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Excavator Operator with valid licence. 1+ year experience. Master education required.',NULL,'1+ year','Master','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6504e3-9e45-11f1-86d8-00155d6b2122','JOB-20260822-5347',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Executive Driver','Emirates Aviation Transport','8b2d207f-2baa-4fca-a66b-1aaafe081eed','6f5a5138-9e45-11f1-86d8-00155d6b2122','481b4226-8bd2-4b15-8487-115576cbcb7b',NULL,'Riyadh, Saudi Arabia',52,0,52,'2026-09-09',NULL,'2026-08-22 19:20:48','Executive Driver position at Emirates Aviation Transport.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Executive Driver with valid licence. 1+ year experience. Secondary education required.',NULL,'1+ year','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f653b77-9e45-11f1-86d8-00155d6b2122','JOB-20260822-7920',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Refrigerated Trailer Driver','Kenya Express','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5da31b-9e45-11f1-86d8-00155d6b2122','706bc25e-1cf0-488f-91ce-2d5e82b4280e',NULL,'Mwanza, Tanzania',55,0,55,'2026-10-09',NULL,'2026-08-22 19:20:48','Refrigerated Trailer Driver position at Kenya Express.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Refrigerated Trailer Driver with valid licence. 1+ year experience. Secondary education required.',NULL,'1+ year','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6571e3-9e45-11f1-86d8-00155d6b2122','JOB-20260822-3561',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Short-haul Truck Driver','Apex Logistics','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5c9cf0-9e45-11f1-86d8-00155d6b2122','629f5cb2-3da3-4415-b2e1-1b760a45b1ce',NULL,'Abu Dhabi, UAE',66,0,66,'2026-10-10',NULL,'2026-08-22 19:20:48','Short-haul Truck Driver position at Apex Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Short-haul Truck Driver with valid licence. 8+ years experience. Secondary education required.',NULL,'8+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f659d02-9e45-11f1-86d8-00155d6b2122','JOB-20260822-4043',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Hazardous Goods Driver','Mwanza Mining & Earthworks','8c57775c-c98c-4612-8edf-04b7973acb62','6f5efe1c-9e45-11f1-86d8-00155d6b2122','f2413ea1-c7c6-4c9f-9164-1fb963d2250e',NULL,'Manama, Bahrain',78,0,78,'2026-08-28',NULL,'2026-08-22 19:20:48','Hazardous Goods Driver position at Mwanza Mining & Earthworks.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Hazardous Goods Driver with valid licence. 8+ years experience. Bachelor education required.',NULL,'8+ years','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f65d765-9e45-11f1-86d8-00155d6b2122','JOB-20260822-9533',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Intermodal Driver','Kilimo Estates','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5de205-9e45-11f1-86d8-00155d6b2122','3293bfd1-15c6-4d96-b8db-af108c044ec1',NULL,'Nairobi, Kenya',46,0,46,'2026-09-25',NULL,'2026-08-22 19:20:48','Intermodal Driver position at Kilimo Estates.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Intermodal Driver with valid licence. 1+ year experience. Bachelor education required.',NULL,'1+ year','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6606ca-9e45-11f1-86d8-00155d6b2122','JOB-20260822-5539',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Agricultural Equipment Operator','Mwanza Mining & Earthworks','80639f84-3c31-4fb9-b3d6-9af43c050a6e','6f577ea6-9e45-11f1-86d8-00155d6b2122','24f8a7bd-3517-4697-8443-b5c7dbe7dc12',NULL,'Abu Dhabi, UAE',14,0,14,'2026-09-21',NULL,'2026-08-22 19:20:48','Agricultural Equipment Operator position at Mwanza Mining & Earthworks.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Agricultural Equipment Operator with valid licence. 8+ years experience. Bachelor education required.',NULL,'8+ years','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f663065-9e45-11f1-86d8-00155d6b2122','JOB-20260822-9095',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Garbage Truck Driver','Tanzania Haulage','8c57775c-c98c-4612-8edf-04b7973acb62','6f5f35ac-9e45-11f1-86d8-00155d6b2122','0a9c0002-3874-406e-b241-78f2b07daada',NULL,'Doha, Qatar',71,0,71,'2026-09-19',NULL,'2026-08-22 19:20:48','Garbage Truck Driver position at Tanzania Haulage.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Garbage Truck Driver with valid licence. 3+ years experience. Bachelor education required.',NULL,'3+ years','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6661c2-9e45-11f1-86d8-00155d6b2122','JOB-20260822-8859',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Short-haul Delivery Driver','Uganda Logistics','75559e01-87ba-4b2e-a4f7-fcf03805bbf0','6f5b2ae2-9e45-11f1-86d8-00155d6b2122','8b730904-480a-4eb3-9fa0-441a79205486',NULL,'Mombasa, Kenya',73,0,73,'2026-09-10',NULL,'2026-08-22 19:20:48','Short-haul Delivery Driver position at Uganda Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Short-haul Delivery Driver with valid licence. 3+ years experience. PhD education required.',NULL,'3+ years','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f66913e-9e45-11f1-86d8-00155d6b2122','JOB-20260822-7009',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Bulldozer Operator','Mwanza Mining & Earthworks','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f586677-9e45-11f1-86d8-00155d6b2122','51ba2148-b49f-4acb-9eab-5442ffe8bb85',NULL,'Jeddah, Saudi Arabia',32,0,32,'2026-09-07',NULL,'2026-08-22 19:20:48','Bulldozer Operator position at Mwanza Mining & Earthworks.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Bulldozer Operator with valid licence. Entry level experience. Bachelor education required.',NULL,'Entry level','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f66c56d-9e45-11f1-86d8-00155d6b2122','JOB-20260822-8471',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Express Delivery Driver','Uganda Logistics','75559e01-87ba-4b2e-a4f7-fcf03805bbf0','6f5afca1-9e45-11f1-86d8-00155d6b2122','25c2afe9-acc2-41c9-bd35-7822799cf0b4',NULL,'Mwanza, Tanzania',59,0,59,'2026-10-19',NULL,'2026-08-22 19:20:48','Express Delivery Driver position at Uganda Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Express Delivery Driver with valid licence. 1+ year experience. Secondary education required.',NULL,'1+ year','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f66f34c-9e45-11f1-86d8-00155d6b2122','JOB-20260822-1325',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Chauffeur','Red Crescent Medical Services','8b2d207f-2baa-4fca-a66b-1aaafe081eed','6f59ca8c-9e45-11f1-86d8-00155d6b2122','486f68d3-67c1-4131-a945-a033e151e2b7',NULL,'Kuwait City, Kuwait',71,0,71,'2026-10-01',NULL,'2026-08-22 19:20:48','Chauffeur position at Red Crescent Medical Services.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Chauffeur with valid licence. 2+ years experience. PhD education required.',NULL,'2+ years','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f672095-9e45-11f1-86d8-00155d6b2122','JOB-20260822-1216',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Coach Driver','Oasis Freight','944450c8-06ad-4f36-9067-80b0eea22208','6f5e7578-9e45-11f1-86d8-00155d6b2122','6c37800f-7e7a-4284-9593-d4b4b01fc8c2',NULL,'Mwanza, Tanzania',79,0,79,'2026-08-30',NULL,'2026-08-22 19:20:48','Coach Driver position at Oasis Freight.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Coach Driver with valid licence. 2+ years experience. PhD education required.',NULL,'2+ years','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6751f4-9e45-11f1-86d8-00155d6b2122','JOB-20260822-2105',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Airport Shuttle Driver','Abu Dhabi Shipping','944450c8-06ad-4f36-9067-80b0eea22208','6f5e97fe-9e45-11f1-86d8-00155d6b2122','828e41c9-4214-4757-ad27-7d11be1780e6',NULL,'Doha, Qatar',26,0,26,'2026-10-10',NULL,'2026-08-22 19:20:48','Airport Shuttle Driver position at Abu Dhabi Shipping.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Airport Shuttle Driver with valid licence. 5+ years experience. Diploma education required.',NULL,'5+ years','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f699035-9e45-11f1-86d8-00155d6b2122','JOB-20260822-6875',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Local Route Driver','Uganda Logistics','75559e01-87ba-4b2e-a4f7-fcf03805bbf0','6f5b5472-9e45-11f1-86d8-00155d6b2122','7a7bd3a8-7719-4073-ab85-3497538f5423',NULL,'Mwanza, Tanzania',21,0,21,'2026-10-05',NULL,'2026-08-22 19:20:48','Local Route Driver position at Uganda Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Local Route Driver with valid licence. 1+ year experience. Secondary education required.',NULL,'1+ year','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f69c26a-9e45-11f1-86d8-00155d6b2122','JOB-20260822-8064',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Executive Driver','Sunrise Trucking','8b2d207f-2baa-4fca-a66b-1aaafe081eed','6f5a5138-9e45-11f1-86d8-00155d6b2122','62ee1f52-768a-4306-a2fe-a1a7088119da',NULL,'Sharjah, UAE',15,0,15,'2026-10-05',NULL,'2026-08-22 19:20:48','Executive Driver position at Sunrise Trucking.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Executive Driver with valid licence. 5+ years experience. Bachelor education required.',NULL,'5+ years','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f69f8d2-9e45-11f1-86d8-00155d6b2122','JOB-20260822-9694',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Road Roller Operator','Abu Dhabi Shipping','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f58da41-9e45-11f1-86d8-00155d6b2122','113bdc15-c0e9-4400-a382-5d3b5236f8de',NULL,'Jeddah, Saudi Arabia',55,0,55,'2026-09-17',NULL,'2026-08-22 19:20:48','Road Roller Operator position at Abu Dhabi Shipping.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Road Roller Operator with valid licence. 3+ years experience. Diploma education required.',NULL,'3+ years','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6a2aab-9e45-11f1-86d8-00155d6b2122','JOB-20260822-4277',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Garbage Truck Driver','Kenya Express','8c57775c-c98c-4612-8edf-04b7973acb62','6f5f35ac-9e45-11f1-86d8-00155d6b2122','52bf4ecb-4416-4b0f-a140-d45d452b8118',NULL,'Arusha, Tanzania',52,0,52,'2026-09-26',NULL,'2026-08-22 19:20:48','Garbage Truck Driver position at Kenya Express.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Garbage Truck Driver with valid licence. Entry level experience. Diploma education required.',NULL,'Entry level','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6a6327-9e45-11f1-86d8-00155d6b2122','JOB-20260822-2304',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Coach Driver','Apex Logistics','944450c8-06ad-4f36-9067-80b0eea22208','6f5e7578-9e45-11f1-86d8-00155d6b2122','e272029a-0877-4927-8ab2-328416e3db0b',NULL,'Manama, Bahrain',68,0,68,'2026-09-20',NULL,'2026-08-22 19:20:48','Coach Driver position at Apex Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Coach Driver with valid licence. Entry level experience. PhD education required.',NULL,'Entry level','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6d9408-9e45-11f1-86d8-00155d6b2122','JOB-20260822-8691',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Coach Driver','Abu Dhabi Shipping','944450c8-06ad-4f36-9067-80b0eea22208','6f5e7578-9e45-11f1-86d8-00155d6b2122','45247cdf-72f2-4651-a1df-ca47c83366da',NULL,'Kuwait City, Kuwait',62,0,62,'2026-10-20',NULL,'2026-08-22 19:20:48','Coach Driver position at Abu Dhabi Shipping.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Coach Driver with valid licence. 3+ years experience. Secondary education required.',NULL,'3+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6dc03e-9e45-11f1-86d8-00155d6b2122','JOB-20260822-6544',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Long-haul Truck Driver','Crown Transport','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5c8984-9e45-11f1-86d8-00155d6b2122','01557ba3-f810-4d9c-8779-658a2baf926c',NULL,'Mumbai, India',78,0,78,'2026-09-04',NULL,'2026-08-22 19:20:48','Long-haul Truck Driver position at Crown Transport.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Long-haul Truck Driver with valid licence. 2+ years experience. Diploma education required.',NULL,'2+ years','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6de871-9e45-11f1-86d8-00155d6b2122','JOB-20260822-6645',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Flatbed Driver','Uganda Logistics','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5d8241-9e45-11f1-86d8-00155d6b2122','ab218aeb-aedc-4b2f-bd19-c98f0ac3d085',NULL,'Sharjah, UAE',59,0,59,'2026-10-11',NULL,'2026-08-22 19:20:48','Flatbed Driver position at Uganda Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Flatbed Driver with valid licence. 5+ years experience. Diploma education required.',NULL,'5+ years','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6e0ef4-9e45-11f1-86d8-00155d6b2122','JOB-20260822-3594',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Hazardous Goods Driver','Apex Logistics','8c57775c-c98c-4612-8edf-04b7973acb62','6f5efe1c-9e45-11f1-86d8-00155d6b2122','25c2afe9-acc2-41c9-bd35-7822799cf0b4',NULL,'Riyadh, Saudi Arabia',34,0,34,'2026-09-27',NULL,'2026-08-22 19:20:48','Hazardous Goods Driver position at Apex Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Hazardous Goods Driver with valid licence. 1+ year experience. Secondary education required.',NULL,'1+ year','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6e3cbd-9e45-11f1-86d8-00155d6b2122','JOB-20260822-8035',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Farm Machinery Operator','Al-Fahad Logistics','80639f84-3c31-4fb9-b3d6-9af43c050a6e','6f57e8c9-9e45-11f1-86d8-00155d6b2122','52bf4ecb-4416-4b0f-a140-d45d452b8118',NULL,'Muscat, Oman',55,0,55,'2026-10-10',NULL,'2026-08-22 19:20:48','Farm Machinery Operator position at Al-Fahad Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Farm Machinery Operator with valid licence. 3+ years experience. PhD education required.',NULL,'3+ years','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6e64c0-9e45-11f1-86d8-00155d6b2122','JOB-20260822-9395',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Dump Truck Operator','Al-Fahad Logistics','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f582c3a-9e45-11f1-86d8-00155d6b2122','4c15e00e-e2d6-434a-91f7-069bdc40b099',NULL,'Riyadh, Saudi Arabia',43,0,43,'2026-10-11',NULL,'2026-08-22 19:20:48','Dump Truck Operator position at Al-Fahad Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Dump Truck Operator with valid licence. 3+ years experience. PhD education required.',NULL,'3+ years','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6e9bec-9e45-11f1-86d8-00155d6b2122','JOB-20260822-2870',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Oversize Load Driver','Gulf Energy Logistics','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5d57ac-9e45-11f1-86d8-00155d6b2122','10921e49-3c5e-4b4f-82c0-1b47acd148b9',NULL,'Mumbai, India',42,0,42,'2026-09-02',NULL,'2026-08-22 19:20:48','Oversize Load Driver position at Gulf Energy Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Oversize Load Driver with valid licence. 2+ years experience. Bachelor education required.',NULL,'2+ years','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f6ec733-9e45-11f1-86d8-00155d6b2122','JOB-20260822-6166',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Industrial Tugger Operator','Emirates Aviation Transport','7621d4ab-9cb0-4613-a8c1-38c65631df9a','6f5c720c-9e45-11f1-86d8-00155d6b2122','3e0fee8b-c8c3-43cb-9c6d-0b55d4c056d8',NULL,'Sharjah, UAE',65,0,65,'2026-09-26',NULL,'2026-08-22 19:20:48','Industrial Tugger Operator position at Emirates Aviation Transport.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Industrial Tugger Operator with valid licence. 5+ years experience. Master education required.',NULL,'5+ years','Master','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7011db-9e45-11f1-86d8-00155d6b2122','JOB-20260822-2220',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Plant Driver','Kenya Express','80639f84-3c31-4fb9-b3d6-9af43c050a6e','6f580afa-9e45-11f1-86d8-00155d6b2122','8545c6a4-c2dd-4546-b4d1-b500ce837317',NULL,'Arusha, Tanzania',37,0,37,'2026-10-21',NULL,'2026-08-22 19:20:48','Plant Driver position at Kenya Express.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Plant Driver with valid licence. 2+ years experience. Diploma education required.',NULL,'2+ years','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7041d7-9e45-11f1-86d8-00155d6b2122','JOB-20260822-2604',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Dump Truck Operator','Express Courier TZ','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f582c3a-9e45-11f1-86d8-00155d6b2122','213ab05d-f102-4f42-95b0-9e86fba79ce8',NULL,'Dubai, UAE',31,0,31,'2026-09-08',NULL,'2026-08-22 19:20:48','Dump Truck Operator position at Express Courier TZ.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Dump Truck Operator with valid licence. 3+ years experience. Secondary education required.',NULL,'3+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7075d9-9e45-11f1-86d8-00155d6b2122','JOB-20260822-6360',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Dump Truck Operator','Kenya Express','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f582c3a-9e45-11f1-86d8-00155d6b2122','8f34ee80-2caa-4079-8628-4e671204ccbf',NULL,'Riyadh, Saudi Arabia',70,0,70,'2026-10-10',NULL,'2026-08-22 19:20:48','Dump Truck Operator position at Kenya Express.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Dump Truck Operator with valid licence. 3+ years experience. Secondary education required.',NULL,'3+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f709ffd-9e45-11f1-86d8-00155d6b2122','JOB-20260822-3987',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Forklift Operator','Swift Delivery Services','7621d4ab-9cb0-4613-a8c1-38c65631df9a','6f5c085f-9e45-11f1-86d8-00155d6b2122','cc2ff86e-400f-4e75-8107-fe7ecfc643a5',NULL,'Manama, Bahrain',40,0,40,'2026-08-29',NULL,'2026-08-22 19:20:48','Forklift Operator position at Swift Delivery Services.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Forklift Operator with valid licence. 2+ years experience. Secondary education required.',NULL,'2+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f70c818-9e45-11f1-86d8-00155d6b2122','JOB-20260822-857',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Bulldozer Operator','Oasis Freight','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f586677-9e45-11f1-86d8-00155d6b2122','1062ab68-ad30-44b2-83a6-1af12061d0e9',NULL,'Dubai, UAE',61,0,61,'2026-09-23',NULL,'2026-08-22 19:20:48','Bulldozer Operator position at Oasis Freight.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Bulldozer Operator with valid licence. 3+ years experience. Bachelor education required.',NULL,'3+ years','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f70f15e-9e45-11f1-86d8-00155d6b2122','JOB-20260822-2325',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Long-haul Truck Driver','Royal Transports Corp','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5c8984-9e45-11f1-86d8-00155d6b2122','7d4944e5-b57e-4a83-a6a7-4862f7021626',NULL,'Kuwait City, Kuwait',17,0,17,'2026-09-21',NULL,'2026-08-22 19:20:48','Long-haul Truck Driver position at Royal Transports Corp.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Long-haul Truck Driver with valid licence. 2+ years experience. Secondary education required.',NULL,'2+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f713641-9e45-11f1-86d8-00155d6b2122','JOB-20260822-9053',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Bulldozer Operator','Sunrise Trucking','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f586677-9e45-11f1-86d8-00155d6b2122','4c15e00e-e2d6-434a-91f7-069bdc40b099',NULL,'Kampala, Uganda',56,0,56,'2026-08-30',NULL,'2026-08-22 19:20:48','Bulldozer Operator position at Sunrise Trucking.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Bulldozer Operator with valid licence. Entry level experience. Bachelor education required.',NULL,'Entry level','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f716765-9e45-11f1-86d8-00155d6b2122','JOB-20260822-8289',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Dry Van Driver','Oasis Freight','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5dc09d-9e45-11f1-86d8-00155d6b2122','25533d41-14e1-4bb2-9f4b-2fa0e96eb74c',NULL,'Manama, Bahrain',57,0,57,'2026-10-12',NULL,'2026-08-22 19:20:48','Dry Van Driver position at Oasis Freight.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Dry Van Driver with valid licence. 3+ years experience. PhD education required.',NULL,'3+ years','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f719c03-9e45-11f1-86d8-00155d6b2122','JOB-20260822-4289',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Ambulance Driver','Tanzania Haulage','913994b1-2e58-4bb2-a02d-0b0a192c9f59','6f5b7798-9e45-11f1-86d8-00155d6b2122','4cb5cca5-e17c-481e-835c-1984eabb3a56',NULL,'Mombasa, Kenya',26,0,26,'2026-10-17',NULL,'2026-08-22 19:20:48','Ambulance Driver position at Tanzania Haulage.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Ambulance Driver with valid licence. 2+ years experience. Master education required.',NULL,'2+ years','Master','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f71d95b-9e45-11f1-86d8-00155d6b2122','JOB-20260822-6577',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Intercity Bus Driver','East Africa Transport','944450c8-06ad-4f36-9067-80b0eea22208','6f5edd00-9e45-11f1-86d8-00155d6b2122','f9483727-5558-4680-b4de-ac99c7a6bd1f',NULL,'Muscat, Oman',77,0,77,'2026-10-11',NULL,'2026-08-22 19:20:48','Intercity Bus Driver position at East Africa Transport.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Intercity Bus Driver with valid licence. 3+ years experience. PhD education required.',NULL,'3+ years','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f723c71-9e45-11f1-86d8-00155d6b2122','JOB-20260822-19',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Forklift Operator','Apex Logistics','7621d4ab-9cb0-4613-a8c1-38c65631df9a','6f5c085f-9e45-11f1-86d8-00155d6b2122','57009550-8913-4813-90bd-046837bb8d77',NULL,'Nairobi, Kenya',61,0,61,'2026-09-12',NULL,'2026-08-22 19:20:48','Forklift Operator position at Apex Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Forklift Operator with valid licence. 1+ year experience. Secondary education required.',NULL,'1+ year','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f726ba6-9e45-11f1-86d8-00155d6b2122','JOB-20260822-366',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Refrigerated Trailer Driver','Riyadh Fleet','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5da31b-9e45-11f1-86d8-00155d6b2122','5a55e2c2-75cd-488b-941b-4c1417b1df25',NULL,'Arusha, Tanzania',11,0,11,'2026-09-13',NULL,'2026-08-22 19:20:48','Refrigerated Trailer Driver position at Riyadh Fleet.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Refrigerated Trailer Driver with valid licence. 5+ years experience. Secondary education required.',NULL,'5+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f729fb3-9e45-11f1-86d8-00155d6b2122','JOB-20260822-1771',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Warehouse Picker','Dubai Port Services','7621d4ab-9cb0-4613-a8c1-38c65631df9a','6f5c30a0-9e45-11f1-86d8-00155d6b2122','df3b5fcf-b305-4e88-9cec-6e996dbf40f5',NULL,'Riyadh, Saudi Arabia',69,0,69,'2026-09-05',NULL,'2026-08-22 19:20:48','Warehouse Picker position at Dubai Port Services.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Warehouse Picker with valid licence. 5+ years experience. Master education required.',NULL,'5+ years','Master','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f72d1e0-9e45-11f1-86d8-00155d6b2122','JOB-20260822-7759',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Bulldozer Operator','Delta Cargo','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f586677-9e45-11f1-86d8-00155d6b2122','27c06848-d595-42d8-9a15-1c60e8a3d35c',NULL,'Mwanza, Tanzania',62,0,62,'2026-10-05',NULL,'2026-08-22 19:20:48','Bulldozer Operator position at Delta Cargo.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Bulldozer Operator with valid licence. 3+ years experience. Secondary education required.',NULL,'3+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f73116d-9e45-11f1-86d8-00155d6b2122','JOB-20260822-3484',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Dump Truck Operator','Mwanza Mining & Earthworks','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f582c3a-9e45-11f1-86d8-00155d6b2122','4208bae9-900d-4ea4-ba89-dbf9b20e2898',NULL,'Aden, Yemen',72,0,72,'2026-09-23',NULL,'2026-08-22 19:20:48','Dump Truck Operator position at Mwanza Mining & Earthworks.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Dump Truck Operator with valid licence. 5+ years experience. Master education required.',NULL,'5+ years','Master','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f73544c-9e45-11f1-86d8-00155d6b2122','JOB-20260822-4143',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Dump Truck Operator','Doha Trucking','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f582c3a-9e45-11f1-86d8-00155d6b2122','e22d9cc8-4f55-47c8-9bff-f17240c39170',NULL,'Riyadh, Saudi Arabia',32,0,32,'2026-09-02',NULL,'2026-08-22 19:20:48','Dump Truck Operator position at Doha Trucking.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Dump Truck Operator with valid licence. 8+ years experience. PhD education required.',NULL,'8+ years','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f73e014-9e45-11f1-86d8-00155d6b2122','JOB-20260822-262',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Long-haul Truck Driver','Red Crescent Medical Services','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5c8984-9e45-11f1-86d8-00155d6b2122','2eb9fa66-d774-48f5-ae98-7577da8624e1',NULL,'Aden, Yemen',66,0,66,'2026-09-12',NULL,'2026-08-22 19:20:48','Long-haul Truck Driver position at Red Crescent Medical Services.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Long-haul Truck Driver with valid licence. Entry level experience. PhD education required.',NULL,'Entry level','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f742469-9e45-11f1-86d8-00155d6b2122','JOB-20260822-8882',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Crane Operator','Swift Delivery Services','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f5976b2-9e45-11f1-86d8-00155d6b2122','24b5448d-39fe-404c-bedd-eb08ef305986',NULL,'Riyadh, Saudi Arabia',6,0,6,'2026-09-15',NULL,'2026-08-22 19:20:48','Crane Operator position at Swift Delivery Services.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Crane Operator with valid licence. Entry level experience. Diploma education required.',NULL,'Entry level','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f74895e-9e45-11f1-86d8-00155d6b2122','JOB-20260822-3624',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Heavy Haul Driver','Express Courier TZ','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5d30b9-9e45-11f1-86d8-00155d6b2122','5c950a21-811b-44b3-858a-0540e8bf92aa',NULL,'Nairobi, Kenya',24,0,24,'2026-09-06',NULL,'2026-08-22 19:20:48','Heavy Haul Driver position at Express Courier TZ.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Heavy Haul Driver with valid licence. 2+ years experience. PhD education required.',NULL,'2+ years','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f74bbcf-9e45-11f1-86d8-00155d6b2122','JOB-20260822-1477',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Chauffeur','Gulf Energy Logistics','8b2d207f-2baa-4fca-a66b-1aaafe081eed','6f59ca8c-9e45-11f1-86d8-00155d6b2122','e9cf6035-f6e3-4353-8995-02bb9a9fec97',NULL,'Riyadh, Saudi Arabia',29,0,29,'2026-08-28',NULL,'2026-08-22 19:20:48','Chauffeur position at Gulf Energy Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Chauffeur with valid licence. 2+ years experience. Diploma education required.',NULL,'2+ years','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f750d10-9e45-11f1-86d8-00155d6b2122','JOB-20260822-6510',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Road Roller Operator','East Africa Transport','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f58da41-9e45-11f1-86d8-00155d6b2122','68f2566f-d94c-4d20-988f-6c3af62af449',NULL,'Doha, Qatar',46,0,46,'2026-08-28',NULL,'2026-08-22 19:20:48','Road Roller Operator position at East Africa Transport.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Road Roller Operator with valid licence. 2+ years experience. Bachelor education required.',NULL,'2+ years','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f755fb4-9e45-11f1-86d8-00155d6b2122','JOB-20260822-8123',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Local Route Driver','Tanzania Haulage','75559e01-87ba-4b2e-a4f7-fcf03805bbf0','6f5b5472-9e45-11f1-86d8-00155d6b2122','ae9b0d6d-4a5f-4133-aeb6-ea673351436e',NULL,'Muscat, Oman',29,0,29,'2026-09-12',NULL,'2026-08-22 19:20:48','Local Route Driver position at Tanzania Haulage.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Local Route Driver with valid licence. 2+ years experience. Secondary education required.',NULL,'2+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f759239-9e45-11f1-86d8-00155d6b2122','JOB-20260822-1084',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Excavator Operator','Riyadh Fleet','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f584eb5-9e45-11f1-86d8-00155d6b2122','52e22616-8bcd-4d43-b1e6-0ae763844c86',NULL,'Kuwait City, Kuwait',74,0,74,'2026-10-19',NULL,'2026-08-22 19:20:48','Excavator Operator position at Riyadh Fleet.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Excavator Operator with valid licence. 2+ years experience. Bachelor education required.',NULL,'2+ years','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f75c38a-9e45-11f1-86d8-00155d6b2122','JOB-20260822-1050',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Courier','Mwanza Mining & Earthworks','75559e01-87ba-4b2e-a4f7-fcf03805bbf0','6f5a881d-9e45-11f1-86d8-00155d6b2122','5ca3f85e-7fa1-49d3-982b-2f75afe50c6a',NULL,'Riyadh, Saudi Arabia',29,0,29,'2026-10-11',NULL,'2026-08-22 19:20:48','Courier position at Mwanza Mining & Earthworks.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Courier with valid licence. 5+ years experience. Secondary education required.',NULL,'5+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f75f55c-9e45-11f1-86d8-00155d6b2122','JOB-20260822-1998',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Intermodal Driver','Uganda Logistics','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5de205-9e45-11f1-86d8-00155d6b2122','39bbdc67-f6e5-4bed-8a13-bb54d989f1ac',NULL,'Mombasa, Kenya',44,0,44,'2026-10-09',NULL,'2026-08-22 19:20:48','Intermodal Driver position at Uganda Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Intermodal Driver with valid licence. 5+ years experience. Master education required.',NULL,'5+ years','Master','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f762275-9e45-11f1-86d8-00155d6b2122','JOB-20260822-6841',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Short-haul Truck Driver','Royal Transports Corp','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5c9cf0-9e45-11f1-86d8-00155d6b2122','7825ff09-a7e1-4c47-a5d0-0876073293a0',NULL,'Mombasa, Kenya',32,0,32,'2026-09-14',NULL,'2026-08-22 19:20:48','Short-haul Truck Driver position at Royal Transports Corp.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Short-haul Truck Driver with valid licence. 3+ years experience. Secondary education required.',NULL,'3+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7666b6-9e45-11f1-86d8-00155d6b2122','JOB-20260822-8214',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Bulldozer Operator','Express Courier TZ','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f586677-9e45-11f1-86d8-00155d6b2122','b3c69982-a217-4e9e-96cc-f333d2650a9d',NULL,'Dar es Salaam, Tanzania',9,0,9,'2026-10-17',NULL,'2026-08-22 19:20:48','Bulldozer Operator position at Express Courier TZ.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Bulldozer Operator with valid licence. 5+ years experience. Diploma education required.',NULL,'5+ years','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f769ec2-9e45-11f1-86d8-00155d6b2122','JOB-20260822-546',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Interstate Driver','Delta Cargo','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5ccdd2-9e45-11f1-86d8-00155d6b2122','b5f0677c-0f10-4150-afe7-d00aead3b565',NULL,'Mwanza, Tanzania',58,0,58,'2026-10-20',NULL,'2026-08-22 19:20:48','Interstate Driver position at Delta Cargo.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Interstate Driver with valid licence. 3+ years experience. Bachelor education required.',NULL,'3+ years','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f77c483-9e45-11f1-86d8-00155d6b2122','JOB-20260822-8087',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Bulldozer Operator','Abu Dhabi Shipping','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f586677-9e45-11f1-86d8-00155d6b2122','ab75ed01-84f1-435e-a069-0cab15bae2d5',NULL,'Entebbe, Uganda',61,0,61,'2026-09-15',NULL,'2026-08-22 19:20:48','Bulldozer Operator position at Abu Dhabi Shipping.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Bulldozer Operator with valid licence. 2+ years experience. Bachelor education required.',NULL,'2+ years','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f77ff26-9e45-11f1-86d8-00155d6b2122','JOB-20260822-8801',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Oversize Load Driver','Crown Transport','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5d57ac-9e45-11f1-86d8-00155d6b2122','e16b1d1d-e89a-40b1-94d3-d4ae9bb93e1c',NULL,'Doha, Qatar',28,0,28,'2026-10-12',NULL,'2026-08-22 19:20:48','Oversize Load Driver position at Crown Transport.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Oversize Load Driver with valid licence. 8+ years experience. PhD education required.',NULL,'8+ years','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f782a01-9e45-11f1-86d8-00155d6b2122','JOB-20260822-9741',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Farm Machinery Operator','Apex Logistics','80639f84-3c31-4fb9-b3d6-9af43c050a6e','6f57e8c9-9e45-11f1-86d8-00155d6b2122','412c2163-68b8-47ed-8731-efec88c0b482',NULL,'Entebbe, Uganda',43,0,43,'2026-10-21',NULL,'2026-08-22 19:20:48','Farm Machinery Operator position at Apex Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Farm Machinery Operator with valid licence. 5+ years experience. PhD education required.',NULL,'5+ years','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f785e57-9e45-11f1-86d8-00155d6b2122','JOB-20260822-2303',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Concrete Mixer Driver','Dubai Port Services','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f593310-9e45-11f1-86d8-00155d6b2122','638cbde0-ed40-4441-a99f-3fe61327df35',NULL,'Kuwait City, Kuwait',39,0,39,'2026-08-30',NULL,'2026-08-22 19:20:48','Concrete Mixer Driver position at Dubai Port Services.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Concrete Mixer Driver with valid licence. 8+ years experience. Secondary education required.',NULL,'8+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f78930c-9e45-11f1-86d8-00155d6b2122','JOB-20260822-2292',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Garbage Truck Driver','Uganda Logistics','8c57775c-c98c-4612-8edf-04b7973acb62','6f5f35ac-9e45-11f1-86d8-00155d6b2122','a094d288-86e0-479d-871d-46a067176dc6',NULL,'Entebbe, Uganda',11,0,11,'2026-09-14',NULL,'2026-08-22 19:20:48','Garbage Truck Driver position at Uganda Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Garbage Truck Driver with valid licence. 1+ year experience. Bachelor education required.',NULL,'1+ year','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7a61a4-9e45-11f1-86d8-00155d6b2122','JOB-20260822-4552',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Flatbed Driver','Express Courier TZ','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5d8241-9e45-11f1-86d8-00155d6b2122','4cb5cca5-e17c-481e-835c-1984eabb3a56',NULL,'Mumbai, India',39,0,39,'2026-09-01',NULL,'2026-08-22 19:20:48','Flatbed Driver position at Express Courier TZ.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Flatbed Driver with valid licence. 8+ years experience. Diploma education required.',NULL,'8+ years','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7a8559-9e45-11f1-86d8-00155d6b2122','JOB-20260822-5885',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Courier','Kenya Express','75559e01-87ba-4b2e-a4f7-fcf03805bbf0','6f5a881d-9e45-11f1-86d8-00155d6b2122','57c18844-1315-43fa-9273-9c9ff983ebc0',NULL,'Nairobi, Kenya',55,0,55,'2026-10-14',NULL,'2026-08-22 19:20:48','Courier position at Kenya Express.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Courier with valid licence. 5+ years experience. Secondary education required.',NULL,'5+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7aab33-9e45-11f1-86d8-00155d6b2122','JOB-20260822-5767',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Hazardous Goods Driver','PetroChem Logistics','8c57775c-c98c-4612-8edf-04b7973acb62','6f5efe1c-9e45-11f1-86d8-00155d6b2122','03b62818-a3bd-4034-bdaa-d96ca49814d1',NULL,'Kampala, Uganda',80,0,80,'2026-08-28',NULL,'2026-08-22 19:20:48','Hazardous Goods Driver position at PetroChem Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Hazardous Goods Driver with valid licence. 3+ years experience. Diploma education required.',NULL,'3+ years','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7ad5f8-9e45-11f1-86d8-00155d6b2122','JOB-20260822-1183',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Combine Harvester Driver','Tanzania Haulage','80639f84-3c31-4fb9-b3d6-9af43c050a6e','6f579f91-9e45-11f1-86d8-00155d6b2122','9d1d9420-71de-4a56-b36b-a84e1b414849',NULL,'Kampala, Uganda',53,0,53,'2026-09-08',NULL,'2026-08-22 19:20:48','Combine Harvester Driver position at Tanzania Haulage.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Combine Harvester Driver with valid licence. 2+ years experience. Diploma education required.',NULL,'2+ years','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7b1e3c-9e45-11f1-86d8-00155d6b2122','JOB-20260822-8615',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Crane Operator','Crown Transport','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f5976b2-9e45-11f1-86d8-00155d6b2122','60f93196-d8f1-43ff-8069-6db7227ce52a',NULL,'Muscat, Oman',16,0,16,'2026-09-04',NULL,'2026-08-22 19:20:48','Crane Operator position at Crown Transport.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Crane Operator with valid licence. 3+ years experience. Diploma education required.',NULL,'3+ years','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7b4a91-9e45-11f1-86d8-00155d6b2122','JOB-20260822-9525',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Loader','Oasis Freight','7621d4ab-9cb0-4613-a8c1-38c65631df9a','6f5c5709-9e45-11f1-86d8-00155d6b2122','6f5db972-c7ee-4f70-8165-a66bac85c3b0',NULL,'Doha, Qatar',47,0,47,'2026-10-16',NULL,'2026-08-22 19:20:48','Loader position at Oasis Freight.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Loader with valid licence. 2+ years experience. Bachelor education required.',NULL,'2+ years','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7b76c5-9e45-11f1-86d8-00155d6b2122','JOB-20260822-1783',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Combine Harvester Driver','Sunrise Trucking','80639f84-3c31-4fb9-b3d6-9af43c050a6e','6f579f91-9e45-11f1-86d8-00155d6b2122','6384b925-91a3-4a5a-ac2d-b62e9911f489',NULL,'Nairobi, Kenya',80,0,80,'2026-08-30',NULL,'2026-08-22 19:20:48','Combine Harvester Driver position at Sunrise Trucking.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Combine Harvester Driver with valid licence. 8+ years experience. Diploma education required.',NULL,'8+ years','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7ba6db-9e45-11f1-86d8-00155d6b2122','JOB-20260822-339',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Coach Driver','Emirates Aviation Transport','944450c8-06ad-4f36-9067-80b0eea22208','6f5e7578-9e45-11f1-86d8-00155d6b2122','76dbe1e8-595b-487e-9a77-77865fbfc6a6',NULL,'Mumbai, India',46,0,46,'2026-10-14',NULL,'2026-08-22 19:20:48','Coach Driver position at Emirates Aviation Transport.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Coach Driver with valid licence. 8+ years experience. Secondary education required.',NULL,'8+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7bd7bb-9e45-11f1-86d8-00155d6b2122','JOB-20260822-6345',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Concrete Mixer Driver','PetroChem Logistics','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f593310-9e45-11f1-86d8-00155d6b2122','03b62818-a3bd-4034-bdaa-d96ca49814d1',NULL,'Karachi, Pakistan',21,0,21,'2026-08-29',NULL,'2026-08-22 19:20:48','Concrete Mixer Driver position at PetroChem Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Concrete Mixer Driver with valid licence. 8+ years experience. Bachelor education required.',NULL,'8+ years','Bachelor','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7c091a-9e45-11f1-86d8-00155d6b2122','JOB-20260822-708',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Express Delivery Driver','PetroChem Logistics','75559e01-87ba-4b2e-a4f7-fcf03805bbf0','6f5afca1-9e45-11f1-86d8-00155d6b2122','6958771d-cd4c-40db-8d4b-30d48489dc6c',NULL,'Dar es Salaam, Tanzania',5,0,5,'2026-09-19',NULL,'2026-08-22 19:20:48','Express Delivery Driver position at PetroChem Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Express Delivery Driver with valid licence. Entry level experience. Secondary education required.',NULL,'Entry level','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7c350d-9e45-11f1-86d8-00155d6b2122','JOB-20260822-4508',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Flatbed Driver','Oasis Freight','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5d8241-9e45-11f1-86d8-00155d6b2122','39bbdc67-f6e5-4bed-8a13-bb54d989f1ac',NULL,'Muscat, Oman',46,0,46,'2026-09-23',NULL,'2026-08-22 19:20:48','Flatbed Driver position at Oasis Freight.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Flatbed Driver with valid licence. 8+ years experience. PhD education required.',NULL,'8+ years','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7c5d9d-9e45-11f1-86d8-00155d6b2122','JOB-20260822-417',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Combine Harvester Driver','Express Courier TZ','80639f84-3c31-4fb9-b3d6-9af43c050a6e','6f579f91-9e45-11f1-86d8-00155d6b2122','73da5422-beab-4bc3-9e5c-52e890a57cf2',NULL,'Kuwait City, Kuwait',32,0,32,'2026-09-16',NULL,'2026-08-22 19:20:48','Combine Harvester Driver position at Express Courier TZ.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Combine Harvester Driver with valid licence. 1+ year experience. Diploma education required.',NULL,'1+ year','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7c8b88-9e45-11f1-86d8-00155d6b2122','JOB-20260822-8559',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Bulldozer Operator','East Africa Transport','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f586677-9e45-11f1-86d8-00155d6b2122','828e41c9-4214-4757-ad27-7d11be1780e6',NULL,'Aden, Yemen',61,0,61,'2026-09-10',NULL,'2026-08-22 19:20:48','Bulldozer Operator position at East Africa Transport.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Bulldozer Operator with valid licence. 3+ years experience. Secondary education required.',NULL,'3+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7cc378-9e45-11f1-86d8-00155d6b2122','JOB-20260822-1547',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Bus Driver','PetroChem Logistics','944450c8-06ad-4f36-9067-80b0eea22208','6f5e05e3-9e45-11f1-86d8-00155d6b2122','905b9a4d-d58a-461f-a9c8-d53af6d38b79',NULL,'Dar es Salaam, Tanzania',25,0,25,'2026-09-05',NULL,'2026-08-22 19:20:48','Bus Driver position at PetroChem Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Bus Driver with valid licence. 2+ years experience. PhD education required.',NULL,'2+ years','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7cee11-9e45-11f1-86d8-00155d6b2122','JOB-20260822-2058',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Courier','Crown Transport','75559e01-87ba-4b2e-a4f7-fcf03805bbf0','6f5a881d-9e45-11f1-86d8-00155d6b2122','b4db8d43-1777-4831-b37a-4f53b47c6076',NULL,'Mwanza, Tanzania',33,0,33,'2026-09-11',NULL,'2026-08-22 19:20:48','Courier position at Crown Transport.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Courier with valid licence. 2+ years experience. Master education required.',NULL,'2+ years','Master','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7d19c3-9e45-11f1-86d8-00155d6b2122','JOB-20260822-5650',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Class A CDL Driver','Emirates Aviation Transport','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5cb633-9e45-11f1-86d8-00155d6b2122','6f5db972-c7ee-4f70-8165-a66bac85c3b0',NULL,'Aden, Yemen',31,0,31,'2026-09-29',NULL,'2026-08-22 19:20:48','Class A CDL Driver position at Emirates Aviation Transport.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Class A CDL Driver with valid licence. 8+ years experience. PhD education required.',NULL,'8+ years','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7d5e48-9e45-11f1-86d8-00155d6b2122','JOB-20260822-2076',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Short-haul Delivery Driver','Crown Transport','75559e01-87ba-4b2e-a4f7-fcf03805bbf0','6f5b2ae2-9e45-11f1-86d8-00155d6b2122','3b3a2ae0-edbe-4247-ab74-b0966517db55',NULL,'Karachi, Pakistan',57,0,57,'2026-10-14',NULL,'2026-08-22 19:20:48','Short-haul Delivery Driver position at Crown Transport.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Short-haul Delivery Driver with valid licence. 2+ years experience. Diploma education required.',NULL,'2+ years','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7da31d-9e45-11f1-86d8-00155d6b2122','JOB-20260822-3431',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Heavy Equipment Operator','Gulf Energy Logistics','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f599ce0-9e45-11f1-86d8-00155d6b2122','a4e0e9c6-f125-44d1-a5ac-9a83b764cbd5',NULL,'Kampala, Uganda',15,0,15,'2026-10-20',NULL,'2026-08-22 19:20:48','Heavy Equipment Operator position at Gulf Energy Logistics.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Heavy Equipment Operator with valid licence. 3+ years experience. Master education required.',NULL,'3+ years','Master','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7dd1ac-9e45-11f1-86d8-00155d6b2122','JOB-20260822-928',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Chauffeur','Abu Dhabi Shipping','8b2d207f-2baa-4fca-a66b-1aaafe081eed','6f59ca8c-9e45-11f1-86d8-00155d6b2122','49b22767-1121-4c3e-b88e-a8dcf254ce9f',NULL,'Aden, Yemen',36,0,36,'2026-09-26',NULL,'2026-08-22 19:20:48','Chauffeur position at Abu Dhabi Shipping.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Chauffeur with valid licence. 3+ years experience. Master education required.',NULL,'3+ years','Master','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7e09e1-9e45-11f1-86d8-00155d6b2122','JOB-20260822-4348',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Tow Truck Operator','Oasis Freight','8c57775c-c98c-4612-8edf-04b7973acb62','6f5f1b50-9e45-11f1-86d8-00155d6b2122','97063f85-2eff-442e-826a-a056ccb39493',NULL,'Mombasa, Kenya',23,0,23,'2026-10-19',NULL,'2026-08-22 19:20:48','Tow Truck Operator position at Oasis Freight.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Tow Truck Operator with valid licence. 1+ year experience. Diploma education required.',NULL,'1+ year','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7e40dc-9e45-11f1-86d8-00155d6b2122','JOB-20260822-8958',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Dump Truck Operator','Royal Transports Corp','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f582c3a-9e45-11f1-86d8-00155d6b2122','ad0202ae-7810-4814-b803-a4f2223c3ddd',NULL,'Mumbai, India',28,0,28,'2026-09-08',NULL,'2026-08-22 19:20:48','Dump Truck Operator position at Royal Transports Corp.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Dump Truck Operator with valid licence. 1+ year experience. Diploma education required.',NULL,'1+ year','Diploma','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7e7c27-9e45-11f1-86d8-00155d6b2122','JOB-20260822-1744',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Fuel Transport Driver','Royal Transports Corp','472bc31d-f61d-45ec-9c8d-5e9408f74e6f','6f5cfa5a-9e45-11f1-86d8-00155d6b2122','6c37800f-7e7a-4284-9593-d4b4b01fc8c2',NULL,'Entebbe, Uganda',19,0,19,'2026-09-02',NULL,'2026-08-22 19:20:48','Fuel Transport Driver position at Royal Transports Corp.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Fuel Transport Driver with valid licence. 8+ years experience. Secondary education required.',NULL,'8+ years','Secondary','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7eb9ec-9e45-11f1-86d8-00155d6b2122','JOB-20260822-1845',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Combine Harvester Driver','Doha Trucking','80639f84-3c31-4fb9-b3d6-9af43c050a6e','6f579f91-9e45-11f1-86d8-00155d6b2122','fbbcff97-1187-4f49-b066-37fcab8d73c5',NULL,'Kampala, Uganda',27,0,27,'2026-09-10',NULL,'2026-08-22 19:20:48','Combine Harvester Driver position at Doha Trucking.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Combine Harvester Driver with valid licence. 5+ years experience. PhD education required.',NULL,'5+ years','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7f7c0a-9e45-11f1-86d8-00155d6b2122','JOB-20260822-3997',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Bulldozer Operator','Swift Delivery Services','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f586677-9e45-11f1-86d8-00155d6b2122','5c950a21-811b-44b3-858a-0540e8bf92aa',NULL,'Abu Dhabi, UAE',33,0,33,'2026-10-09',NULL,'2026-08-22 19:20:48','Bulldozer Operator position at Swift Delivery Services.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Bulldozer Operator with valid licence. 3+ years experience. Master education required.',NULL,'3+ years','Master','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL),('6f7fbb5f-9e45-11f1-86d8-00155d6b2122','JOB-20260822-4449',NULL,'53ee8d2f-2135-4849-a892-5b8efe79daa9','Excavator Operator','Emirates Aviation Transport','5ceaa43c-109d-4dd6-94b0-2503d8895177','6f584eb5-9e45-11f1-86d8-00155d6b2122','593a742e-2932-494b-a0ac-7c92b3f157dc',NULL,'Mumbai, India',49,0,49,'2026-09-18',NULL,'2026-08-22 19:20:48','Excavator Operator position at Emirates Aviation Transport.','• Ensure vehicle safety\n• Follow routes and schedules\n• Maintain logs','Excavator Operator with valid licence. 1+ year experience. PhD education required.',NULL,'1+ year','PhD','PUBLISHED','2026-08-22 19:20:48','2026-08-22 19:20:48',NULL);
/*!40000 ALTER TABLE `jobs` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `languages`
--

DROP TABLE IF EXISTS `languages`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `languages` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `iso_code` varchar(10) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `sort_order` int DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`),
  UNIQUE KEY `iso_code` (`iso_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `languages`
--

LOCK TABLES `languages` WRITE;
/*!40000 ALTER TABLE `languages` DISABLE KEYS */;
INSERT INTO `languages` VALUES ('19274faa-b707-41da-a01d-18eb09ba89a0','French','fr',1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('2e5f23b8-6772-4c6f-8a32-20ed1ebb5d87','Portuguese','pt',1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('7d83ed2b-a5d2-4e65-be6d-1afb824e7c59','Swahili','sw',1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('9170a647-485d-4ca7-b699-597ae7f99fd9','Arabic','ar',1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('c82d4189-8dec-4bba-a942-97c720a9bc20','German','de',1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('cf717e5e-38c1-4e3f-8cdc-c99e758051f2','English','en',1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('f6727580-13a7-44c5-b788-52d829f0cb80','Spanish','es',1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23');
/*!40000 ALTER TABLE `languages` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `licence_classes`
--

DROP TABLE IF EXISTS `licence_classes`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `licence_classes` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `code` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` varchar(500) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `sort_order` int DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `code` (`code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `licence_classes`
--

LOCK TABLES `licence_classes` WRITE;
/*!40000 ALTER TABLE `licence_classes` DISABLE KEYS */;
INSERT INTO `licence_classes` VALUES ('03190d52-2900-4132-8fe8-ffe88d609696','C','Class C - Heavy Vehicle','Heavy vehicles over 3.5 tons',1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('3cd0a5cb-b720-476e-984d-198a7e009eb0','CE','Class CE - Heavy Articulated','Heavy articulated vehicles',1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('880da60e-77c0-437a-82ab-3ccf1ee60aba','B','Class B - Light Vehicle','Cars and light vehicles under 3.5 tons',1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('a9bc3207-fc40-4297-9ac8-a8d6161012dc','C1','Class C1 - Medium Heavy','Medium heavy vehicles 3.5-7.5 tons',1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('cb403e7c-ad83-459a-ba50-656fdede6252','D','Class D - Bus','Buses and passenger transport',1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('d34b5e1f-fc08-4c06-a945-e568a1cb4ae3','E','Class E - Specialized','Specialized vehicles and equipment',1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('f390cb70-c48b-4cfb-b085-24104f12bfec','A','Class A - Motorcycle','Motorcycles and scooters',1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23');
/*!40000 ALTER TABLE `licence_classes` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `password_reset_tokens`
--

DROP TABLE IF EXISTS `password_reset_tokens`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `password_reset_tokens` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `user_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `token` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `expires_at` datetime NOT NULL,
  `used_at` datetime DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `token` (`token`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `password_reset_tokens_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `password_reset_tokens`
--

LOCK TABLES `password_reset_tokens` WRITE;
/*!40000 ALTER TABLE `password_reset_tokens` DISABLE KEYS */;
/*!40000 ALTER TABLE `password_reset_tokens` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `pending_profile_changes`
--

DROP TABLE IF EXISTS `pending_profile_changes`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `pending_profile_changes` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `user_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `change_type` enum('EMAIL','PHONE') COLLATE utf8mb4_unicode_ci NOT NULL,
  `new_value` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `code` varchar(10) COLLATE utf8mb4_unicode_ci NOT NULL,
  `expires_at` datetime NOT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `pending_profile_changes_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `pending_profile_changes`
--

LOCK TABLES `pending_profile_changes` WRITE;
/*!40000 ALTER TABLE `pending_profile_changes` DISABLE KEYS */;
INSERT INTO `pending_profile_changes` VALUES ('e1b8f30c-b370-420f-8fc5-c977de207371','3a4278d5-91d0-4fbd-8b60-9af45c8170ad','EMAIL','y89620708@gmail.com','564383','2026-08-25 11:44:12','2026-08-25 11:14:12');
/*!40000 ALTER TABLE `pending_profile_changes` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `regions`
--

DROP TABLE IF EXISTS `regions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `regions` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `country_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `code` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `sort_order` int DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `country_id` (`country_id`),
  CONSTRAINT `regions_ibfk_1` FOREIGN KEY (`country_id`) REFERENCES `countries` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `regions`
--

LOCK TABLES `regions` WRITE;
/*!40000 ALTER TABLE `regions` DISABLE KEYS */;
INSERT INTO `regions` VALUES ('068d33d9-af04-410a-9296-753a12d8ebe5','20affd92-a437-47ad-9470-d66ebeaa6fcb','Katavi',NULL,1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('1afd1f09-647b-477e-a48c-927f35458eef','20affd92-a437-47ad-9470-d66ebeaa6fcb','Mwanza',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('2016f2ef-fdee-4776-8f0a-ac6b3916c02f','20affd92-a437-47ad-9470-d66ebeaa6fcb','Zanzibar South',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('28761131-cb82-4e71-8dcf-d78caa53f5d2','20affd92-a437-47ad-9470-d66ebeaa6fcb','Lindi',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('30ee288c-d41a-4874-a442-922f3f73343b','20affd92-a437-47ad-9470-d66ebeaa6fcb','Dar es Salaam',NULL,1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('3d29b74a-41a4-4aa7-87e1-7c34df05fc8c','20affd92-a437-47ad-9470-d66ebeaa6fcb','Simiyu',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('480f5ae5-c4a9-47b8-a01d-25efe0ba479d','20affd92-a437-47ad-9470-d66ebeaa6fcb','Mara',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('5a47d881-716f-43f9-b4ef-6ca76fd40e35','20affd92-a437-47ad-9470-d66ebeaa6fcb','Iringa',NULL,1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('6a5acbaf-b50d-4263-bb26-433ed63f4d3c','20affd92-a437-47ad-9470-d66ebeaa6fcb','Njombe',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('70c14568-f9b0-4171-91ba-fa7a0403d100','20affd92-a437-47ad-9470-d66ebeaa6fcb','Mtwara',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('724a6527-0cda-4fa5-ae72-bad46d1ec808','20affd92-a437-47ad-9470-d66ebeaa6fcb','Kagera',NULL,1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('7771b76c-2c73-46b7-bb76-384eb627c827','20affd92-a437-47ad-9470-d66ebeaa6fcb','Singida',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('8311b341-f4d7-4975-abe4-79aedf45c278','20affd92-a437-47ad-9470-d66ebeaa6fcb','Pwani',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('84a22357-edbc-484a-8578-9c685822cd6f','20affd92-a437-47ad-9470-d66ebeaa6fcb','Pemba North',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('89f52f5c-33f0-4815-83af-92f281063ef6','20affd92-a437-47ad-9470-d66ebeaa6fcb','Kigoma',NULL,1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('921473a9-a82f-4488-88cc-211543802fa3','20affd92-a437-47ad-9470-d66ebeaa6fcb','Songwe',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('9298adf3-3839-4336-905f-9ae4f0740a3f','20affd92-a437-47ad-9470-d66ebeaa6fcb','Morogoro',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('953adaaf-6e66-4e1e-bc6b-17be5b7905ec','20affd92-a437-47ad-9470-d66ebeaa6fcb','Arusha',NULL,1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('a0e1f0cf-740e-4e58-a142-ada7ca6ea807','20affd92-a437-47ad-9470-d66ebeaa6fcb','Manyara',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('b8398e53-ab16-45fc-9f37-79744d894113','20affd92-a437-47ad-9470-d66ebeaa6fcb','Zanzibar North',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('b84a1ceb-3df9-4fb1-9d1c-967ae0b2a1c5','20affd92-a437-47ad-9470-d66ebeaa6fcb','Geita',NULL,1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('b8a2743b-5f3b-4e42-a039-c0c683342756','20affd92-a437-47ad-9470-d66ebeaa6fcb','Pemba South',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('bc0d16c9-57f3-417c-bcd5-eb8282222067','20affd92-a437-47ad-9470-d66ebeaa6fcb','Zanzibar West',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('d1ed93de-5801-4737-a6bf-6a329ecb1d34','20affd92-a437-47ad-9470-d66ebeaa6fcb','Kilimanjaro',NULL,1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('d7985340-dc75-4201-9bf2-185cfe5fc375','20affd92-a437-47ad-9470-d66ebeaa6fcb','Rukwa',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('de1bc289-9a6b-42e8-9af6-220061b84db7','20affd92-a437-47ad-9470-d66ebeaa6fcb','Tabora',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('de1f4b6b-7d5f-4581-9480-0a8a2edad9b8','20affd92-a437-47ad-9470-d66ebeaa6fcb','Tanga',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('e083b2a8-d9ca-4a82-a61f-830f5e1c7786','20affd92-a437-47ad-9470-d66ebeaa6fcb','Shinyanga',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('e1df8eb7-e828-40ae-a144-cf216f8a7f71','20affd92-a437-47ad-9470-d66ebeaa6fcb','Mbeya',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('ea4aea91-a2be-4937-9677-a471a657a081','20affd92-a437-47ad-9470-d66ebeaa6fcb','Dodoma',NULL,1,0,'2026-08-10 09:53:22','2026-08-10 09:53:22'),('ee4713fb-4bb8-4982-aa06-9988820338f6','20affd92-a437-47ad-9470-d66ebeaa6fcb','Ruvuma',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23');
/*!40000 ALTER TABLE `regions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `saved_jobs`
--

DROP TABLE IF EXISTS `saved_jobs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `saved_jobs` (
  `employee_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `job_id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`employee_id`,`job_id`),
  KEY `job_id` (`job_id`),
  CONSTRAINT `saved_jobs_ibfk_1` FOREIGN KEY (`employee_id`) REFERENCES `employee_profiles` (`id`) ON DELETE CASCADE,
  CONSTRAINT `saved_jobs_ibfk_2` FOREIGN KEY (`job_id`) REFERENCES `jobs` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `saved_jobs`
--

LOCK TABLES `saved_jobs` WRITE;
/*!40000 ALTER TABLE `saved_jobs` DISABLE KEYS */;
INSERT INTO `saved_jobs` VALUES ('bcac4c53-3370-4a53-ae16-a33647e50736','6f626181-9e45-11f1-86d8-00155d6b2122'),('bcac4c53-3370-4a53-ae16-a33647e50736','6f62d39a-9e45-11f1-86d8-00155d6b2122');
/*!40000 ALTER TABLE `saved_jobs` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `phone` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `password_hash` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `role` enum('ADMIN','EMPLOYER','EMPLOYEE') COLLATE utf8mb4_unicode_ci NOT NULL,
  `account_status` enum('ACTIVE','INACTIVE','SUSPENDED','DELETED') COLLATE utf8mb4_unicode_ci DEFAULT 'ACTIVE',
  `email_verified` tinyint(1) DEFAULT NULL,
  `phone_verified` tinyint(1) DEFAULT NULL,
  `last_login_at` datetime DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES ('119a61e6-8f2e-4b55-8d16-9c816eae97dd','testcompany@example.com','0712345678','$2b$12$c7JYLagiT4NDJLnu8k/39OS16QNLxMmruy270wkJaUKvWj2.JXFGa','EMPLOYER','ACTIVE',0,0,'2026-08-10 12:58:13','2026-08-10 12:24:23','2026-08-10 12:58:13'),('1d38d714-a9e4-4fbb-9b78-ac8d767dc3e0','testindividual@example.com','0712345679','$2b$12$Xw57VlDdis0v/bDZJKqbM.OE/vTW2dSwe/pOcBxUyVmbJmVkSVAo2','EMPLOYER','ACTIVE',0,0,NULL,'2026-08-10 12:25:15','2026-08-10 12:25:15'),('3a4278d5-91d0-4fbd-8b60-9af45c8170ad','y98620708@gmail.com','+255768146969','$2b$12$w2XFKI.L6jhFs/2vJgD1BeTRHUmZp1wmMwN/tpkUMFr2VSO2uKahq','EMPLOYEE','ACTIVE',1,1,'2026-08-25 11:51:27','2026-08-22 07:24:51','2026-08-25 11:52:47'),('44e89a6b-8b95-4208-8baf-f3394dab7109','testindividual12@example.com','0712225679','$2b$12$.5jWmEVuJkJXQ5bpLHlZquLX9Vf.mXFA4a2iBWy.AIV6vd.crqxMi','EMPLOYER','ACTIVE',0,0,'2026-08-10 12:34:22','2026-08-10 12:32:57','2026-08-10 12:34:22'),('53ee8d2f-2135-4849-a892-5b8efe79daa9','admin@drms.com',NULL,'$2b$12$Tl4GpyzgYnk1.H.ct4/MUed.bUW1p7RoZq0z0NY3YjqmZiGEv2UlS','ADMIN','ACTIVE',1,1,'2026-08-10 09:09:54','2026-08-10 09:08:43','2026-08-10 09:09:54'),('e3a06092-e3a5-40f3-a827-8949fde7b93f','test@example.com',NULL,'$2b$12$rz7ZD0QJysDg8j5259EweO/CRtWqyA1HESRhMCPX3VsKltMCv4ksK','EMPLOYER','ACTIVE',0,0,'2026-08-10 09:06:27','2026-08-10 09:06:15','2026-08-10 09:06:27');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `vehicle_types`
--

DROP TABLE IF EXISTS `vehicle_types`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vehicle_types` (
  `id` char(36) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` varchar(500) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `sort_order` int DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `vehicle_types`
--

LOCK TABLES `vehicle_types` WRITE;
/*!40000 ALTER TABLE `vehicle_types` DISABLE KEYS */;
INSERT INTO `vehicle_types` VALUES ('036b848c-3c8d-4769-aec6-c93320f1411f','Forklift',NULL,1,4,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('175fb643-65e2-468b-916b-1f9f1f2fd23e','Bus',NULL,1,2,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('84e5f3ec-afeb-4dd7-bfeb-ad8cf964916e','Car',NULL,1,0,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('8855045a-c3e1-4064-a89b-8e9db8c447bd','Heavy Equipment',NULL,1,5,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('8f90d1b8-6bd6-41bb-8e70-f5692f0317c6','Motorcycle',NULL,1,3,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('bcac2812-4019-4355-a2a4-34ebcc124cf3','Tanker',NULL,1,6,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('c26a43fa-69c2-462a-822f-8b4947cbab9e','Truck',NULL,1,1,'2026-08-10 09:53:23','2026-08-10 09:53:23'),('e62c344d-fc56-42b3-9bb1-6654f0b3d2ab','Refrigerated',NULL,1,7,'2026-08-10 09:53:23','2026-08-10 09:53:23');
/*!40000 ALTER TABLE `vehicle_types` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-08-26  8:45:24
