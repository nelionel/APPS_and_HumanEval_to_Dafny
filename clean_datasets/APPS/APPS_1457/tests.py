import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('intellect\ntell\n') == '1'
    assert solve('google\napple\n') == '0'
    assert solve('sirisiri\nsir\n') == '2'
    assert solve('sirisiri\nsiri\n') == '2'
    assert solve('aaaaaaa\naaaa\n') == '1'
    assert solve('bbbbbb\nbb\n') == '3'
    assert solve('abc\nabcabc\n') == '0'
    assert solve('kek\nkekekek\n') == '0'
    assert solve('aaaaa\naaa\n') == '1'
    assert solve('abcdabcv\nabcd\n') == '1'
    assert solve('abcabcabczabcabcabcz\ncab\n') == '4'
    assert solve('aatopotopotopotaa\ntopot\n') == '2'
    assert solve('abcabcabcabcabcabcabcabcabcabc\nabcabcabcabcabcabcabcabcabcabc\n') == '1'
    assert solve('sosossosos\nsos\n') == '2'
    assert solve('sosossosossosossosossosossosossosossosossosossosossosossosossosossosossosossosossosossosossosossosos\nsos\n') == '20'
    assert solve('tatatx\ntatx\n') == '1'
    assert solve('sxxsxxsxxd\nsxxsxxd\n') == '1'
    print('OK')

if __name__ == '__main__':
    main()
