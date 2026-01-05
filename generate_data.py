import pandas as pd
import json
import os

# Paths
CSV_PATH = 'data/study_data.csv'
JSONL_PATH = 'data/training_data.jsonl'

def convert_to_fine_tuning_format():
    if not os.path.exists(CSV_PATH):
        print(f"❌ Error: {CSV_PATH} not found. Please ensure your CSV is in the data folder.")
        return

    # Load CSV
    df = pd.read_csv(CSV_PATH)
    
    # Check if 'topic' and 'explanation' columns exist (Adjust names based on your CSV)
    with open(JSONL_PATH, 'w') as f:
        for _, row in df.iterrows():
            # Format: System instructions + User prompt + AI answer
            neural_line = {
                "messages": [
                    {"role": "system", "content": "You are Octobuddy, a specialized study assistant."},
                    {"role": "user", "content": f"Explain the topic: {row.get('topic', 'General Study')}"},
                    {"role": "assistant", "content": row.get('explanation', 'No data available.')}
                ]
            }
            f.write(json.dumps(neural_line) + '\n')
            
    print(f"✅ Success! Created {JSONL_PATH} with {len(df)} training rows.")

if __name__ == "__main__":
    convert_to_fine_tuning_format()