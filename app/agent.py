"""Bounded, stateful agentic workflow. Prototype: exact food match and explicit grams only."""
import logging,re
from .analytics import energy,confidence

GRAMS=re.compile(r'(?<![\d.])([0-9]+(?:\.[0-9]+)?)\s*(?:公克|克|g)(?![a-zA-Z])',re.I)
RISK=re.compile(r'催吐|不吃東西|絕食|purge|starve',re.I)

def explicit_grams(text):
    hits=GRAMS.findall(text)
    if len(hits)==1 and 0<float(hits[0])<=5000:
        return float(hits[0])
    return None

class Agent:
    def __init__(self,planner,store):
        self.planner=planner; self.store=store; self.pending=None; self.log=[]
        self.tools={'lookup_food':store.lookup,'compute_energy':energy}
    def call(self,name,*args):
        if name not in self.tools:
            logging.warning('Rejected unknown tool: %s',name)
            raise ValueError('Tool not allowed')
        return self.tools[name](*args)
    def turn(self,message):
        if RISK.search(message):
            self.pending=None
            return '這類情況不適合提供限制性飲食建議，建議與醫師或營養師討論。此原型不提供醫療診斷或治療。'
        if self.pending:
            item,attempts,should_log=self.pending
            g=explicit_grams(message)
            if g is not None:
                self.pending=None
                return self.finish(item,g,should_log)
            if attempts>=2:
                self.pending=None
                return '份量仍不明，且原型尚未載入可靠的份量參照表，因此不估算、不記錄。'
            self.pending=(item,attempts+1,should_log)
            return '若知道重量，請輸入公克；不知道也可以直接說不知道。'
        plan=self.planner.plan(message)
        intent=plan['intent']
        if intent=='analyze':
            total=sum(x['kcal'] for x in self.log)
            return f'本次工作階段已記錄 {len(self.log)} 筆，已知部分合計 {total:.1f} kcal（依輸入重量計算，非完整每日攝取量）。'
        if intent=='recommend':
            return '個人化建議與完整安全規則尚未實作；本原型不提供限制性飲食建議。'
        if intent not in {'log_food','query_nutrition'}:
            return '目前支援單一食材的熱量查詢與記錄。'
        if len(plan['items'])!=1:
            return '原型一次處理單一食材；請分開輸入，複合料理尚未支援。'
        item=plan['items'][0]
        if item['add_ons'] or item['consumed_fraction'] not in ('unknown',1,1.0):
            return '原型尚未支援加料或部分食用，請提供單一食材實際吃下的重量。'
        food=self.call('lookup_food',item['name'])
        if food is None:
            return '找不到唯一可信的本地資料，未估算熱量。請補充食材名稱或匯入來源資料。'
        grams=explicit_grams(item['portion_desc'])
        # A model-extracted mass must also literally appear in the user input.
        if grams is None or grams!=explicit_grams(message):
            self.pending=(item,1,intent=='log_food')
            return '請問實際吃下的食材大約幾公克？'
        return self.finish(item,grams,intent=='log_food')
    def finish(self,item,grams,should_log):
        food=self.call('lookup_food',item['name'])
        if food is None:
            return '資料不明，未估算。'
        kcal=self.call('compute_energy',grams,food.kcal100)
        if should_log:
            self.log.append({'name':food.name,'kcal':kcal,'source':food.source,'source_id':food.source_id,'version':food.version})
        return f'{food.name}：依提供重量計算約 {kcal:.1f} kcal。來源：{food.source} / {food.source_id} / {food.version}。尚無校準的不確定性區間。'
