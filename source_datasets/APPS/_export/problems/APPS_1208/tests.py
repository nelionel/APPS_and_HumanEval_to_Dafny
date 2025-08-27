import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n+ 12001\n- 12001\n- 1\n- 1200\n+ 1\n+ 7\n') == '3'
    assert solve('2\n- 1\n- 2\n') == '2'
    assert solve('2\n+ 1\n- 1\n') == '1'
    assert solve('5\n+ 1\n- 1\n+ 2\n+ 3\n- 4\n') == '3'
    assert solve('3\n- 1\n- 2\n- 3\n') == '3'
    assert solve('4\n+ 1\n+ 2\n- 1\n+ 3\n') == '2'
    assert solve('6\n+ 1\n+ 2\n- 1\n+ 3\n- 2\n+ 4\n') == '2'
    assert solve('3\n+ 1\n+ 2\n- 3\n') == '3'
    assert solve('3\n- 1\n+ 2\n- 2\n') == '1'
    assert solve('4\n- 1\n- 2\n+ 3\n+ 4\n') == '2'
    assert solve('1\n+ 1\n') == '1'
    assert solve('1\n- 1\n') == '1'
    assert solve('3\n- 1\n+ 1\n- 1\n') == '1'
    assert solve('10\n+ 1\n+ 2\n+ 3\n+ 4\n+ 5\n+ 6\n+ 7\n+ 8\n+ 9\n+ 10\n') == '10'
    assert solve('5\n+ 5\n+ 4\n- 4\n- 5\n+ 5\n') == '2'
    assert solve('50\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n+ 100\n- 100\n') == '1'
    assert solve('10\n- 8\n- 4\n+ 8\n+ 10\n+ 6\n- 8\n+ 9\n- 2\n- 7\n+ 4\n') == '5'
    assert solve('20\n+ 3\n- 3\n- 2\n+ 2\n+ 3\n- 5\n- 1\n+ 1\n- 3\n+ 4\n- 1\n+ 1\n+ 3\n- 3\n+ 5\n- 2\n- 1\n+ 2\n+ 1\n- 5\n') == '4'
    assert solve('50\n+ 4\n+ 5\n+ 3\n+ 2\n- 2\n- 3\n- 4\n+ 3\n+ 2\n- 3\n+ 4\n- 2\n- 4\n+ 2\n+ 3\n- 3\n- 5\n- 1\n+ 4\n+ 5\n- 5\n+ 3\n- 4\n- 3\n- 2\n+ 4\n+ 3\n+ 2\n- 2\n- 4\n+ 5\n+ 1\n+ 4\n+ 2\n- 2\n+ 2\n- 3\n- 5\n- 4\n- 1\n+ 5\n- 2\n- 5\n+ 5\n+ 3\n- 3\n+ 1\n+ 3\n+ 2\n- 1\n') == '5'
    assert solve('10\n- 2\n+ 1\n- 1\n+ 2\n- 2\n+ 2\n+ 1\n- 1\n- 2\n+ 1\n') == '2'
    print('OK')

if __name__ == '__main__':
    main()
