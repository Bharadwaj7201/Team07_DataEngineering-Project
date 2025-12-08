### Team-07-Data-Engineering-Project
# 🌤️ US Urban Air Quality Analytics

## Abstract
This project designs and implements an end-to-end serverless data pipeline for analyzing U.S. air pollution data spanning 2000–2023. Using Amazon Web Services (AWS) and Microsoft Power BI, the pipeline ingests raw CSV files into a Data Lake, transforms them into a clean analytical dataset, and exposes the results through interactive dashboards and alert notifications.
The architecture is organized into four phases. 

Phase 1 establishes a Data Lake on Amazon S3 and uses AWS Glue Crawlers to autonomously infer schema and register metadata in the Glue Data Catalog.<br>

Phase 2 implements an ETL process via AWS Glue PySpark jobs, resolving schema issues, selecting relevant variables, and writing a curated dataset into a Processed Zone.<br>

Phase 3 adopts a Data Lakehouse model using Amazon Athena to run SQL queries directly on data stored in S3, avoiding the need for a traditional data warehouse.<br>

Phase 4 connects the curated dataset to Microsoft Power BI for visualization and sets up AWS Simple Notification Service (SNS) to simulate high-pollution alerts.<br>

The final system supports temporal, seasonal, and geospatial analysis of pollutants such as NO₂, SO₂, CO, and O₃, revealing long-term downward trends in some pollutants and strong seasonal effects in ozone concentrations. The project demonstrates how cloud-native, serverless components can be combined to create a scalable, maintainable, and extensible data analytics platform for environmental monitoring and decision support.

## 🛠️ Technologies Used
AWS Services<br>
Amazon S3<br>
AWS Glue (Crawler, ETL, Data Catalog)<br>
Amazon Athena<br>
Amazon SNS<br>

## Tools & Languages
Python / PySpark<br>
SQL<br>
Power BI<br>

## 📁 Repository Structure
<img width="988" height="758" alt="image" src="https://github.com/user-attachments/assets/d251fdd6-eea3-4b93-80d1-5863f7cf28d5" />

## 🚀 Project Overview

This project builds a scalable, automated, and cost-efficient serverless cloud pipeline to:<br>

Analyze trends in pollution over 23 years<br>
Explore seasonal & geospatial pollution patterns<br>
Deliver interactive dashboards<br>
Trigger automated pollution alerts<br>

The solution follows modern Data Lakehouse principles with:<br>

S3 as data lake storage<br>
Glue for ETL + metadata<br>
Athena for SQL analytics<br>
Power BI for reporting<br>
SNS for alerting<br>


## 🧩 Features

| Feature                     | Description                                     |
| --------------------------- | ----------------------------------------------- |
| **Serverless Architecture** | No servers to manage; fully cloud-native        |
| **Metadata Automation**     | Glue Crawler discovers schema & creates catalog |
| **PySpark ETL**             | Cleans and transforms raw data                  |
| **Lakehouse SQL Analytics** | Athena queries directly on S3                   |
| **Power BI Dashboards**     | Visual insights (trends, seasonality, heatmaps) |
| **SNS Alerts**              | High-pollution notifications                    | <br>


## 🧪 How to Run the Pipeline
### 1️⃣ Upload Data to S3<br>
s3://your-bucket/raw/pollution_2000_2023.csv<br>

### 2️⃣ Configure Glue Crawler
Point it to the S3 raw folder<br>
Output to pollution_db<br>

### 3️⃣ Run Glue ETL Job (PySpark)

Fix column names<br>
Remove invalid rows<br>
Select 12 relevant fields<br>
Write processed data to: s3://your-bucket/processed/pollution_clean.csv

### 4️⃣ Query Using Athena

Run SQL queries from analytics/athena_queries.sql.

### 5️⃣ Load Data into Power BI

Connect to Athena or use exported clean CSV

### 6️⃣ Configure SNS Alerts

Create a topic<br>
Subscribe email recipients<br>
Publish sample alerts<br>


## 🏗️ Architecture

Below is the high-level system architecture:
<img width="1024" height="559" alt="image" src="https://github.com/user-attachments/assets/6d7c6c70-4b09-4871-8afa-61c7987a31b3" />



## Methodology 
We follow a pipeline-oriented methodology inspired by CRISP-DM and adapted to a Data Lakehouse context.<br>

### 1. Business Understanding
The core business question is: How can we design a scalable data pipeline that transforms raw pollution measurements into insights on temporal and spatial trends?<br>

Key goals:
•	Enable long-term trend analysis of pollutants such as NO₂, SO₂, CO, and O₃.<br>
•	Provide geospatial views of pollution across U.S. states.<br>
•	Build a pipeline that is maintainable, cost-efficient, and serverless.<br>
•	Demonstrate alerting capability for high-pollution events.<br>

### 2. Data Understanding
The dataset consists of historical pollution measurements collected across multiple locations in the United States between 2000 and 2023. Each record includes:<br>

•	Date of measurement<br>
•	Location attributes (state, county, city)<br>
•	One or more pollutant metrics (e.g., NO₂, CO, O₃, SO₂ means or daily averages)<br>
•	Additional technical columns (e.g., station or address details)<br>

Initially, the CSV file was stored in a local environment and then uploaded into an S3 bucket as pollution_2000_2023.csv. AWS Glue Crawlers were used to scan the file and infer initial schema, revealing issues such as misdetected headers and overly generic column names. These observations informed the design of the ETL logic.

### 3. Data Preparation (ETL)
Data preparation was performed using AWS Glue ETL Jobs with PySpark:<br>

•	Schema Repair: The crawler had labeled columns as col0, col1, etc. A custom mapping in PySpark renamed them to meaningful attributes (date, state, county, city, pollutant metrics).<br>

•	Column Selection: From 28 original columns, a set of 12 relevant fields was selected to focus on high-value analysis and reduce storage and query costs.<br>

•	Row Cleaning: Rows corresponding to header artefacts or invalid entries were filtered out.<br>

•	Curated Output: The cleaned dataset was written to a Processed Zone in S3 (e.g., processed_data/), with headers properly written and consistent types.<br>

### 4. Modeling (Analytics & Data Engineering Design)

Instead of predictive modeling, this project focuses on data engineering and analytical modeling:<br>

•	Data Lakehouse Design: Adopts a separation of storage (S3) and compute (Athena), with the Glue Data Catalog serving as the metadata layer.<br>

•	Athena External Table: An external table pollution_clean was defined over the Processed Zone, assigning precise data types and instructing Athena to skip header lines.<br>

•	Query Patterns: Typical SQL queries included time-based aggregations (by year, month), geospatial aggregations (by state), and pollutant-level comparisons.

### 5. Evaluation

Evaluation focuses on both data quality and pipeline correctness:<br>

•	Manual inspection of sample records confirmed that column headers and values were correctly mapped after ETL.<br>

•	Athena queries returned expected numbers of rows and reasonable ranges for pollutant values.<br>

•	Power BI dashboards were validated by checking whether trends and seasonal patterns aligned with domain expectations (e.g., higher ozone in summer).<br>

•	SNS alerts were tested via manual triggers to ensure notifications are delivered














