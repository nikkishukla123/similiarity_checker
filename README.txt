# Document Similarity Checker

## Application Overview
This is a Flask-based web application that analyzes the similarity between two text documents using natural language processing techniques. The application provides both a user-friendly web interface and REST API endpoints for document comparison.

## Objective
The main objective of this application is to help users compare two text documents and determine how similar they are to each other. This can be useful for:
- Plagiarism detection
- Content comparison
- Document clustering
- Text analysis tasks

The application calculates similarity using multiple algorithms and provides detailed statistics about the documents being compared.

## How the Code Works

### Architecture
The application consists of:
- **Flask Backend** (`app_fixed.py`): Handles HTTP requests, serves the web interface, and processes API calls
- **Similarity Engine** (`similarity_fixed.py`): Contains the core similarity calculation logic
- **Web Interface** (`templates/index_fixed.html`): HTML template for the user interface
- **Static Assets** (`static/style.css`, `static/script.js`): CSS styling and JavaScript functionality

### Similarity Calculation Process
1. **Text Preprocessing**:
   - Convert text to lowercase
   - Remove punctuation
   - Tokenize into words
   - Remove stop words (common words like "the", "a", "is")
   - Filter words shorter than 3 characters

2. **Feature Extraction**:
   - Calculate Term Frequency (TF) for each document
   - Calculate Inverse Document Frequency (IDF) across both documents
   - Compute TF-IDF vectors for each document

3. **Similarity Algorithms**:
   - **Cosine Similarity**: Measures the cosine of the angle between TF-IDF vectors
   - **Jaccard Similarity**: Calculates intersection over union of word sets
   - **Combined Score**: Weighted average (70% cosine + 30% Jaccard)

4. **Statistics Generation**:
   - Word counts for each document
   - Common words between documents
   - Unique words in each document

## Rules and Logic Used

### Preprocessing Rules
- All text is converted to lowercase for case-insensitive comparison
- Punctuation is removed using Python's string.punctuation
- Stop words are filtered out to focus on meaningful content
- Words must be at least 3 characters long
- Tokenization uses regex pattern `\b\w+\b` for word boundaries

### Similarity Calculation Logic
- **TF Calculation**: Term frequency = (word count in document) / (total words in document)
- **IDF Calculation**: IDF = log((total documents + 1) / (document count containing word + 1)) + 1
- **TF-IDF**: TF-IDF = TF × IDF
- **Cosine Similarity**: dot product of vectors / (magnitude1 × magnitude2)
- **Jaccard Similarity**: |intersection| / |union| of word sets
- **Final Score**: (cosine × 0.7) + (jaccard × 0.3) × 100

### Validation Rules
- Both text fields must contain non-empty content after stripping whitespace
- API requests must be valid JSON with 'text1' and 'text2' fields
- Error responses include appropriate HTTP status codes (400 for bad requests, 500 for server errors)

## Dataset Used
This application does not use any external datasets. It processes user-provided text inputs in real-time. The similarity analysis is performed on-the-fly using the text entered by users through the web interface or API.

## How to Run the Program

### Prerequisites
- Python 3.x installed
- Flask framework (`pip install flask`)

### Installation Steps
1. Navigate to the project directory:
   ```
   cd c:/Users/Nikhil/document_similarity_checker
   ```

2. Install dependencies:
   ```
   pip install flask
   ```

### Running the Application
1. Execute the main application file:
   ```
   python app_fixed.py
   ```

2. The application will start and display:
   ```
   * Running on http://127.0.0.1:5000
   * Running on http://192.168.0.103:5000
   ```

3. Open your web browser and navigate to `http://127.0.0.1:5000`

### Stopping the Application
- Press `Ctrl+C` in the terminal to stop the Flask development server

## Input/Output Samples

### Web Interface Usage
1. Open the application in your browser
2. Enter text in both document input areas
3. Click "Analyze Similarity" button
4. View results showing similarity scores and word statistics

### API Usage Examples

#### Example 1: Identical Documents
**Input:**
```json
POST /analyze
{
  "text1": "Hello world",
  "text2": "Hello world"
}
```

**Output:**
```json
{
  "similarity_score": 100.0,
  "cosine_similarity": 100.0,
  "jaccard_similarity": 100.0,
  "word_stats": {
    "doc1_words": 2,
    "doc2_words": 2,
    "common_words": ["hello", "world"],
    "unique_words1": [],
    "unique_words2": []
  }
}
```

#### Example 2: Different Documents
**Input:**
```json
POST /analyze
{
  "text1": "Machine learning is great",
  "text2": "AI and ML are awesome"
}
```

**Output:**
```json
{
  "similarity_score": 0.0,
  "cosine_similarity": 0.0,
  "jaccard_similarity": 0.0,
  "word_stats": {
    "doc1_words": 3,
    "doc2_words": 2,
    "common_words": [],
    "unique_words1": ["machine", "learning", "great"],
    "unique_words2": ["ai", "ml", "awesome"]
  }
}
```

#### Example 3: Load Sample Texts
**Input:**
```
GET /example
```

**Output:**
```json
{
  "text1": "Artificial intelligence is transforming the world of technology...",
  "text2": "AI and machine learning are revolutionizing various industries..."
}
```

### Error Handling Example
**Input (empty text):**
```json
POST /analyze
{
  "text1": "",
  "text2": "Hello world"
}
```

**Output:**
```json
{
  "error": "Please provide text in both documents"
}
```
(Status Code: 400)

## Screenshots Description
- **Main Interface**: Clean, responsive design with two text areas for document input, an "Analyze" button, and a results section
- **Results Display**: Shows similarity percentages, individual algorithm scores, and detailed word statistics in an organized layout
- **Error Messages**: Clear error notifications when validation fails
- **Loading States**: Visual feedback during analysis processing

## API Endpoints Summary
- `GET /`: Main web interface
- `POST /analyze`: Analyze document similarity (JSON input)
- `GET /example`: Load sample texts for testing
- `GET /static/<file>`: Serve CSS and JavaScript files

## Technologies Used
- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **NLP Processing**: Pure Python implementation (no external NLP libraries)
- **Similarity Algorithms**: Cosine similarity, Jaccard similarity, TF-IDF

## Notes
- This is a development server and should not be used in production
- The application runs in debug mode for development purposes
- All calculations are performed in-memory with no data persistence
- The similarity algorithms are implemented from scratch for educational purposes
