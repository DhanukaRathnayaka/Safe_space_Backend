import joblib
from processing.data_processor import DataProcessor

class MentalStatePredictor:
    def __init__(self, model_path="models/model.pkl"):
        self.model = joblib.load(model_path)  # Load YOUR existing model
        self.processor = DataProcessor()
    
    def predict(self, text: str) -> dict:
        cleaned_text = self.processor.clean_text(text)
        prediction = self.model.predict([cleaned_text])[0]
        confidence = self.model.predict_proba([cleaned_text]).max()
        return {
            'prediction': prediction,
            'confidence': float(confidence),
            'clean_text': cleaned_text
        }