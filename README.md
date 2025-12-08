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

## Results Section

### 1. Empirical Findings

The final dashboards and queries revealed several key insights:<br>

•	Long-Term Trends: Pollutants associated with traffic and combustion, such as NO₂ and CO, showed declining trends over the 23-year period, consistent with stricter emissions regulations and improved technology.

•	Seasonality: Ozone (O₃) displayed strong seasonal peaks, with higher values in summer months, supporting the known relationship between heat, sunlight, and ozone formation.

•	Geospatial Variation: Certain states, such as California and Arizona, consistently appeared as higher-pollution regions in geospatial visualizations, while other states showed relatively lower levels.

### 2. Data Engineering Pipeline – Designed Schema
   
#### Data Ingestion – Tools and Applications<br>

•	Source: Historical pollution CSV file (pollution_2000_2023.csv)<br>
•	Ingestion Storage: Amazon S3 bucket (Raw Zone)<br>
•	Metadata Registration: AWS Glue Crawler creating an entry in the Glue Data Catalog<br>

#### Data Storage – Tools and Applications<br>

•	Raw Zone: S3 folder for original CSV uploads
•	Processed Zone: S3 folder processed_data/ containing cleaned CSVs
•	Metadata Store: AWS Glue Data Catalog

#### Data Processing – Tools and Applications
•	ETL Engine: AWS Glue ETL Job (PySpark on serverless Spark)<br>

•	Transformations:<br>
   o	Column renaming from generic (col1, col2) to semantic names (date, state,  
   pollutants)<br>
   o	Column pruning from 28 to 12 attributes<br>
   o	Filtering of invalid/header rows<br>
   
•	Analytics Engine: Amazon Athena for SQL queries on curated data<br>

### Data Consumption – Your App (Tools and Applications)
•	Visualization Tool: Microsoft Power BI (Desktop), connected via exported CSV from Athena results<br>
•	Users: Students, instructors, and potential policymakers interested in long-term, seasonal, and spatial pollution trends<br>

### Model Deployment – Deployable Environment
•	While no machine learning model was deployed, the project demonstrates a deployable analytics environment:<br>

   o	ETL jobs can be scheduled in AWS Glue<br>
   o	Athena tables can be reused by BI tools or APIs<br>
   o	SNS allows operational notifications<br>
   
•	This environment could easily host trained ML models in the future (e.g., forecasting pollution levels).

## Data Visualization – Comprehensive Visualizations
<img width="497" height="280" alt="image" src="https://github.com/user-attachments/assets/53200b12-2f7d-4af9-87d6-f9a30d6230b5" /><br>

This dashboard visualizes long-term pollutant trends, seasonal ozone intensity, traffic-related pollutant correlations, and geospatial pollution hotspots across the United States.<br>

### 1. Long-Term Trends (2000–2023)

The top time-series chart shows pollutant trends for NO₂, SO₂, and O₃:<br>
•	NO₂ (Traffic Emissions) shows a steady decline, reflecting improvements in vehicle emissions technology.<br>
•	SO₂ (Industrial Emissions) also declines gradually over time.<br>
•	O₃ (Ozone) remains relatively stable but increases slightly in recent years, consistent with climate-driven photochemical reactions.<br>

### 2. Traffic Pollutants Correlation (NO₂ vs CO)

The scatter plot reveals:<br>
•	A strong positive correlation between NO₂ and CO, indicating both originate heavily from vehicular emissions.<br>
•	Cities with higher NO₂ levels tend to show proportionally higher CO levels.<br>

### 3. Seasonal Patterns of Ozone

The heatmap indicates:<br>
•	Ozone peaks sharply in summer (June–August) every year.<br>
•	Cooler months show significantly lower ozone concentration.<br>
•	This confirms the known atmospheric chemistry pattern where sunlight increases ozone formation.<br>

### 4. Pollution Hotspots (Geospatial Map)
The map highlights:<br>
•	States in the West and Southwest, particularly California, Nevada, and Arizona, show elevated pollution intensity.<br>
•	More rural northern states show lower concentrations.<br>

### 5. KPI Summary Indicators
The report summarizes:<br>
•	24 total years of data<br>
•	150+ cities analyzed<br>
•	Average national AQI ≈ 39.14, indicating generally moderate long-term pollution levels<br>

These KPIs provide at-a-glance context for understanding dataset scale and pollutant intensity.

## Deployment

•	Backend Deployment:<br>

o	S3 buckets created and configured<br>
o	Glue Crawler and ETL jobs defined and run<br>
o	Athena external tables created and tested<br>

•	Frontend Deployment:<br>
o	Power BI files created with configured visuals<br>
o	SNS topic and subscription configured, tested with sample alerts<br>


## Conclusion
This project successfully implemented a full end-to-end distributed data engineering pipeline for U.S. air pollution data using AWS and Power BI. Starting from raw CSV ingestion into an Amazon S3 Data Lake, the system applied AWS Glue Crawlers and ETL jobs to clean and curate the data, then exposed it to Amazon Athena for serverless SQL analytics. Microsoft Power BI dashboards and AWS SNS alerts formed the visualization and deployment layer, turning technical infrastructure into actionable insights.<br>
The pipeline is scalable, serverless, and modular, reflecting modern best practices in data engineering. It supports detailed temporal, seasonal, and geospatial analysis of key pollutants and can be readily extended to additional datasets or integrated with machine learning models. Future enhancements could include automating job orchestration with AWS Step Functions, integrating real-time streaming via Amazon Kinesis, or deploying predictive models for pollution forecasting.<br>
In summary, the project demonstrates how cloud-native data engineering techniques can be effectively applied in an academic setting to address real-world environmental data challenges.


## Contributions/References

### Contributions

#### •	Sri Venkat Gurramkonda
– led the overall data pipeline design and cloud architecture, configured AWS services such as S3, Glue, and Athena, developed the ETL workflows using PySpark, and created the Power BI dashboards.<br>

#### •	Bharadwaj Gottimukkula 
– contributed by assisting with AWS Glue Crawler configuration, performing data cleaning and quality validation, supporting SQL query development in Athena, and helping document the methodology and results.<br>

#### •	Rohit Kumar Sah 
– worked on building the SNS alerting workflow, contributed to the architecture diagrams and presentation visuals, reviewed analytical insights for accuracy, and assisted with the final report compilation.<br>

Together, the team ensured that all phases of the project—from ingestion and transformation to analytics and visualization—were completed successfully and cohesively.

### References
•	Course lecture materials and AWS documentation (Glue, S3, Athena, SNS)<br>
•	Power BI official documentation for data modeling and visualization<br>
•	Pollution dataset source: (Add exact dataset name / URL / agency here, e.g., “U.S. Environmental Protection Agency – Air Quality data (2000–2023)”)
\












