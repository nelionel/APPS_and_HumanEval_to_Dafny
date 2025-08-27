import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1 3\n391 555\n0 0\n9 4\n') == '1337\n0\n'
    assert solve('2\n1 3\n391 555\n129 8437\n9 4\n') == '1337\n75288\n'
    assert solve('1\n321 654\n3 4\n') == '2283\n'
    assert solve('1\n129 8437\n5 3\n') == '41927\n'
    assert solve('1\n150 140\n1 1\n') == '150\n'
    assert solve('3\n1 3\n391 555\n129 8437\n9 4\n321 654\n3 4\n') == '1337\n75288\n2283\n'
    print('OK')

if __name__ == '__main__':
    main()
