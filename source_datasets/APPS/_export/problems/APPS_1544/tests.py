import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '24'
    assert solve('1\n') == '1'
    assert solve('3\n') == '210'
    assert solve('4\n') == '1120'
    assert solve('5\n') == '4410'
    assert solve('6\n') == '14112'
    assert solve('7\n') == '38808'
    assert solve('12\n') == '1589952'
    assert solve('28\n') == '817586560'
    assert solve('43\n') == '21766594410'
    assert solve('139\n') == '212332162372330'
    assert solve('321\n') == '163013183025830865'
    assert solve('100\n') == '15789964684000'
    assert solve('498\n') == '5392730685240975000'
    assert solve('500\n') == '5567867859752100000'
    print('OK')

if __name__ == '__main__':
    main()
