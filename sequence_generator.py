import json
import os

class SequenceGenerator:
    def __init__(self, counter_file='counter.json'):
        self.counter_file = counter_file
        self._ensure_counter_file()
    
    def _ensure_counter_file(self):
        if not os.path.exists(self.counter_file):
            with open(self.counter_file, 'w') as f:
                json.dump({"counter": 1}, f)
    
    def get_next_id(self):
        with open(self.counter_file, 'r') as f:
            data = json.load(f)
        
        current = data["counter"]
        next_id = f"NZ-{current:04d}"
        
        data["counter"] = current + 1
        with open(self.counter_file, 'w') as f:
            json.dump(data, f)
        
        print(f"生成新ID: {next_id}")
        return next_id
