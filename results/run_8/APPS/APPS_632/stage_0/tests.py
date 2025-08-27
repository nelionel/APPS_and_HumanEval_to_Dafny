import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n5 1\n8 2\n3 4\n') == '10\n12\n12\n'
    assert solve('5\n497347 19283\n2568 1000000000\n499979 123987\n93 19\n13 5\n') == '536584\n2000002568\n1247930\n132\n34\n'
    assert solve('1\n1000000 100008\n') == '1200016\n'
    assert solve('1\n13 5\n') == '34\n'
    assert solve('1\n19 6\n') == '48\n'
    assert solve('1\n17 6\n') == '44\n'
    assert solve('1\n19 10\n') == '56\n'
    assert solve('1\n93 19\n') == '132\n'
    assert solve('1\n95 16\n') == '130\n'
    assert solve('1\n23 15\n') == '74\n'
    assert solve('1\n5 17\n') == '42\n'
    assert solve('1\n71 18\n') == '176\n'
    assert solve('1\n79 19\n') == '194\n'
    assert solve('1\n99996 9995\n') == '119986\n'
    assert solve('1\n99994 9995\n') == '119984\n'
    assert solve('1\n100000 9997\n') == '119994\n'
    assert solve('1\n66605 9996\n') == '86600\n'
    assert solve('1\n18285 9998\n') == '38282\n'
    assert solve('1\n26425 10000\n') == '46428\n'
    assert solve('1\n67591 9995\n') == '87836\n'
    print('OK')

if __name__ == '__main__':
    main()
