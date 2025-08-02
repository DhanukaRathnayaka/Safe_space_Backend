from database.supabase_client import db
from processing.predictor import MentalStatePredictor
from collections import defaultdict

def analyze_user_mental_state(user_id: str):
    # 1. Initialize
    predictor = MentalStatePredictor()
    messages = db.get_user_messages(user_id).data
    
    if not messages:
        print("No messages found for this user")
        return None
    
    # 2. Process all messages collectively
    state_counts = defaultdict(int)
    confidence_sum = 0
    
    for msg in messages:
        result = predictor.predict(msg['message'])
        state_counts[result['prediction']] += 1
        confidence_sum += result['confidence']
    
    # 3. Determine dominant state
    dominant_state = max(state_counts, key=state_counts.get)
    avg_confidence = confidence_sum / len(messages)
    
    # 4. Generate report
    report = {
        "user_id": user_id,
        "total_messages": len(messages),
        "dominant_state": dominant_state,
        "confidence": round(avg_confidence, 2),
        "state_distribution": dict(state_counts),
        "sample_messages": [m['message'] for m in messages[:3]]  # First 3 messages
    }
    
    print("\nFinal Analysis Report:")
    print(f"🧠 Dominant Mental State: {report['dominant_state'].upper()} ({report['confidence']:.0%} confidence)")
    print(f"📊 State Distribution: {report['state_distribution']}")
    print(f"💬 Sample Messages: {report['sample_messages']}")
    
    return report

if __name__ == "__main__":
    user_id = input("Enter user ID to analyze: ")
    analyze_user_mental_state(user_id)