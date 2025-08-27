import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n') == '1 8'
    assert solve('1 3\n') == '1 1'
    assert solve('4 3\n') == '23 128'
    assert solve('1000000000000000000 1000000000000000000\n') == '906300 906300'
    assert solve('59 576460752303423489\n') == '1 1'
    assert solve('1234567891234 100005\n') == '173817 722464'
    assert solve('2 4\n') == '29 32'
    assert solve('59 576460752303423488\n') == '840218 840218'
    assert solve('2016 2016\n') == '1564 227035'
    assert solve('2016 2017\n') == '360153 815112'
    assert solve('468804735183774830 244864585447548924\n') == '365451 365451'
    assert solve('172714899512474455 414514930706102803\n') == '626500 626500'
    assert solve('876625063841174080 360793239109880865\n') == '34117 34117'
    assert solve('70181875975239647 504898544415017211\n') == '79176 79176'
    assert solve('364505998666117889 208660487087853057\n') == '83777 83777'
    assert solve('648371335753080490 787441\n') == '228932 228932'
    assert solve('841928147887146057 620004\n') == '151333 51640'
    assert solve('545838312215845682 715670\n') == '156176 156176'
    assert solve('473120513399321115 489435\n') == '57896 535051'
    assert solve('17922687587622540 3728\n') == '478998 792943'
    print('OK')

if __name__ == '__main__':
    main()
