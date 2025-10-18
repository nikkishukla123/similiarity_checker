# -*- coding: utf-8 -*-
from flask import Flask, render_template, request, jsonify
from similarity_fixed import DocumentSimilarity
import os

app = Flask(__name__)
similarity_analyzer = DocumentSimilarity()

@app.route('/')
def home():
    return render_template('index_fixed.html')

@app.route('/analyze', methods=['POST'])
def analyze_documents():
    try:
        data = request.get_json()

        text1 = data.get('text1', '')
        text2 = data.get('text2', '')

        if not text1.strip() or not text2.strip():
            return jsonify({
                'error': 'Please provide text in both documents'
            }), 400

        # Analyze similarity
        result = similarity_analyzer.analyze_similarity(text1, text2)

        return jsonify(result)

    except Exception as e:
        return jsonify({
            'error': f'An error occurred: {str(e)}'
        }), 500

@app.route('/example', methods=['GET'])
def load_example():
    """Load example texts for demonstration"""
    example1 = """
    Artificial intelligence is transforming the world of technology.
    Machine learning algorithms can now recognize patterns in data that
    were previously invisible to humans. This technology is being used
    in healthcare, finance, and education to make better decisions.

    Natural language processing allows computers to understand and
    generate human language. This enables applications like chatbots,
    translation services, and sentiment analysis tools that can process
    large amounts of text data efficiently.
    """

    example2 = """
    AI and machine learning are revolutionizing various industries.
    Through advanced algorithms, systems can detect patterns in
    information that humans might miss. These innovations are applied
    in medical fields, banking, and learning institutions to improve
    decision-making processes.

    NLP technology helps machines comprehend and produce human speech.
    This capability powers virtual assistants, language translation,
    and emotion analysis software that can handle vast quantities of
    textual information effectively.
    """

    return jsonify({
        'text1': example1.strip(),
        'text2': example2.strip()
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
