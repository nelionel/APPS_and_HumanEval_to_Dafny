import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n') == '2\n2 3\n'
    assert solve('6\n') == '3\n2 2 2\n'
    assert solve('2\n') == '1\n2\n'
    assert solve('3\n') == '1\n3\n'
    assert solve('7\n') == '3\n2 2 3\n'
    assert solve('4\n') == '2\n2 2\n'
    assert solve('8\n') == '4\n2 2 2 2\n'
    assert solve('9\n') == '4\n2 2 2 3\n'
    assert solve('10\n') == '5\n2 2 2 2 2\n'
    assert solve('11\n') == '5\n2 2 2 2 3\n'
    assert solve('12\n') == '6\n2 2 2 2 2 2\n'
    assert solve('13\n') == '6\n2 2 2 2 2 3\n'
    assert solve('14\n') == '7\n2 2 2 2 2 2 2\n'
    assert solve('15\n') == '7\n2 2 2 2 2 2 3\n'
    assert solve('53\n') == '26\n2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 3\n'
    assert solve('57\n') == '28\n2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 3\n'
    assert solve('61\n') == '30\n2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 3\n'
    assert solve('202\n') == '101\n2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2\n'
    assert solve('23\n') == '11\n2 2 2 2 2 2 2 2 2 2 3\n'
    assert solve('93\n') == '46\n2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 3\n'
    print('OK')

if __name__ == '__main__':
    main()
