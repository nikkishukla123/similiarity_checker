# -*- coding: utf-8 -*-
import math
import re
from collections import Counter
import string

class DocumentSimilarity:
    def __init__(self):
        self.stop_words = set([
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to',
            'for', 'of', 'with', 'by', 'as', 'is', 'was', 'were', 'be', 'been',
            'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should',
            'this', 'that', 'these', 'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they'
        ])

    def preprocess_text(self, text):
        """Clean and tokenize text"""
        # Convert to lowercase and remove punctuation
        text = text.lower()
        text = text.translate(str.maketrans('', '', string.punctuation))

        # Tokenize into words
        words = re.findall(r'\b\w+\b', text)

        # Remove stop words
        words = [word for word in words if word not in self.stop_words and len(word) > 2]

        return words

    def calculate_tf(self, words):
        """Calculate Term Frequency"""
        word_count = len(words)
        tf_dict = {}

        for word in words:
            tf_dict[word] = tf_dict.get(word, 0) + 1

        # Normalize by document length
        for word in tf_dict:
            tf_dict[word] = tf_dict[word] / word_count

        return tf_dict

    def calculate_idf(self, doc1_words, doc2_words):
        """Calculate Inverse Document Frequency"""
        all_words = set(doc1_words + doc2_words)
        idf_dict = {}
        total_docs = 2

        for word in all_words:
            doc_count = 0
            if word in doc1_words:
                doc_count += 1
            if word in doc2_words:
                doc_count += 1

            # Smooth IDF to avoid division by zero
            idf_dict[word] = math.log((total_docs + 1) / (doc_count + 1)) + 1

        return idf_dict

    def calculate_tfidf(self, tf_dict, idf_dict):
        """Calculate TF-IDF vectors"""
        tfidf_dict = {}

        for word, tf_value in tf_dict.items():
            tfidf_dict[word] = tf_value * idf_dict.get(word, 1)

        return tfidf_dict

    def cosine_similarity(self, vec1, vec2):
        """Calculate cosine similarity between two vectors"""
        # Get all unique words from both vectors
        all_words = set(list(vec1.keys()) + list(vec2.keys()))

        # Create vectors
        v1 = [vec1.get(word, 0) for word in all_words]    
        v2 = [vec2.get(word, 0) for word in all_words]

        # Calculate dot product
        dot_product = sum(a * b for a, b in zip(v1, v2))

        # Calculate magnitudes
        mag1 = math.sqrt(sum(a * a for a in v1))
        mag2 = math.sqrt(sum(b * b for b in v2))

        # Avoid division by zero
        if mag1 == 0 or mag2 == 0:
            return 0

        return dot_product / (mag1 * mag2)

    def jaccard_similarity(self, words1, words2):
        """Calculate Jaccard similarity"""
        set1 = set(words1)
        set2 = set(words2)

        intersection = len(set1.intersection(set2))
        union = len(set1.union(set2))

        if union == 0:
            return 0

        return intersection / union

    def analyze_similarity(self, text1, text2):
        """Main function to analyze similarity between two documents"""
        # Preprocess texts
        words1 = self.preprocess_text(text1)
        words2 = self.preprocess_text(text2)

        # Calculate TF
        tf1 = self.calculate_tf(words1)
        tf2 = self.calculate_tf(words2)

        # Calculate IDF
        idf = self.calculate_idf(words1, words2)

        # Calculate TF-IDF
        tfidf1 = self.calculate_tfidf(tf1, idf)
        tfidf2 = self.calculate_tfidf(tf2, idf)

        # Calculate similarities
        cosine_sim = self.cosine_similarity(tfidf1, tfidf2)
        jaccard_sim = self.jaccard_similarity(words1, words2)

        # Combined similarity (weighted average)
        final_similarity = (cosine_sim * 0.7 + jaccard_sim * 0.3) * 100

        # Get common words
        common_words = list(set(words1).intersection(set(words2)))[:10]

        # Get unique words for each document
        unique_words1 = list(set(words1) - set(words2))[:10]
        unique_words2 = list(set(words2) - set(words1))[:10]

        return {
            'similarity_score': round(final_similarity, 2),
            'cosine_similarity': round(cosine_sim * 100, 2),
            'jaccard_similarity': round(jaccard_sim * 100, 2),
            'word_stats': {
                'doc1_words': len(words1),
                'doc2_words': len(words2),
                'common_words': common_words,
                'unique_words1': unique_words1,
                'unique_words2': unique_words2
            }
        }
