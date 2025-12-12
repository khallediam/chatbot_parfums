class LanguageHandler:
    def detect(self, text):
        text_lower = text.lower()

        # Arabic detection
        arabic_chars = sum(1 for char in text if '\u0600' <= char <= '\u06FF')
        if arabic_chars > 0:
            return 'ar'

        # French detection
        french_words = ['est', 'quel', 'prix', 'parfum', 'pour', 'bon']
        french_count = sum(1 for word in text_lower.split() if word in french_words)
        if french_count > 2:
            return 'fr'

        # Default to English
        return 'en'

    def translate_intent(self, intent, language):
        # Simple intent translation
        translations = {
            'price': {'en': 'price inquiry', 'fr': 'demande de prix', 'ar': 'استفسار عن السعر'},
            'availability': {'en': 'availability', 'fr': 'disponibilité', 'ar': 'التوفر'},
            'recommendation': {'en': 'recommendation', 'fr': 'recommandation', 'ar': 'توصية'}
        }
        return translations.get(intent, {}).get(language, intent)