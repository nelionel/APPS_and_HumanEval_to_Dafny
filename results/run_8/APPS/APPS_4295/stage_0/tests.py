import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 4\n') == '1\n'
    assert solve('2 6\n') == '2\n'
    assert solve('1000000000000000000 1\n') == '0\n'
    assert solve('1 1\n') == '0\n'
    assert solve('1 1000000000000000000\n') == '1\n'
    assert solve('34439284758432890 4389039281938432\n') == '673029497074566\n'
    assert solve('435893948572830341 43\n') == '12\n'
    assert solve('548698204992839484 5\n') == '1\n'
    assert solve('999999482938498888 1000000000000000000\n') == '517061501112\n'
    assert solve('10 999999999999999999\n') == '10\n'
    assert solve('0 149839283948509232\n') == '0\n'
    assert solve('542309233112233445 542309233112233445\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
