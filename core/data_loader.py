import pandas as pd
import re


class DataLoader:
    def __init__(self, csv_path):
        self.csv_path = csv_path
        self.df = None
        self.brands = ['Dior', 'Gucci', 'Chanel', 'Armani', 'Versace',
                       'Tom Ford', 'YSL', 'Hermès', 'Bvlgari', 'Lancôme',
                       'Calvin Klein', 'Givenchy', 'Paco Rabanne', 'Dolce&Gabbana']

    def load(self):
        self.df = pd.read_csv(self.csv_path)
        self.df['Brand'] = self.df['Question'].apply(self._extract_brand)
        return self.df

    def _extract_brand(self, question):
        question_lower = str(question).lower()
        for brand in self.brands:
            if brand.lower() in question_lower:
                return brand
        return 'Unknown'