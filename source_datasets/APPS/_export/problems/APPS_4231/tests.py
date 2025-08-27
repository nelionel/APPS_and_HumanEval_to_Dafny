import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n2 1\n') == '1\n'
    assert solve('5 5\n2 3\n') == '6\n'
    assert solve('2 4\n2 4\n') == '0\n'
    assert solve('4 8\n2 3\n') == '10\n'
    assert solve('3 15\n2 11\n') == '4\n'
    assert solve('10 18\n7 3\n') == '45\n'
    assert solve('13 13\n8 10\n') == '15\n'
    assert solve('20 20\n19 19\n') == '1\n'
    assert solve('19 19\n5 3\n') == '224\n'
    assert solve('20 3\n1 3\n') == '0\n'
    assert solve('15 10\n4 4\n') == '66\n'
    assert solve('18 6\n13 4\n') == '10\n'
    assert solve('20 20\n1 1\n') == '361\n'
    assert solve('20 20\n20 20\n') == '0\n'
    assert solve('1 1\n1 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
