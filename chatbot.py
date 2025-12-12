from core.data_loader import DataLoader
from core.intent_classifier import IntentClassifier
from core.vector_search import VectorSearch
from core.response_generator import ResponseGenerator
from core.language_handler import LanguageHandler
from core.conversation_manager import ConversationManager


class PerfumeChatbot:
    def __init__(self, csv_path, api_key):
        self.data_loader = DataLoader(csv_path)
        self.intent_classifier = IntentClassifier()
        self.vector_search = VectorSearch()
        self.response_generator = ResponseGenerator(api_key)
        self.language_handler = LanguageHandler()
        self.conversation_manager = ConversationManager()

        print("Loading perfume database...")
        self.df = self.data_loader.load()

        print("Building search engine...")
        questions = self.df['Question'].tolist()
        self.vector_search.build_index(questions)

        print("✅ Perfume Expert is ready!\n")

    def process(self, query):
        # Get language and intent silently
        language = self.language_handler.detect(query)
        intent = self.intent_classifier.classify(query)

        # Search for relevant info
        search_results = self.vector_search.search(query, k=3)

        # Find best answer
        best_answer = ""
        for result in search_results:
            idx = result['index']
            if idx < len(self.df):
                answer = str(self.df.iloc[idx]['Réponse'])
                # Only use if it's a real answer, not placeholder
                if len(answer) > 10 and '€' in answer:
                    best_answer = answer
                    break

        # Get conversation history
        # Try to get context, but handle if it fails
        try:
            context = self.conversation_manager.get_context()
        except KeyError:
            # If there's a key error, just use empty context
            context = ""

        # Prepare prompt
        if best_answer:
            prompt = f"Context from database: {best_answer}\n\nUser asks: {query}\n\nProvide helpful answer in {language.upper()}."
        else:
            prompt = f"User asks about perfumes: {query}\n\nAs a perfume expert, provide helpful advice in {language.upper()}."

        if context:
            prompt = f"Previous conversation:\n{context}\n\n{prompt}"

        # Generate response
        response = self.response_generator.generate(query, prompt, intent)

        # Save to history
        self.conversation_manager.add(query, response, intent, language)

        return response