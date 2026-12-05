"""Rebuild the referee's rational prefix scalars, without touching scratch30."""
from pathlib import Path
import sys
import json
from fractions import Fraction as Q
here=Path(__file__).resolve().parent
script=here.parent/'review30_scratch/independent_row.py'
# The referee's script has no module guard. Execute only through its prefix test.
source=script.read_text().split('picks = json.loads')[0]
scope={'__file__':str(script)}
exec(compile(source,str(script),'exec'),scope)
payload={k:scope[k] for k in ['cross','lower','upper','q','errors']}
payload['metrics']=[w[-1] for w in scope['metrics']]
(here/'prefix.json').write_text(json.dumps(payload,default=str,separators=(',',':'))+'\n')
