import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1\n1\n1\n') == 'Yes\n'
    assert solve('7\n1\n1\n1\n2\n2\n2\n') == 'No\n'
    assert solve('8\n1\n1\n1\n1\n3\n3\n3\n') == 'Yes\n'
    assert solve('3\n1\n1\n') == 'No\n'
    assert solve('13\n1\n2\n2\n2\n1\n6\n6\n6\n1\n10\n10\n10\n') == 'No\n'
    assert solve('7\n1\n2\n2\n1\n1\n1\n') == 'No\n'
    assert solve('7\n1\n1\n1\n1\n2\n2\n') == 'No\n'
    assert solve('8\n1\n1\n1\n1\n5\n5\n5\n') == 'Yes\n'
    assert solve('9\n1\n1\n1\n1\n2\n6\n6\n6\n') == 'No\n'
    assert solve('12\n1\n1\n1\n2\n5\n5\n5\n5\n1\n2\n2\n') == 'No\n'
    assert solve('20\n1\n1\n1\n1\n2\n2\n2\n3\n3\n3\n4\n4\n4\n5\n5\n5\n1\n1\n1\n') == 'Yes\n'
    assert solve('7\n1\n1\n1\n3\n3\n3\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
