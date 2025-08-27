import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\nAFFAAA\n') == '4\n'
    assert solve('3\nAFI\n') == '1\n'
    assert solve('3\nFFF\n') == '0\n'
    assert solve('3\nFIF\n') == '1\n'
    assert solve('3\nAAA\n') == '3\n'
    assert solve('3\nIII\n') == '0\n'
    assert solve('3\nIIA\n') == '0\n'
    assert solve('3\nAFF\n') == '1\n'
    assert solve('5\nFAFFF\n') == '1\n'
    assert solve('3\nIAA\n') == '1\n'
    assert solve('3\nIIF\n') == '0\n'
    assert solve('2\nFA\n') == '1\n'
    assert solve('2\nFF\n') == '0\n'
    assert solve('2\nIF\n') == '1\n'
    assert solve('5\nAAAAI\n') == '1\n'
    assert solve('5\nIIIIF\n') == '0\n'
    assert solve('10\nAAAAAAAAAA\n') == '10\n'
    assert solve('100\nAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA\n') == '100\n'
    assert solve('5\nFAIAF\n') == '1\n'
    assert solve('5\nAIAIF\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
