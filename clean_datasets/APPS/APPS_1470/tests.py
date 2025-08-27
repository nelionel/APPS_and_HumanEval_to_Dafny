import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n') == '2\n'
    assert solve('149696127901\n') == '27217477801\n'
    assert solve('65\n') == '12\n'
    assert solve('1752\n') == '319\n'
    assert solve('449171\n') == '81668\n'
    assert solve('62550740\n') == '11372862\n'
    assert solve('3057688349\n') == '555943337\n'
    assert solve('781037957807\n') == '142006901420\n'
    assert solve('49247635594153\n') == '8954115562574\n'
    assert solve('1\n') == '1\n'
    assert solve('6\n') == '1\n'
    assert solve('11\n') == '2\n'
    assert solve('12\n') == '3\n'
    assert solve('999999999999990\n') == '181818181818180\n'
    assert solve('999999999999991\n') == '181818181818181\n'
    assert solve('999999999999996\n') == '181818181818181\n'
    assert solve('999999999999997\n') == '181818181818182\n'
    print('OK')

if __name__ == '__main__':
    main()
