import re


class IntentClassifier:
    def __init__(self):
        self.intents = {
            'price': r'price|سعر|prix|cost|how much|combien|\d+\s*€',
            'availability': r'stock|available|disponible|متوفر|where.*buy|où.*acheter',
            'recommendation': r'recommend|suggest|best|meilleur|pour|لـ|for',
            'notes': r'notes|note|نوتات|arôme|scent',
            'promotion': r'promotion|discount|sale|soldes|عرض|خصم'
        }

    def classify(self, question):
        question_lower = question.lower()
        for intent, pattern in self.intents.items():
            if re.search(pattern, question_lower, re.IGNORECASE):
                return intent
        return 'general'