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
        
        # Initialize translation dictionaries
        self.translations = self._load_translations()
    
    def _load_translations(self):
        """Load multilingual translations"""
        return {
            'en': {  # English
                'greeting': "Hello! I'm MedBot. Describe your symptoms and I'll provide general information.",
                'unknown': "I understand you have health concerns. Could you describe your symptoms in more detail? Examples: 'headache', 'fever', 'cough'",
                'error': "Sorry, I encountered an error. Please try again.",
                'placeholder': "e.g., headache, fever, cough...",
                'send': "Send",
                'disclaimer': "⚠️ For informational purposes only. Consult a doctor for medical advice.",
                'title': "🤖 MedBot MVP",
                'subtitle': "Describe your symptoms",
                'select_language': "Select Language"
            },
            'es': {  # Spanish
                'greeting': "¡Hola! Soy MedBot. Describe tus síntomas y te daré información general.",
                'unknown': "Entiendo que tienes preocupaciones de salud. ¿Podrías describir tus síntomas con más detalle? Ejemplos: 'dolor de cabeza', 'fiebre', 'tos'",
                'error': "Lo siento, encontré un error. Por favor, inténtalo de nuevo.",
                'placeholder': "ej., dolor de cabeza, fiebre, tos...",
                'send': "Enviar",
                'disclaimer': "⚠️ Solo para fines informativos. Consulte a un médico para obtener asesoramiento médico.",
                'title': "🤖 MedBot MVP",
                'subtitle': "Describe tus síntomas",
                'select_language': "Seleccionar Idioma"
            },
            'fr': {  # French
                'greeting': "Bonjour ! Je suis MedBot. Décrivez vos symptômes et je vous fournirai des informations générales.",
                'unknown': "Je comprends que vous avez des préoccupations de santé. Pourriez-vous décrire vos symptômes plus en détail ? Exemples : 'mal de tête', 'fièvre', 'toux'",
                'error': "Désolé, j'ai rencontré une erreur. Veuillez réessayer.",
                'placeholder': "ex., mal de tête, fièvre, toux...",
                'send': "Envoyer",
                'disclaimer': "⚠️ À titre informatif uniquement. Consultez un médecin pour des conseils médicaux.",
                'title': "🤖 MedBot MVP",
                'subtitle': "Décrivez vos symptômes",
                'select_language': "Choisir la langue"
            },
            'de': {  # German
                'greeting': "Hallo! Ich bin MedBot. Beschreiben Sie Ihre Symptome und ich werde allgemeine Informationen bereitstellen.",
                'unknown': "Ich verstehe, dass Sie gesundheitliche Bedenken haben. Könnten Sie Ihre Symptome genauer beschreiben? Beispiele: 'Kopfschmerzen', 'Fieber', 'Husten'",
                'error': "Entschuldigung, es ist ein Fehler aufgetreten. Bitte versuchen Sie es erneut.",
                'placeholder': "z.B., Kopfschmerzen, Fieber, Husten...",
                'send': "Senden",
                'disclaimer': "⚠️ Nur zu Informationszwecken. Konsultieren Sie einen Arzt für medizinische Beratung.",
                'title': "🤖 MedBot MVP",
                'subtitle': "Beschreiben Sie Ihre Symptome",
                'select_language': "Sprache auswählen"
            },
            'zh': {  # Chinese
                'greeting': "你好！我是MedBot。描述您的症状，我会提供一般信息。",
                'unknown': "我理解您有健康方面的担忧。您能更详细地描述您的症状吗？例如：'头痛'、'发烧'、'咳嗽'",
                'error': "抱歉，我遇到了错误。请再试一次。",
                'placeholder': "例如：头痛、发烧、咳嗽...",
                'send': "发送",
                'disclaimer': "⚠️ 仅供参考。请咨询医生获取医疗建议。",
                'title': "🤖 MedBot MVP",
                'subtitle': "描述您的症状",
                'select_language': "选择语言"
            },
            'hi': {  # Hindi
                'greeting': "नमस्ते! मैं MedBot हूं। अपने लक्षणों का वर्णन करें और मैं सामान्य जानकारी प्रदान करूंगा।",
                'unknown': "मैं समझता हूं कि आपको स्वास्थ्य संबंधी चिंताएं हैं। क्या आप अपने लक्षणों को और अधिक विस्तार से वर्णन कर सकते हैं? उदाहरण: 'सिरदर्द', 'बुखार', 'खांसी'",
                'error': "क्षमा करें, मुझे एक त्रुटि का सामना करना पड़ा। कृपया पुनः प्रयास करें।",
                'placeholder': "जैसे, सिरदर्द, बुखार, खांसी...",
                'send': "भेजें",
                'disclaimer': "⚠️ केवल सूचनात्मक उद्देश्यों के लिए। चिकित्सकीय सलाह के लिए डॉक्टर से सलाह लें।",
                'title': "🤖 MedBot MVP",
                'subtitle': "अपने लक्षणों का वर्णन करें",
                'select_language': "भाषा चुनें"
            },
            'ar': {  # Arabic
                'greeting': "مرحبًا! أنا MedBot. صف أعراضك وسأقدم معلومات عامة.",
                'unknown': "أفهم أن لديك مخاوف صحية. هل يمكنك وصف أعراضك بمزيد من التفصيل؟ أمثلة: 'صداع', 'حمى', 'سعال'",
                'error': "عذرًا، واجهت خطأ. يرجى المحاولة مرة أخرى.",
                'placeholder': "مثلاً، صداع، حمى، سعال...",
                'send': "إرسال",
                'disclaimer': "⚠️ للأغراض الإعلامية فقط. استشر طبيبًا للحصول على المشورة الطبية.",
                'title': "🤖 MedBot MVP",
                'subtitle': "صف أعراضك",
                'select_language': "اختر اللغة"
            }
        }
    
    def get_supported_languages(self):
        """Return list of supported languages"""
        return [
            {'code': 'en', 'name': 'English', 'flag': '🇺🇸'},
            {'code': 'es', 'name': 'Español', 'flag': '🇪🇸'},
            {'code': 'fr', 'name': 'Français', 'flag': '🇫🇷'},
            {'code': 'de', 'name': 'Deutsch', 'flag': '🇩🇪'},
            {'code': 'zh', 'name': '中文', 'flag': '🇨🇳'},
            {'code': 'hi', 'name': 'हिन्दी', 'flag': '🇮🇳'},
            {'code': 'ar', 'name': 'العربية', 'flag': '🇸🇦'}
        ]
    
    def translate_text(self, text, language):
        """Translate text to target language"""
        if language == 'en' or language not in self.translations:
            return text
        
        # Simple translation mapping for common medical responses
        translation_map = {
            'common cold': {
                'es': 'resfriado común',
                'fr': 'rhume',
                'de': 'Erkältung',
                'zh': '普通感冒',
                'hi': 'सामान्य सर्दी',
                'ar': 'نزلة برد'
            },
            'flu': {
                'es': 'gripe',
                'fr': 'grippe',
                'de': 'Grippe',
                'zh': '流感',
                'hi': 'फ्लू',
                'ar': 'إنفلونزا'
            },
            'headache': {
                'es': 'dolor de cabeza',
                'fr': 'mal de tête',
                'de': 'Kopfschmerzen',
                'zh': '头痛',
                'hi': 'सिरदर्द',
                'ar': 'صداع'
            },
            'fever': {
                'es': 'fiebre',
                'fr': 'fièvre',
                'de': 'Fieber',
                'zh': '发烧',
                'hi': 'बुखार',
                'ar': 'حمى'
            }
        }
        
        # Try to translate the text
        for key, translations in translation_map.items():
            if key.lower() in text.lower():
                if language in translations:
                    return translations[language]
        
        return text  # Return original if no translation found
    
    def predict(self, user_input, language='en'):
        if self.model is None:
            return {
                'condition': 'unknown',
                'response': self.translations.get(language, self.translations['en'])['error'],
                'confidence': 0,
                'language': language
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
            response = self.translate_text(best_match['responses'][0], language)
            condition = self.translate_text(best_match['tag'], language)
            
            return {
                'condition': condition,
                'response': response,
                'confidence': min(best_score / 5, 1.0),
                'language': language
            }
        else:
            return {
                'condition': 'unknown',
                'response': self.translations.get(language, self.translations['en'])['unknown'],
                'confidence': 0,
                'language': language
            }

# Create bot instance
bot = MedicalBot()