from datetime import datetime


class ConversationManager:
    def __init__(self):
        self.history = []

    def add(self, user_query, assistant_response, intent, language):
        """Add a conversation turn to history"""
        self.history.append({
            'timestamp': datetime.now().isoformat(),
            'user': user_query,
            'assistant': assistant_response,  # Consistent key name
            'intent': intent,
            'language': language
        })

        # Keep only last 10 conversations
        if len(self.history) > 10:
            self.history = self.history[-10:]

    def get_context(self, last_n=3):
        """Get context from last N conversations"""
        if not self.history:
            return ""

        context = ""
        for conv in self.history[-last_n:]:
            # Safely get values with defaults
            user_msg = conv.get('user', '')
            assistant_msg = conv.get('assistant', '')

            if user_msg and assistant_msg:
                # Truncate long messages
                short_assistant = assistant_msg[:100] + "..." if len(assistant_msg) > 100 else assistant_msg
                context += f"User: {user_msg}\nAssistant: {short_assistant}\n\n"

        return context.strip()

    def clear(self):
        """Clear conversation history"""
        self.history = []

    def get_stats(self):
        """Get conversation statistics"""
        if not self.history:
            return {"total": 0, "languages": {}, "intents": {}}

        stats = {
            "total": len(self.history),
            "languages": {},
            "intents": {},
            "last_timestamp": self.history[-1]['timestamp'] if self.history else None
        }

        for conv in self.history:
            lang = conv.get('language', 'unknown')
            intent = conv.get('intent', 'unknown')

            stats['languages'][lang] = stats['languages'].get(lang, 0) + 1
            stats['intents'][intent] = stats['intents'].get(intent, 0) + 1

        return stats