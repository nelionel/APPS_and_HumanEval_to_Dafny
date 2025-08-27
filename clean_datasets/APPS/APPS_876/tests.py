import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n1 1\n') == '1\n'
    assert solve('3 6\n1 1 1\n') == '2\n'
    assert solve('3 1\n1 0 1\n') == '0\n'
    assert solve('3 1000000000000000000\n5 4 5\n') == '632455531\n'
    assert solve('4 1000000000000000000\n0 4 4 5\n') == '707106780\n'
    assert solve('5 1000000000000000000\n5 7 4 2 5\n') == '46805\n'
    assert solve('3 999999999000999944\n7 2 6\n') == '534522483\n'
    assert solve('4 999999999000531216\n8 7 4 6\n') == '908559\n'
    assert solve('5 152742477016321721\n0 0 2 6 2\n') == '390822817\n'
    assert solve('6 1000000000000000000\n1 1 0 1 0 1\n') == '10369\n'
    assert solve('7 1000000000000000000\n77 94 59 82 91 44 93\n') == '1448\n'
    assert solve('3 999999999000999944\n5 1 2\n') == '632455532\n'
    assert solve('4 999999999000531216\n1 1 0 1\n') == '1817119\n'
    assert solve('5 152742477016321721\n1 4 0 5 6\n') == '43752\n'
    assert solve('6 1000000000000000000\n1 1 1 0 1 1\n') == '10369\n'
    assert solve('7 1000000000000000000\n20 24 97 16 37 37 84\n') == '1814\n'
    assert solve('10 1000000000000000000\n1 0 1 0 1 0 0 0 0 0\n') == '411\n'
    assert solve('10 3\n1 1 0 0 0 0 0 0 0 0\n') == '2\n'
    assert solve('3 1000000000000000000\n1 1 0\n') == '1414213561\n'
    assert solve('8 1000000000000000000\n1 1 0 0 0 0 0 0\n') == '1256\n'
    print('OK')

if __name__ == '__main__':
    main()
