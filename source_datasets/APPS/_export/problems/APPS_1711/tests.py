import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\n') == '6\n'
    assert solve('3 5\n') == '10\n'
    assert solve('42 1337\n') == '806066790\n'
    assert solve('100000 200000\n') == '707899035\n'
    assert solve('150000 200000\n') == '270223789\n'
    assert solve('2 2\n') == '0\n'
    assert solve('3 3\n') == '3\n'
    assert solve('3 200000\n') == '35012940\n'
    assert solve('200000 200000\n') == '668956439\n'
    assert solve('20 20\n') == '47185920\n'
    assert solve('2 3\n') == '0\n'
    assert solve('1000 200000\n') == '664520775\n'
    assert solve('2 10\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
