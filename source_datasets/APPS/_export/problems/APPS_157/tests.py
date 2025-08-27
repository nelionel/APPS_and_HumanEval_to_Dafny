import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n5\n7\n') == '7\n'
    assert solve('4\n7\n13\n') == '21\n'
    assert solve('2\n3\n2\n') == '0\n'
    assert solve('1\n1\n1\n') == '0\n'
    assert solve('1\n2\n4\n') == '7\n'
    assert solve('1000\n1000\n1000\n') == '1750\n'
    assert solve('1\n1\n4\n') == '0\n'
    assert solve('1\n2\n3\n') == '0\n'
    assert solve('1\n1000\n1000\n') == '7\n'
    assert solve('1000\n1\n1000\n') == '0\n'
    assert solve('1000\n2\n1000\n') == '7\n'
    assert solve('1000\n500\n1000\n') == '1750\n'
    assert solve('1000\n1000\n4\n') == '7\n'
    assert solve('1000\n1000\n3\n') == '0\n'
    assert solve('4\n8\n12\n') == '21\n'
    assert solve('10\n20\n40\n') == '70\n'
    assert solve('100\n200\n399\n') == '693\n'
    assert solve('200\n400\n800\n') == '1400\n'
    assert solve('199\n400\n800\n') == '1393\n'
    assert solve('201\n400\n800\n') == '1400\n'
    print('OK')

if __name__ == '__main__':
    main()
