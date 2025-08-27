import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n6\n3\n') == '4\n'
    assert solve('5\n3\n5\n') == '4\n'
    assert solve('1\n200\n33\n') == '2\n'
    assert solve('100\n200\n150\n') == '101\n'
    assert solve('123\n55\n100\n') == '56\n'
    assert solve('300\n300\n600\n') == '1\n'
    assert solve('1\n1\n1\n') == '2\n'
    assert solve('100\n200\n250\n') == '51\n'
    assert solve('100\n200\n300\n') == '1\n'
    assert solve('123\n222\n250\n') == '96\n'
    assert solve('300\n300\n1\n') == '2\n'
    assert solve('300\n299\n300\n') == '300\n'
    assert solve('1\n1\n2\n') == '1\n'
    assert solve('300\n1\n45\n') == '2\n'
    assert solve('199\n199\n199\n') == '200\n'
    assert solve('297\n297\n298\n') == '297\n'
    assert solve('299\n259\n300\n') == '259\n'
    assert solve('288\n188\n300\n') == '177\n'
    assert solve('5\n299\n4\n') == '5\n'
    assert solve('199\n131\n45\n') == '46\n'
    print('OK')

if __name__ == '__main__':
    main()
