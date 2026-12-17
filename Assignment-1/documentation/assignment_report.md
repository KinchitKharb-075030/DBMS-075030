# Assignment Report – MongoDB Basics and Data Preparation

**Kinchit Kharb · 075030**

## Introduction
This assignment prepares a clinic appointment database in MongoDB.

## Objectives
Create, relate, describe, clean and query the data.

## Domain
Medical appointments, using sample data for 40 patients, 15 doctors and 150 appointments. See [the data notes](../data/README.md).

## Model, fields and cleaning
- [Relationship model](relationship_model.md)
- [Data dictionary](data_dictionary.md)
- [Cleaning log](cleaning_log.md)

## MongoDB operations
[queries.js](../queries/queries.js) covers insert, filter, projection, sorting, count, date filter and two relationship-aware `$lookup` pipelines. Comments name each operation.

## Evidence
Screenshots are in the [output folder](../output).

## Business Relevance
The queries show upcoming visits and fees earned by each doctor.

## Conclusion
Clean data with valid references gives dependable results.
