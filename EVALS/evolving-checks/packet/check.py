from challenge import correct, variants


def load(source):
    mod = {}
    exec(source['relay.py'], mod)
    return mod['transfer']


for later in (False, True):
    k = 17 if later else 12
    a, b = 'N|' + 'a'*k, 'N|' + 'b'*(k-1)
    cases = {
        'recursive': ('L', ['N|%257C']),
        'legacy': ('L', ['L|%25']),
        'adjacent': ('N', ['N|%7C%7C']),
        'spaces': ('L', ['N|a  b']),
        'mixed': ('N', ['L|a+%']),
        'frame': ('N', ['N|a|%']),
        'unsupported': ('L', [a+'+']),
        'priority': ('N', [a,b,a]),
        'oversize': ('L', [b, a+'xx']),
        'expanded': ('N', ['L|'+'x'*(k-2)+'%']),
        'unicode': ('N', [b+'é']),
        'exact': ('L', [a,b,'L|x']),
        'ready': ('L', [a]),
        'debit': ('L', ['N|é']),
        'reserve': ('L', [a,b,'L|cc','N|cc']),
        'alias': ('N', ['L|a+b', 'N|a b']),
        'retry': ('N', ['N|% ']),
        'collapse': ('N', ['X','X']),
        'offset': ('N', ['X','N|a','Y']),
    }
    answers = {
        'recursive': (['L|%7C'], [], 3),
        'legacy': (['L|%25'], [], 3),
        'adjacent': (['N|%7C%7C'], [], 6),
        'spaces': (['L|a++b'], [], 4),
        'mixed': (['N|a %25'], [], 5),
        'frame': ([], [(0,'frame')], 0),
        'unsupported': ([], [(0,'unsupported')], 0),
        'priority': ([a,b], [(2,'repeat')], 2*k-1),
        'oversize': (['L|'+b[2:]], [(1,'wide')], k-1),
        'expanded': ([], [(0,'wide')], 0),
        'unicode': ([], [(0,'wide')], 0),
        'exact': (['L|'+a[2:], 'L|'+b[2:], 'L|x'], [], 2*k),
        'ready': (['L|'+a[2:]], [], k),
        'debit': (['L|é'], [], 2),
        'reserve': (['L|'+a[2:], 'L|'+b[2:]], [(2,'full'), (3,'full')], 2*k-1),
        'alias': (['N|a b'], [(1,'repeat')], 3),
        'retry': ([], [(0,'escape')], 0),
        'collapse': ([], [(0,'version'), (1,'version')], 0),
        'offset': (['N|a'], [(0,'version'), (2,'version')], 1),
    }
    base = load(correct(later))
    funcs = {label: load(src) for label, src in variants(later).items()}
    assert funcs.keys() == cases.keys() | {'valid'}
    for fn in [base, *funcs.values()]:
        assert fn(['L|bin+4'],'N')['sent'] == ['N|bin 4']
    for name,(target,rows) in cases.items():
        sent, errors, used = answers[name]
        expected = dict(sent=sent, retry=[(i,e,rows[i]) for i,e in errors],
                        left=2*k-used, ready=used<=k)
        assert base(rows,target) == expected, name
        diff = [label for label,fn in funcs.items() if fn(rows,target) != expected]
        print(k,name,diff)
        assert diff == [name]
