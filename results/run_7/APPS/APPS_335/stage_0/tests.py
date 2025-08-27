import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '1 1 1'
    assert solve('233\n') == '1 2 230'
    assert solve('4\n') == '1 1 2'
    assert solve('5\n') == '1 2 2'
    assert solve('1234\n') == '1 1 1232'
    assert solve('387420489\n') == '1 1 387420487'
    assert solve('1000000000\n') == '1 1 999999998'
    assert solve('6\n') == '1 1 4'
    assert solve('7\n') == '1 1 5'
    assert solve('8\n') == '1 2 5'
    assert solve('701041167\n') == '1 1 701041165'
    assert solve('175744383\n') == '1 1 175744381'
    assert solve('60512989\n') == '1 1 60512987'
    assert solve('240248899\n') == '1 1 240248897'
    assert solve('125017505\n') == '1 2 125017502'
    assert solve('599720719\n') == '1 1 599720717'
    assert solve('484489325\n') == '1 2 484489322'
    assert solve('369257931\n') == '1 1 369257929'
    assert solve('548993841\n') == '1 1 548993839'
    assert solve('795065278\n') == '1 1 795065276'
    print('OK')

if __name__ == '__main__':
    main()
