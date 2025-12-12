import requests
import re


class ResponseGenerator:
    def __init__(self, api_key):
        self.api_key = api_key
        self.url = "https://openrouter.ai/api/v1/chat/completions"

    def generate(self, query, context, intent):
        prompt = self._create_prompt(query, context, intent)

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        data = {
            "model": "mistralai/mistral-7b-instruct:free",
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.3,
            "max_tokens": 300
        }

        try:
            response = requests.post(self.url, headers=headers, json=data, timeout=10)
            response.raise_for_status()
            result = response.json()

            # Extract and clean the response
            raw_response = result['choices'][0]['message']['content']
            return self._clean_response(raw_response)

        except Exception as e:
            print(f"Error calling LLM: {e}")
            return self._fallback_response(query, intent)

    def _create_prompt(self, query, context, intent):
        """Create prompt based on intent"""
        intent_prompts = {
            'price': "The user is asking about perfume prices. Provide price information if available. Mention currency (€).",
            'availability': "The user wants to know about stock or where to buy perfumes.",
            'recommendation': "The user wants perfume recommendations. Consider season, occasion, and gender.",
            'notes': "The user is asking about fragrance notes.",
            'promotion': "The user is asking about promotions or discounts.",
            'general': "The user has a general question about perfumes."
        }

        intent_guide = intent_prompts.get(intent, intent_prompts['general'])

        return f"""You are a perfume expert assistant. {intent_guide}

Context from database:
{context}

User question: {query}

Provide a helpful, concise answer. If you don't know something, say so politely."""

    def _clean_response(self, response):
        """Clean up LLM response"""
        # Remove XML/HTML tags
        response = re.sub(r'<[^>]+>', '', response)

        # Remove special tokens
        response = response.replace('<s>', '').replace('</s>', '')
        response = response.replace('[INST]', '').replace('[/INST]', '')

        # Remove extra whitespace
        response = ' '.join(response.split())

        # Ensure it's not empty
        if not response or len(response.strip()) < 5:
            return "I'm sorry, I couldn't generate a proper response. Could you please rephrase your question?"

        return response.strip()

    def _fallback_response(self, query, intent):
        """Fallback response when LLM fails"""
        fallbacks = {
            'price': "I apologize, but I'm having trouble accessing price information right now. Please check the official website or store for current prices.",
            'recommendation': "For personalized perfume recommendations, I suggest considering factors like season, occasion, and your personal preferences. Fresh scents are great for summer!",
            'general': "I'm here to help with perfume questions. Could you please provide more details about what you're looking for?"
        }

        return fallbacks.get(intent, "I'm here to help with perfume questions. Please ask me anything about perfumes!")