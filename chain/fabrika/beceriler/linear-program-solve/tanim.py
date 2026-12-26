"""Independent KUDÜS test definition; original implementation was not accessed."""

AD = 'linear-program-solve'

SURUM = '0.1.1'

GOMULU = []

EK_BAGIMLILIK = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Exact rational linear programming with lexicographic optimal tie-break.'

GOVDE = ('# linear-program-solve 0.1.1\n'
 'Original exact rational LP solver, no runtime dependencies (Python fractions). Input '
 '{"c":[integer,...],"A":[[integer,...],...],"b":[integer,...]} n=len(c) 1..8; A 1..16 rows each width n; b '
 'same number rows; all integers -100..100, no bool, no extras. Minimize c dot x under A*x<=b, x>=0. Optimal '
 'result {"status":"optimal","objective":string,"solution":[string,...]} canonical exact rational str(n) or '
 'str(p/q) d>0. If multiple optimal solutions exist choose lexicographically smallest vector among optimal '
 'solutions. Nonnegative x ensures this minimum is attained. Infeasible LP -> '
 '{"status":"infeasible","objective":null,"solution":[]}; unbounded -> '
 '{"status":"unbounded","objective":null,"solution":[]}. Other invalid ValueError. No external executable, '
 'network, filesystem, or extra runtime dependencies. Independent oracle: SymPy 1.14.0 linprog for exact '
 "objective/feasibility and successive constrained coordinate minimizations for ties. Factory's previous "
 'upstream-wheel package is retained separately; this revision reflects an original algorithm using the same '
 'input domain and output schema.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['c', 'A', 'b'],
 'additionalProperties': False,
 'properties': {'c': {'type': 'array',
                      'items': {'type': 'integer', 'minimum': -100, 'maximum': 100},
                      'minItems': 1,
                      'maxItems': 8},
                'A': {'type': 'array',
                      'items': {'type': 'array',
                                'items': {'type': 'integer', 'minimum': -100, 'maximum': 100},
                                'minItems': 1,
                                'maxItems': 8},
                      'minItems': 1,
                      'maxItems': 16},
                'b': {'type': 'array',
                      'items': {'type': 'integer', 'minimum': -100, 'maximum': 100},
                      'minItems': 1,
                      'maxItems': 16}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['status', 'objective', 'solution'],
 'additionalProperties': False,
 'properties': {'status': {'enum': ['optimal', 'infeasible', 'unbounded']},
                'objective': {'anyOf': [{'type': 'string', 'pattern': '^-?[0-9]+(?:/[1-9][0-9]*)?$'},
                                        {'type': 'null'}]},
                'solution': {'type': 'array',
                             'items': {'type': 'string', 'pattern': '^-?[0-9]+(?:/[1-9][0-9]*)?$'},
                             'minItems': 0,
                             'maxItems': 8}}}

BOLUMLER = ['optimal', 'infeasible', 'unbounded', 'tie']

SINIRLAR = ['shape', 'coefficients', 'fields']

UCLAR = ['negative', 'degenerate']

KAPSAM = {'optimal': 'Finite rational optimum.',
 'infeasible': 'Inconsistent constraints.',
 'unbounded': 'Feasible objective unbounded below.',
 'tie': 'Lexicographic optimal ties.',
 'shape': 'Variable and constraint dimensions.',
 'coefficients': 'Integer bounds and types.',
 'fields': 'Required exact object and nested arrays.',
 'negative': 'Negative RHS allowed.',
 'degenerate': 'Redundant constraints, zero rows and singleton feasible sets.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'c-empty'

OGRETI = 'Minimize objective and then each coordinate on optimal face under previous equality constraints.'

KAYNAK = ('Independent pinned SymPy 1.14.0 linprog (stage6 oracle-site only) computes status/objective and successive '
 'coordinate minimizations constrained by exact equalities. Each finite result independently checked for '
 'feasible nonnegative solution, dot product and equality constraints. Small expected outputs manually '
 'calculated and checked against oracle. No runtime dependency.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Independent pinned SymPy 1.14.0 linprog (stage6 oracle-site only) computes status/objective and successive '
 'coordinate minimizations constrained by exact equalities. Each finite result independently checked for '
 'feasible nonnegative solution, dot product and equality constraints. Small expected outputs manually '
 'calculated and checked against oracle. No runtime dependency.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'x<=2, y<=3, sum<=4; x has larger objective weight.\n'
 '\n'
 'Beklenen: {"status":"optimal","objective":"-10","solution":["2","2"]}\n'
 '\n'
 '## rational-unique\n'
 '\n'
 'x<=2/3; negative objective favors upper endpoint.\n'
 '\n'
 'Beklenen: {"status":"optimal","objective":"-2/3","solution":["2/3"]}\n'
 '\n'
 '## two-dimensional-rational\n'
 '\n'
 'Sum inequalities gives 3(x+y)<=7; both tight at unique optimum.\n'
 '\n'
 'Beklenen: {"status":"optimal","objective":"-7/3","solution":["5/3","2/3"]}\n'
 '\n'
 '## tie-bounded\n'
 '\n'
 'Optimal face x+y=4; first-coordinate minimum zero, second then 4.\n'
 '\n'
 'Beklenen: {"status":"optimal","objective":"-4","solution":["0","4"]}\n'
 '\n'
 '## tie-three\n'
 '\n'
 'z=2; x+y>=3, least x=0 then least y=3.\n'
 '\n'
 'Beklenen: {"status":"optimal","objective":"-2","solution":["0","3","2"]}\n'
 '\n'
 '## tie-unbounded-face\n'
 '\n'
 'Every feasible point optimal; least x=0 then least y=2.\n'
 '\n'
 'Beklenen: {"status":"optimal","objective":"0","solution":["0","2"]}\n'
 '\n'
 '## negative-rhs\n'
 '\n'
 'x>=2 gives lower optimum.\n'
 '\n'
 'Beklenen: {"status":"optimal","objective":"2","solution":["2"]}\n'
 '\n'
 '## negative-rhs-two\n'
 '\n'
 'Both lower bounds x=1, y=3/2 attained with positive objective weights.\n'
 '\n'
 'Beklenen: {"status":"optimal","objective":"7/2","solution":["1","3/2"]}\n'
 '\n'
 '## infeasible\n'
 '\n'
 'x+y>=3 and x+y<=2 inconsistent.\n'
 '\n'
 'Beklenen: {"status":"infeasible","objective":null,"solution":[]}\n'
 '\n'
 '## infeasible-zero-row\n'
 '\n'
 '0<=-1 impossible, irrespective of objective direction.\n'
 '\n'
 'Beklenen: {"status":"infeasible","objective":null,"solution":[]}\n'
 '\n'
 '## unbounded\n'
 '\n'
 'Increase x at y=0; objective -x unbounded.\n'
 '\n'
 'Beklenen: {"status":"unbounded","objective":null,"solution":[]}\n'
 '\n'
 '## unbounded-negative-rhs\n'
 '\n'
 'x>=4 and objective -x unbounded.\n'
 '\n'
 'Beklenen: {"status":"unbounded","objective":null,"solution":[]}\n'
 '\n'
 '## redundant-degenerate\n'
 '\n'
 'Redundant active constraints plus vacuous row; unique upper corner.\n'
 '\n'
 'Beklenen: {"status":"optimal","objective":"-2","solution":["1","1"]}\n'
 '\n'
 '## singleton-origin\n'
 '\n'
 'Nonnegative x,y and sum<=0 force origin.\n'
 '\n'
 'Beklenen: {"status":"optimal","objective":"0","solution":["0","0"]}\n'
 '\n'
 '## shape-min\n'
 '\n'
 'One variable, one constraint and coefficient 100.\n'
 '\n'
 'Beklenen: {"status":"optimal","objective":"0","solution":["0"]}\n'
 '\n'
 '## shape-max\n'
 '\n'
 'Eight independent upper bounds duplicated for 16 rows; all ones uniquely minimize negative sum.\n'
 '\n'
 'Beklenen: {"status":"optimal","objective":"-800","solution":["1","1","1","1","1","1","1","1"]}\n'
 '\n'
 '## mathematical-integers\n'
 '\n'
 'Integral JSON number forms accepted; oracle receives corresponding exact integers.\n'
 '\n'
 'Beklenen: {"status":"optimal","objective":"-1/2","solution":["1/2"]}\n'
 '\n'
 '## c-empty\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## c-many\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## A-empty\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## A-many\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## width-short\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## width-long\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## b-short\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## b-long\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## c-low\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## c-high\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## A-low\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## A-high\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## b-low\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## b-high\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## c-bool\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## A-bool\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## b-bool\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## c-fraction\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## A-fraction\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## b-fraction\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## c-string\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## row-type\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-c\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-A\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-b\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## extra\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## root-type\n'
 '\n'
 'Input violates stated contract.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n')

VEKTORLER = [{'id': 'ordinary',
  'case': 'typical',
  'covers': ['optimal'],
  'input': {'c': [-3, -2], 'A': [[1, 1], [1, 0], [0, 1]], 'b': [4, 2, 3]},
  'expected': {'status': 'optimal', 'objective': '-10', 'solution': ['2', '2']},
  'oracle': 'ordinary'},
 {'id': 'rational-unique',
  'case': 'typical',
  'covers': ['optimal'],
  'input': {'c': [-1], 'A': [[3]], 'b': [2]},
  'expected': {'status': 'optimal', 'objective': '-2/3', 'solution': ['2/3']},
  'oracle': 'rational-unique'},
 {'id': 'two-dimensional-rational',
  'case': 'typical',
  'covers': ['optimal'],
  'input': {'c': [-1, -1], 'A': [[2, 1], [1, 2]], 'b': [4, 3]},
  'expected': {'status': 'optimal', 'objective': '-7/3', 'solution': ['5/3', '2/3']},
  'oracle': 'two-dimensional-rational'},
 {'id': 'tie-bounded',
  'case': 'typical',
  'covers': ['tie'],
  'input': {'c': [-1, -1], 'A': [[1, 1]], 'b': [4]},
  'expected': {'status': 'optimal', 'objective': '-4', 'solution': ['0', '4']},
  'oracle': 'tie-bounded'},
 {'id': 'tie-three',
  'case': 'typical',
  'covers': ['tie'],
  'input': {'c': [0, 0, -1], 'A': [[0, 0, 1], [-1, -1, 0]], 'b': [2, -3]},
  'expected': {'status': 'optimal', 'objective': '-2', 'solution': ['0', '3', '2']},
  'oracle': 'tie-three'},
 {'id': 'tie-unbounded-face',
  'case': 'edge',
  'covers': ['tie', 'negative'],
  'input': {'c': [0, 0], 'A': [[-1, -1]], 'b': [-2]},
  'expected': {'status': 'optimal', 'objective': '0', 'solution': ['0', '2']},
  'oracle': 'tie-unbounded-face'},
 {'id': 'negative-rhs',
  'case': 'edge',
  'covers': ['negative'],
  'input': {'c': [1], 'A': [[-1]], 'b': [-2]},
  'expected': {'status': 'optimal', 'objective': '2', 'solution': ['2']},
  'oracle': 'negative-rhs'},
 {'id': 'negative-rhs-two',
  'case': 'edge',
  'covers': ['negative', 'optimal'],
  'input': {'c': [2, 1], 'A': [[-1, 0], [0, -2], [1, 1]], 'b': [-1, -3, 4]},
  'expected': {'status': 'optimal', 'objective': '7/2', 'solution': ['1', '3/2']},
  'oracle': 'negative-rhs-two'},
 {'id': 'infeasible',
  'case': 'typical',
  'covers': ['infeasible'],
  'input': {'c': [1, 1], 'A': [[-1, -1], [1, 1]], 'b': [-3, 2]},
  'expected': {'status': 'infeasible', 'objective': None, 'solution': []},
  'oracle': 'infeasible'},
 {'id': 'infeasible-zero-row',
  'case': 'edge',
  'covers': ['infeasible', 'degenerate'],
  'input': {'c': [-1], 'A': [[0]], 'b': [-1]},
  'expected': {'status': 'infeasible', 'objective': None, 'solution': []},
  'oracle': 'infeasible-zero-row'},
 {'id': 'unbounded',
  'case': 'typical',
  'covers': ['unbounded'],
  'input': {'c': [-1, 0], 'A': [[0, 1]], 'b': [2]},
  'expected': {'status': 'unbounded', 'objective': None, 'solution': []},
  'oracle': 'unbounded'},
 {'id': 'unbounded-negative-rhs',
  'case': 'edge',
  'covers': ['unbounded', 'negative'],
  'input': {'c': [-1], 'A': [[-1]], 'b': [-4]},
  'expected': {'status': 'unbounded', 'objective': None, 'solution': []},
  'oracle': 'unbounded-negative-rhs'},
 {'id': 'redundant-degenerate',
  'case': 'edge',
  'covers': ['degenerate'],
  'input': {'c': [-1, -1], 'A': [[1, 0], [0, 1], [1, 1], [2, 2], [0, 0]], 'b': [1, 1, 2, 4, 0]},
  'expected': {'status': 'optimal', 'objective': '-2', 'solution': ['1', '1']},
  'oracle': 'redundant-degenerate'},
 {'id': 'singleton-origin',
  'case': 'edge',
  'covers': ['degenerate'],
  'input': {'c': [0, 0], 'A': [[1, 1]], 'b': [0]},
  'expected': {'status': 'optimal', 'objective': '0', 'solution': ['0', '0']},
  'oracle': 'singleton-origin'},
 {'id': 'shape-min',
  'case': 'boundary',
  'covers': ['shape', 'coefficients'],
  'input': {'c': [100], 'A': [[100]], 'b': [100]},
  'expected': {'status': 'optimal', 'objective': '0', 'solution': ['0']},
  'oracle': 'shape-min'},
 {'id': 'shape-max',
  'case': 'boundary',
  'covers': ['shape', 'coefficients'],
  'input': {'c': [-100, -100, -100, -100, -100, -100, -100, -100],
            'A': [[100, 0, 0, 0, 0, 0, 0, 0],
                  [0, 100, 0, 0, 0, 0, 0, 0],
                  [0, 0, 100, 0, 0, 0, 0, 0],
                  [0, 0, 0, 100, 0, 0, 0, 0],
                  [0, 0, 0, 0, 100, 0, 0, 0],
                  [0, 0, 0, 0, 0, 100, 0, 0],
                  [0, 0, 0, 0, 0, 0, 100, 0],
                  [0, 0, 0, 0, 0, 0, 0, 100],
                  [100, 0, 0, 0, 0, 0, 0, 0],
                  [0, 100, 0, 0, 0, 0, 0, 0],
                  [0, 0, 100, 0, 0, 0, 0, 0],
                  [0, 0, 0, 100, 0, 0, 0, 0],
                  [0, 0, 0, 0, 100, 0, 0, 0],
                  [0, 0, 0, 0, 0, 100, 0, 0],
                  [0, 0, 0, 0, 0, 0, 100, 0],
                  [0, 0, 0, 0, 0, 0, 0, 100]],
            'b': [100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100]},
  'expected': {'status': 'optimal',
               'objective': '-800',
               'solution': ['1', '1', '1', '1', '1', '1', '1', '1']},
  'oracle': 'shape-max'},
 {'id': 'mathematical-integers',
  'case': 'boundary',
  'covers': ['coefficients'],
  'input': {'c': [-1.0], 'A': [[2.0]], 'b': [1.0]},
  'expected': {'status': 'optimal', 'objective': '-1/2', 'solution': ['1/2']},
  'oracle': 'mathematical-integers'},
 {'id': 'c-empty',
  'case': 'invalid',
  'covers': ['shape'],
  'input': {'c': [], 'A': [[1]], 'b': [1]},
  'oracle': 'sozlesme'},
 {'id': 'c-many',
  'case': 'invalid',
  'covers': ['shape'],
  'input': {'c': [0, 0, 0, 0, 0, 0, 0, 0, 0], 'A': [[0, 0, 0, 0, 0, 0, 0, 0, 0]], 'b': [1]},
  'oracle': 'sozlesme'},
 {'id': 'A-empty',
  'case': 'invalid',
  'covers': ['shape'],
  'input': {'c': [1], 'A': [], 'b': []},
  'oracle': 'sozlesme'},
 {'id': 'A-many',
  'case': 'invalid',
  'covers': ['shape'],
  'input': {'c': [1],
            'A': [[1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1]],
            'b': [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]},
  'oracle': 'sozlesme'},
 {'id': 'width-short',
  'case': 'invalid',
  'covers': ['shape'],
  'input': {'c': [1, 2], 'A': [[1]], 'b': [1]},
  'oracle': 'sozlesme'},
 {'id': 'width-long',
  'case': 'invalid',
  'covers': ['shape'],
  'input': {'c': [1], 'A': [[1, 2]], 'b': [1]},
  'oracle': 'sozlesme'},
 {'id': 'b-short',
  'case': 'invalid',
  'covers': ['shape'],
  'input': {'c': [1], 'A': [[1]], 'b': []},
  'oracle': 'sozlesme'},
 {'id': 'b-long',
  'case': 'invalid',
  'covers': ['shape'],
  'input': {'c': [1], 'A': [[1]], 'b': [1, 2]},
  'oracle': 'sozlesme'},
 {'id': 'c-low',
  'case': 'invalid',
  'covers': ['coefficients'],
  'input': {'c': [-101], 'A': [[1]], 'b': [1]},
  'oracle': 'sozlesme'},
 {'id': 'c-high',
  'case': 'invalid',
  'covers': ['coefficients'],
  'input': {'c': [101], 'A': [[1]], 'b': [1]},
  'oracle': 'sozlesme'},
 {'id': 'A-low',
  'case': 'invalid',
  'covers': ['coefficients'],
  'input': {'c': [1], 'A': [[-101]], 'b': [1]},
  'oracle': 'sozlesme'},
 {'id': 'A-high',
  'case': 'invalid',
  'covers': ['coefficients'],
  'input': {'c': [1], 'A': [[101]], 'b': [1]},
  'oracle': 'sozlesme'},
 {'id': 'b-low',
  'case': 'invalid',
  'covers': ['coefficients'],
  'input': {'c': [1], 'A': [[1]], 'b': [-101]},
  'oracle': 'sozlesme'},
 {'id': 'b-high',
  'case': 'invalid',
  'covers': ['coefficients'],
  'input': {'c': [1], 'A': [[1]], 'b': [101]},
  'oracle': 'sozlesme'},
 {'id': 'c-bool',
  'case': 'invalid',
  'covers': ['fields'],
  'input': {'c': [True], 'A': [[1]], 'b': [1]},
  'oracle': 'sozlesme'},
 {'id': 'A-bool',
  'case': 'invalid',
  'covers': ['fields'],
  'input': {'c': [1], 'A': [[False]], 'b': [1]},
  'oracle': 'sozlesme'},
 {'id': 'b-bool',
  'case': 'invalid',
  'covers': ['fields'],
  'input': {'c': [1], 'A': [[1]], 'b': [True]},
  'oracle': 'sozlesme'},
 {'id': 'c-fraction',
  'case': 'invalid',
  'covers': ['fields'],
  'input': {'c': [0.5], 'A': [[1]], 'b': [1]},
  'oracle': 'sozlesme'},
 {'id': 'A-fraction',
  'case': 'invalid',
  'covers': ['fields'],
  'input': {'c': [1], 'A': [[0.5]], 'b': [1]},
  'oracle': 'sozlesme'},
 {'id': 'b-fraction',
  'case': 'invalid',
  'covers': ['fields'],
  'input': {'c': [1], 'A': [[1]], 'b': [0.5]},
  'oracle': 'sozlesme'},
 {'id': 'c-string',
  'case': 'invalid',
  'covers': ['fields'],
  'input': {'c': ['1'], 'A': [[1]], 'b': [1]},
  'oracle': 'sozlesme'},
 {'id': 'row-type',
  'case': 'invalid',
  'covers': ['fields'],
  'input': {'c': [1], 'A': [1], 'b': [1]},
  'oracle': 'sozlesme'},
 {'id': 'missing-c',
  'case': 'invalid',
  'covers': ['fields'],
  'input': {'A': [[1]], 'b': [1]},
  'oracle': 'sozlesme'},
 {'id': 'missing-A',
  'case': 'invalid',
  'covers': ['fields'],
  'input': {'c': [1], 'b': [1]},
  'oracle': 'sozlesme'},
 {'id': 'missing-b',
  'case': 'invalid',
  'covers': ['fields'],
  'input': {'c': [1], 'A': [[1]]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['fields'],
  'input': {'c': [1], 'A': [[1]], 'b': [1], 'extra': 1},
  'oracle': 'sozlesme'},
 {'id': 'root-type', 'case': 'invalid', 'covers': ['fields'], 'input': [], 'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
