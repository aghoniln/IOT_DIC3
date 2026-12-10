"""Local curated data adapter. No invented nutrition rows ship with this prototype."""
import csv
from dataclasses import dataclass
from pathlib import Path
from math import isfinite

@dataclass(frozen=True)
class Food:
    name: str
    kcal100: float
    source: str
    source_id: str
    version: str

class FoodStore:
    def __init__(self,path):
        self.rows=[]
        with Path(path).open(encoding='utf-8-sig',newline='') as f:
            for row in csv.DictReader(f):
                item=Food(row['name'].strip(),float(row['kcal_per_100g']),row['source'].strip(),row['source_id'].strip(),row['version'].strip())
                if not all((item.name,item.source,item.source_id,item.version)) or not isfinite(item.kcal100) or item.kcal100<0:
                    raise ValueError('Invalid food data or missing provenance')
                self.rows.append(item)
    def lookup(self,name):
        name=name.strip().casefold()
        matches=[f for f in self.rows if f.name.casefold()==name]
        if len(matches)!=1:
            return None
        return matches[0]
