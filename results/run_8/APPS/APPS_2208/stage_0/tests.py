import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n1 2 3 2 1 4\n6 7 1 2 3 2\n') == '2\n'
    assert solve('3\n3 3 3\n1 1 1\n') == '0\n'
    assert solve('17\n714413739 -959271262 714413739 -745891378 926207665 -404845105 -404845105 -959271262 -189641729 -670860364 714413739 -189641729 192457837 -745891378 -670860364 536388097 -959271262\n-417715348 -959271262 -959271262 714413739 -189641729 571055593 571055593 571055593 -417715348 -417715348 192457837 -745891378 536388097 571055593 -189641729 571055593 -670860364\n') == '1\n'
    assert solve('1\n509658558\n509658558\n') == '1\n'
    assert solve('1\n509658558\n-544591380\n') == '0\n'
    assert solve('3\n1 1 1\n2 2 2\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
