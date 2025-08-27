import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n') == '-1\n'
    assert solve('36\n') == 'aeiouaeiouaeiouaeiouaeiouaeiouaeioua'
    assert solve('24\n') == '-1\n'
    assert solve('1\n') == '-1\n'
    assert solve('20\n') == '-1\n'
    assert solve('56\n') == 'aeiouaeeiouaeiiouaeioouaeiouuaeiouaaeiouaeeiouaeiiouaeio'
    assert solve('60\n') == 'aeioueiouaiouaeouaeiuaeioaeioueiouaiouaeouaeiuaeioaeioueioua'
    assert solve('89\n') == '-1\n'
    assert solve('106\n') == '-1\n'
    assert solve('6117\n') == '-1\n'
    assert solve('25\n') == 'aeioueiouaiouaeouaeiuaeio'
    assert solve('541\n') == '-1\n'
    assert solve('886\n') == '-1\n'
    assert solve('669\n') == '-1\n'
    assert solve('964\n') == '-1\n'
    assert solve('8962\n') == '-1\n'
    assert solve('8116\n') == '-1\n'
    assert solve('3693\n') == '-1\n'
    assert solve('2\n') == '-1\n'
    assert solve('32\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
