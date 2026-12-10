import argparse
from .agent import Agent
from .planner import LLMPlanner
from .retrieval import FoodStore

def main():
    p=argparse.ArgumentParser(); p.add_argument('--data',default='data/foods.csv'); args=p.parse_args()
    agent=Agent(LLMPlanner(),FoodStore(args.data))
    print('DietSense prototype — 輸入 exit 結束；營養資料須自行匯入經查證的來源。')
    while True:
        try:
            msg=input('You: ')
            if msg.strip().lower()=='exit': break
            print('DietSense:',agent.turn(msg))
        except (EOFError,KeyboardInterrupt): break
        except Exception as e: print('本輪無法完成；未輸出估算。',type(e).__name__)
if __name__=='__main__': main()
