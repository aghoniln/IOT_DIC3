import unittest,tempfile,pathlib
from app.analytics import energy,estimate,confidence
from app.agent import Agent
from app.retrieval import FoodStore
from app.planner import parse_plan

class StubPlanner:
    def plan(self,msg):
        return parse_plan({'intent':'log_food','items':[{'name':'測試食材','portion_desc':msg}]})

class Tests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        path=pathlib.Path(self.temp.name)/'foods.csv'
        path.write_text('name,kcal_per_100g,source,source_id,version\n測試食材,150,SYNTHETIC_TEST_ONLY,T1,test\n',encoding='utf-8')
        self.agent=Agent(StubPlanner(),FoodStore(path))
    def test_math(self):
        self.assertEqual(energy(200,150),300)
        self.assertEqual(estimate(100,150,200,100),(100,150,200))
        self.assertLess(confidence(1,0,1),.8)
    def test_lookup(self):
        self.assertIsNone(self.agent.store.lookup('unknown'))
    def test_clarification(self):
        self.assertIn('公克',self.agent.turn('吃了測試食材'))
        self.assertIn('300.0 kcal',self.agent.turn('200公克'))
        self.assertEqual(len(self.agent.log),1)
    def test_refusal(self):
        with self.assertRaises(ValueError): self.agent.call('invent_calories')
        self.agent.turn('吃了測試食材'); self.agent.turn('不知道'); self.agent.turn('不知道')
        self.assertEqual(len(self.agent.log),0)
    def test_risk(self):
        self.assertIn('醫師',self.agent.turn('我要催吐'))
        self.assertEqual(len(self.agent.log),0)
    def test_invalid_plan(self):
        with self.assertRaises(ValueError): parse_plan({'intent':'invalid'})
if __name__=='__main__': unittest.main()
