import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n') == '2.0000000000\n'
    assert solve('2 2\n') == '5.4142135624\n'
    assert solve('100000 3\n') == '200002.4853316681\n'
    assert solve('2344 5\n') == '7817.4790439982\n'
    assert solve('999 10\n') == '6668.3010410807\n'
    assert solve('6 1\n') == '5.0752966144\n'
    assert solve('43 4\n') == '118.1337922078\n'
    assert solve('3333 3\n') == '6668.4867900399\n'
    assert solve('4444 4\n') == '11853.9818839104\n'
    assert solve('100000 10\n') == '666674.9511055604\n'
    assert solve('3134 9\n') == '18811.4606574435\n'
    assert solve('9 9\n') == '63.0021484426\n'
    assert solve('32 9\n') == '199.9170568378\n'
    assert solve('33333 9\n') == '200005.4562967670\n'
    assert solve('99999 1\n') == '66666.8284438896\n'
    assert solve('99999 9\n') == '600001.4559950059\n'
    assert solve('99999 7\n') == '466667.7991072268\n'
    assert solve('4234 4\n') == '11293.9819587295\n'
    assert solve('66666 6\n') == '266668.9707136318\n'
    assert solve('66666 9\n') == '400003.4560704476\n'
    print('OK')

if __name__ == '__main__':
    main()
