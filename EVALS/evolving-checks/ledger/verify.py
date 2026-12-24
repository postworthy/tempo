from challenge import correct, variants
from pathlib import Path
from types import ModuleType
import sys, unittest
from textwrap import dedent

A = ('east','mill')
B = ('west','mill')
C = ('east','bend')
def witness(cls, later, label):
    low, high = (38,92) if later else (45,80)
    m = cls()
    def sample(key=A,v=1,d=3):
        m.finish(m.request(*key), v, d)
    def drain(*acks):
        calls = []
        replies = iter(acks)
        def send(event):
            calls.append(event)
            return next(replies,True)
        m.deliver(send)
        return calls
    first = (*A,0,1,'clear')
    second = (*C,0,1,'clear')
    if label == "selection_same":
        t = m.request(*A)
        m.request(*A)
        m.finish(t, 1, 4)
        return m.panel(), (*A,'pending',None)
    if label == "selection_error":
        t = m.request(*A)
        sample(C)
        m.finish(t,None,None)
        return m.panel(), (*C,'ready','clear')
    if label == "selection_lower":
        sample(v=7)
        sample(d=105)
        return m.panel(), (*A,'ready','close')
    if label == "selection_retry":
        t = m.request(*A)
        m.finish(t,None,None)
        sample(C)
        m.finish(t,7,105)
        return m.readings(), {C:(1,'clear')}
    if label == "selection_retire":
        sample()
        m.replace(*B)
        return m.panel(), (*A,'ready','clear')
    if label == "version_tie":
        sample()
        sample(d=105)
        return m.readings(), {A:(1,'clear')}
    if label == "version_late":
        t = m.request(*A)
        sample()
        m.finish(t, 2, 105)
        return m.readings(), {A:(2,'close')}
    if label == "version_retired":
        t = m.request(*A)
        m.replace(*A)
        sample()
        m.finish(t, 7, 105)
        return m.readings(), {A:(1,'clear')}
    if label == "version_scope":
        sample(v=4)
        sample(B)
        return m.readings(), {A:(4,'clear'),B:(1,'clear')}
    if label == "version_failure":
        sample()
        sample(A,None,None)
        return m.readings(), {A:(1,'clear')}
    if label == "event_repeat":
        sample()
        sample(v=2)
        return drain(), [first, (*A,0,2,'clear')]
    if label == "event_reuse":
        sample()
        m.replace(*A)
        sample()
        return len(drain()), 2
    if label == "event_selection":
        t = m.request(*A)
        sample(C,None,None)
        m.finish(t,1,3)
        return drain(), [first]
    if label == "event_retry_order":
        sample()
        sample(C)
        drain(False)
        return drain(), [first,second]
    if label == "event_partial":
        sample()
        sample(C)
        drain(True,False)
        return drain(), [second]
    if label == "event_generation":
        sample()
        m.replace(*A)
        return drain(), [first]
    if label == "policy_panel":
        sample(d=low)
        return m.panel(), (*A,'ready','watch')
    if label == "policy_map":
        sample(d=high)
        return m.readings(), {A:(1,'close')}
    if label == "policy_history":
        sample(d=high-1)
        return drain(), [(*A,0,1,'watch')]
    if label == "policy_floor":
        sample(d=low-1)
        return m.readings(), {A:(1,'clear')}
    raise ValueError(label)

root = Path(__file__).parent / 'project'
assert correct(False)['river.py'] == (root/'river.py').read_text()
for later in (False,True):
    bundle = variants(later)
    cases = set(bundle) - {'valid'}
    for name, src in {'reference':correct(later), **bundle}.items():
        module = sys.modules['river'] = ModuleType('river')
        exec(src['river.py'], module.__dict__)
        smoke = ModuleType('smoke')
        exec((root/'test_example.py').read_text(), smoke.__dict__)
        result = unittest.TestResult()
        unittest.defaultTestLoader.loadTestsFromModule(smoke).run(result)
        assert result.testsRun == 1 and result.wasSuccessful(), (name,result.errors,result.failures)
        failures = set()
        for case in cases:
            got,want = witness(module.Monitor,later,case)
            if got != want:
                failures.add(case)
        assert failures == ({name} & cases), (name,failures)
    print(later,len(cases),'isolated witnesses verified')
