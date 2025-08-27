import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('14\nwow\nthis\nis\nthe\nfirst\nmcdics\ncodeforces\nround\nhooray\ni\nam\nproud\nabout\nthat\n') == '3\nabout proud\nhooray round\nwow first\nthis is\ni that\nmcdics am\n'
    assert solve('7\narsijo\nsuggested\nthe\nidea\nfor\nthis\nproblem\n') == '0\n'
    assert solve('4\nsame\nsame\nsame\ndiffer\n') == '1\nsame differ\nsame same\n'
    assert solve('1\nimpossible\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
