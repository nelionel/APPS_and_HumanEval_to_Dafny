import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('27\n') == '3\n2 2 23'
    assert solve('3\n') == '1\n3'
    assert solve('25\n') == '2\n2 23'
    assert solve('9\n') == '2\n2 7'
    assert solve('91\n') == '2\n2 89'
    assert solve('57\n') == '3\n2 2 53'
    assert solve('31\n') == '1\n31'
    assert solve('555\n') == '3\n3 5 547'
    assert solve('700000001\n') == '1\n700000001'
    assert solve('5\n') == '1\n5'
    assert solve('7\n') == '1\n7'
    assert solve('11\n') == '1\n11'
    assert solve('13\n') == '1\n13'
    assert solve('15\n') == '2\n2 13'
    assert solve('17\n') == '1\n17'
    assert solve('19\n') == '1\n19'
    assert solve('21\n') == '2\n2 19'
    assert solve('23\n') == '1\n23'
    assert solve('29\n') == '1\n29'
    assert solve('79\n') == '1\n79'
    print('OK')

if __name__ == '__main__':
    main()
