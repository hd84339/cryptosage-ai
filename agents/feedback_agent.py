from utils.logger import logger
from datetime import datetime

class FeedbackAgent:
    def __init__(self):
        logger.info("Feedback Agent initialized.")

    def evaluate(self, prediction_signal, confidence, last_close, current_close):
        logger.info("Evaluating prediction against real market data...")
        
        actual_direction = "UP" if current_close > last_close else "DOWN"
        correct = (prediction_signal == actual_direction)
        
        result_text = "Correct" if correct else "Incorrect"
        
        if correct:
            logger.success("Prediction evaluation complete (Result: Correct).")
        else:
            logger.error("Prediction evaluation complete (Result: Incorrect).")
            
        print("\n" + "-" * 50)
        print("FEEDBACK EVALUATION")
        print("-" * 50)
        print(f"Prediction:      {prediction_signal}")
        print(f"Actual Movement: {actual_direction}")
        print(f"Previous Close:  {last_close}")
        print(f"Current Close:   {current_close}")
        print(f"Result:          {result_text}")
        print(f"Timestamp:       {datetime.now().isoformat()}")
        print("-" * 50 + "\n")
            
        record = {
            "prediction": prediction_signal,
            "actual": actual_direction,
            "correct": correct,
            "confidence": confidence,
            "last_close": last_close,
            "current_close": current_close,
            "timestamp": datetime.now().isoformat()
        }
        
        return record
