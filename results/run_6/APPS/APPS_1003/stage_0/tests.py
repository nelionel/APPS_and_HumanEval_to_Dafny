import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n') == '3\n'
    assert solve('9 3\n') == '13\n'
    assert solve('1 2\n') == '1\n'
    assert solve('2 3\n') == '2\n'
    assert solve('1 99\n') == '1\n'
    assert solve('4 4\n') == '5\n'
    assert solve('10 2\n') == '19\n'
    assert solve('10 9\n') == '11\n'
    assert solve('100 100\n') == '101\n'
    assert solve('2 27\n') == '2\n'
    assert solve('99 100\n') == '99\n'
    assert solve('99 2\n') == '197\n'
    assert solve('100 3\n') == '149\n'
    assert solve('98 3\n') == '146\n'
    assert solve('4 4\n') == '5\n'
    assert solve('100 2\n') == '199\n'
    assert solve('62 4\n') == '82\n'
    assert solve('99 10\n') == '109\n'
    assert solve('100 5\n') == '124\n'
    assert solve('80 80\n') == '81\n'
    print('OK')

if __name__ == '__main__':
    main()
