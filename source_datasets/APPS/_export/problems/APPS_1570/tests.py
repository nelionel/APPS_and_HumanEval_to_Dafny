import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 17 4\n') == '13'
    assert solve('1 2 1\n') == '0'
    assert solve('1 1 1\n') == '0'
    assert solve('1 5 6\n') == '16'
    assert solve('1 1000000000 1\n') == '0'
    assert solve('1000 0 1000\n') == '500500000'
    assert solve('859 453892 543\n') == '126416972'
    assert solve('1000 1000000000 1000\n') == '0'
    assert solve('1000 500500000 1000\n') == '0'
    assert solve('1000 500500001 1000\n') == '0'
    assert solve('1000 500499999 1000\n') == '1'
    assert solve('634 87973 214\n') == '14497197'
    assert solve('432 10000 241\n') == '12587552'
    assert solve('111 111111111 111\n') == '0'
    assert solve('20 43 3\n') == '77'
    print('OK')

if __name__ == '__main__':
    main()
