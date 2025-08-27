import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n1\na\na\n2\nab\nba\n3\nabc\ncab\n3\nabc\ncba\n4\nabab\nbaba\n4\nabcc\naabc\n') == '0\n1\n1\n2\n1\n-1\n'
    assert solve('1\n1\na\na\n') == '0\n'
    assert solve('3\n2\naa\naa\n2\nab\nab\n2\nab\nba\n') == '0\n0\n1\n'
    assert solve('16\n3\naaa\naaa\n3\naab\naab\n3\naab\nbaa\n3\naab\naba\n3\naba\naba\n3\naba\nbaa\n3\naba\naab\n3\nabb\nabb\n3\nabb\nbab\n3\nabb\nbba\n3\nabc\nabc\n3\nabc\nbac\n3\nabc\ncab\n3\nabc\nacb\n3\nabc\ncba\n3\nabc\nbca\n') == '0\n0\n1\n1\n0\n1\n1\n0\n1\n2\n0\n1\n1\n1\n2\n2\n'
    print('OK')

if __name__ == '__main__':
    main()
