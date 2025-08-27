import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2014 2016 2015\n') == '2015\n'
    assert solve('1\n2050\n') == '2050\n'
    assert solve('1\n2010\n') == '2010\n'
    assert solve('1\n2011\n') == '2011\n'
    assert solve('3\n2010 2011 2012\n') == '2011\n'
    assert solve('3\n2049 2047 2048\n') == '2048\n'
    assert solve('5\n2043 2042 2041 2044 2040\n') == '2042\n'
    assert solve('5\n2012 2013 2014 2015 2016\n') == '2014\n'
    assert solve('1\n2045\n') == '2045\n'
    assert solve('1\n2046\n') == '2046\n'
    assert solve('1\n2099\n') == '2099\n'
    assert solve('1\n2100\n') == '2100\n'
    assert solve('3\n2011 2010 2012\n') == '2011\n'
    assert solve('3\n2011 2012 2010\n') == '2011\n'
    assert solve('3\n2012 2011 2010\n') == '2011\n'
    assert solve('3\n2010 2012 2011\n') == '2011\n'
    assert solve('3\n2012 2010 2011\n') == '2011\n'
    assert solve('3\n2047 2048 2049\n') == '2048\n'
    assert solve('3\n2047 2049 2048\n') == '2048\n'
    assert solve('3\n2048 2047 2049\n') == '2048\n'
    print('OK')

if __name__ == '__main__':
    main()
