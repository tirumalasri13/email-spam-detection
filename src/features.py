import re
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin

class EmailMetadataExtractor(BaseEstimator, TransformerMixin):
    def fit(self, X, y=None):
        return self

    def transform(self, X):
        # Convert input to a Pandas Series if it's a list
        X_series = pd.Series(X) if isinstance(X, list) else X
        
        features = pd.DataFrame()
        features['cap_ratio'] = X_series.apply(lambda x: sum(1 for c in str(x) if c.isupper()) / (len(str(x)) + 1))
        features['url_count'] = X_series.apply(lambda x: len(re.findall(r'http[s]?://', str(x))))
        return features