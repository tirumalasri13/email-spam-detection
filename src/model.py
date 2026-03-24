from sklearn.svm import SVC
from sklearn.pipeline import Pipeline, FeatureUnion
from sklearn.feature_extraction.text import TfidfVectorizer
from .features import EmailMetadataExtractor

def build_complex_pipeline():
    combined_features = FeatureUnion([
        ('tfidf', TfidfVectorizer(ngram_range=(1, 2), max_features=2000)),
        ('metadata', EmailMetadataExtractor())
    ])
    return Pipeline([
        ('features', combined_features),
        ('classifier', SVC(kernel='linear', probability=True))
    ])