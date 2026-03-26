import os
from datetime import datetime

def save_to_txt(topic, articles):
    if not os.path.exists('data'):
        os.makedirs('data')
        
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"data/{topic}_{timestamp}.txt"
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(f"TOPIC: {topic}\n")
        f.write("="*30 + "\n\n")
        
        for i, article in enumerate(articles, 1):
            f.write(f"SOURCE {i}: {article['url']}\n")
            f.write("-" * 20 + "\n")
            f.write(article['content'])
            f.write("\n\n" + "="*30 + "\n\n")
            
    return filename