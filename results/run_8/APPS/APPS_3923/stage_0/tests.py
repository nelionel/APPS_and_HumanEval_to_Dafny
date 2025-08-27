import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9 2 5\n') == '2 1 4 3 6 7 8 9 5 '
    assert solve('3 2 1\n') == '1 2 3 '
    assert solve('7 4 4\n') == '-1'
    assert solve('1000000 999998 3\n') == '-1'
    assert solve('1 1 1\n') == '1 '
    assert solve('390612 20831 55790\n') == '-1'
    assert solve('505383 77277 99291\n') == '-1'
    assert solve('201292 78188 62600\n') == '-1'
    assert solve('726152 70146 71567\n') == '-1'
    assert solve('383151 97630 81017\n') == '-1'
    assert solve('663351 51961 83597\n') == '-1'
    assert solve('422699 52145 56717\n') == '-1'
    assert solve('432316 96424 86324\n') == '-1'
    assert solve('674504 89149 64156\n') == '-1'
    assert solve('449238 72357 77951\n') == '-1'
    assert solve('510382 53668 84117\n') == '-1'
    assert solve('536156 82311 68196\n') == '-1'
    assert solve('620908 51298 77886\n') == '-1'
    assert solve('9 7 9\n') == '2 3 4 5 6 7 8 9 1 '
    assert solve('10 7 5\n') == '2 3 4 5 1 7 8 9 10 6 '
    print('OK')

if __name__ == '__main__':
    main()
