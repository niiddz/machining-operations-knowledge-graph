# Machining Operations Knowledge Graph

## Overview

An AI-powered machining knowledge extraction system that retrieves technical information about manufacturing operations such as turning, milling, drilling, grinding, and other CNC processes.

The system searches engineering resources, extracts machining-related information, structures the knowledge, and presents it through a modern web interface.

---

## Features

* Search machining operations
* Automated web retrieval using Tavily Search
* Website scraping using Playwright
* Intelligent text cleaning and chunking
* Semantic reranking of relevant content
* AI-based technical knowledge extraction
* Structured machining database generation
* Interactive React frontend
* JSON and CSV export support

---

## Technology Stack

### Frontend

* React.js
* CSS

### Backend

* Node.js
* Python

### AI & NLP

* Azure OpenAI
* Sentence Transformers

### Data Processing

* Tavily Search API
* Playwright
* Pandas
* NumPy

---

## Project Architecture

User Query

↓

Search & URL Retrieval

↓

Website Scraping

↓

Text Cleaning

↓

Chunking

↓

Semantic Reranking

↓

Knowledge Extraction

↓

Structured JSON Output

↓

Frontend Visualization

---

## Example Searches

* Turning
* Face Milling
* Contour Turning
* Slot Milling
* Surface Grinding
* Gear Hobbing
* Wire EDM

---

## Output Categories

* Machining Parameters
* Tooling Information
* GD&T Information
* Tolerances
* Surface Finish Data

---

## Installation

### Backend

```bash
pip install -r requirements.txt
```

### Frontend

```bash
cd frontend
npm install
npm start
```

---

## Run Project

```bash
node server.js
```

---

## Future Improvements

* Improved machining parameter extraction
* Knowledge graph visualization
* Advanced filtering and categorization
* Engineering standards integration
* Manufacturing recommendation engine

---

## Author

Nidhi Sharma
