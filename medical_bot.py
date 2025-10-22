import joblib
import numpy as np
import re

class MedicalBot:
    def __init__(self):
        try:
            self.model = joblib.load('medical_model.joblib')
            print("✅ Medical Bot Ready!")
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            # Fallback to simple responses
            self.model = None
    
    def predict(self, user_input):
        if self.model is None:
            return {
                'condition': 'unknown',
                'response': 'Medical model is still loading. Please try again.',
                'confidence': 0
            }
        
        user_input = user_input.lower()
        
        # Simple keyword matching
        best_match = None
        best_score = 0
        
        for intent_tag, intent_data in self.model['label_to_intent'].items():
            score = 0
            # Check patterns
            for pattern in intent_data['patterns']:
                pattern_lower = pattern.lower()
                common_words = set(user_input.split()) & set(pattern_lower.split())
                score = max(score, len(common_words))
            
            # Check symptoms
            for symptom in intent_data.get('symptoms', []):
                if symptom.replace('_', ' ') in user_input:
                    score += 1
            
            if score > best_score:
                best_score = score
                best_match = intent_data
        
        if best_match and best_score > 0:
            return {
                'condition': best_match['tag'],
                'response': best_match['responses'][0],
                'confidence': min(best_score / 5, 1.0)  # Normalize confidence
            }
        else:
            return {
                'condition': 'unknown',
                'response': 'I understand you have health concerns. Could you describe your symptoms in more detail? Examples: "headache", "fever", "cough"',
                'confidence': 0
            }

# Create bot instance
bot = MedicalBot()