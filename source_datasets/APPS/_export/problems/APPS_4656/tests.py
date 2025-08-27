import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n6 3\nabcbac\n3 6\naaa\n7 1000\nabczgyo\n5 4\nababa\n20 10\naaebdbabdbbddaadaadc\n20 5\necbedececacbcbccbdec\n') == '6\n3\n5\n4\n15\n10\n'
    assert solve('1\n7 1782\nabcabca\n') == '6\n'
    print('OK')

if __name__ == '__main__':
    main()
