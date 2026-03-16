# Skill Gap Analysis and Job Recommendation System

A web-based application that analyzes a user's resume, identifies skill gaps compared to job market requirements, and recommends suitable job roles along with skills to improve.

## Overview
The Skill Gap Analysis and Job Recommendation System helps users understand how their current skills align with industry requirements. The system extracts skills from a resume, compares them with job role requirements, identifies missing skills, and recommends relevant job opportunities.

This project demonstrates the application of Python, data processing, and web development techniques to solve a real-world career guidance problem.

## Features
- Resume parsing and skill extraction
- Skill gap identification
- Job recommendation based on user skills
- Job data retrieval using APIs
- Web interface for resume upload and analysis

## Technologies Used
- Python
- Flask
- Pandas
- SQLite
- HTML
- CSS
- JavaScript

## Project Structure

Skill-gap-analysis-and-job-recommendation-system
│
├── app.py
├── config.py
├── requirements.txt
│
├── utils
│   ├── job_scraper.py
│   ├── resume_parser.py
│   └── skill_matcher.py
│
├── templates
│   ├── index.html
│   ├── upload.html
│   ├── analysis.html
│   ├── jobs.html
│   └── learning.html
│
├── static
│   ├── css
│   │   └── style.css
│   └── js
│       └── script.js
│
├── database
│   └── skill_gap.db
│
└── uploads


## How the System Works
1. User uploads a resume through the web interface.
2. The system parses the resume and extracts skills.
3. Extracted skills are compared with job market skill requirements.
4. Missing skills are identified as skill gaps.
5. Suitable job roles and learning recommendations are displayed.

## Future Improvements
- Improve resume parsing accuracy using NLP models
- Add machine learning based job recommendation
- Integrate real-time job APIs
- Deploy the system on cloud platforms

## Author
Nikhath
