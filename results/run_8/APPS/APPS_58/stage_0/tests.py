import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\n1\n2\n') == '1\n'
    assert solve('5\n3\n4\n') == '6\n'
    assert solve('6\n4\n2\n') == '4\n'
    assert solve('20\n5\n6\n') == '2\n'
    assert solve('1\n1\n1\n') == '6\n'
    assert solve('3\n1\n2\n') == '3\n'
    assert solve('3\n2\n1\n') == '4\n'
    assert solve('1000\n1\n1\n') == '1\n'
    assert solve('1000\n1000\n1000\n') == '6\n'
    assert solve('1000\n1\n999\n') == '3\n'
    assert solve('1000\n1\n498\n') == '1\n'
    assert solve('1000\n1\n998\n') == '2\n'
    assert solve('31\n5\n6\n') == '2\n'
    assert solve('400\n100\n2\n') == '2\n'
    assert solve('399\n100\n2\n') == '2\n'
    assert solve('800\n401\n400\n') == '5\n'
    assert solve('141\n26\n11\n') == '1\n'
    assert solve('717\n40\n489\n') == '2\n'
    assert solve('293\n47\n30\n') == '1\n'
    assert solve('165\n59\n40\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
