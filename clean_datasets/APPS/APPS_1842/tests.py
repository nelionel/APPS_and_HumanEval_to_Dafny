import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 30 200\n') == '-10.000000000000000\n-20.000000000000000'
    assert solve('1 1 -1\n') == '0.618033988749895\n-1.618033988749895'
    assert solve('-1 1 1\n') == '1.618033988749895\n-0.618033988749895'
    assert solve('1000 1 -1\n') == '0.031126729201737\n-0.032126729201737'
    assert solve('-1 1000 1\n') == '1000.000999999000000\n-0.000999999000002'
    assert solve('1000 1000 -999\n') == '0.617586685675881\n-1.617586685675881'
    assert solve('633 304 -186\n') == '0.352747585783570\n-0.833000350396524'
    assert solve('-181 -227 368\n') == '0.930608581348335\n-2.184752227757175'
    assert solve('-779 -814 321\n') == '0.305204386055057\n-1.350133782717445'
    assert solve('1 1 0\n') == '0.000000000000000\n-1.000000000000000'
    assert solve('1 0 -9\n') == '3.000000000000000\n-3.000000000000000'
    print('OK')

if __name__ == '__main__':
    main()
