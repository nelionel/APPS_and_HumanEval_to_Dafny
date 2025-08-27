import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 1\n4 2\n69 6\n') == '2\n4\n12\n'
    assert solve('2\n1000000000 1\n1000000000 500000000\n') == '2\n1000000000\n'
    assert solve('1\n2441139 10\n') == '20\n'
    assert solve('1\n2441139 1\n') == '2\n'
    assert solve('1\n244139 1\n') == '2\n'
    assert solve('1\n2441139 12\n') == '24\n'
    assert solve('1\n241139 1\n') == '2\n'
    assert solve('1\n244119 1\n') == '2\n'
    assert solve('1\n2441139 2\n') == '4\n'
    assert solve('1\n2451199 2\n') == '4\n'
    assert solve('1\n2452199 2\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
