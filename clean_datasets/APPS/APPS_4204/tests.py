import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1214\n4\n') == '2\n'
    assert solve('3\n157\n') == '3\n'
    assert solve('299792458\n9460730472580800\n') == '2\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('6\n1\n') == '6\n'
    assert solve('111\n1\n') == '1\n'
    assert solve('111\n2\n') == '1\n'
    assert solve('111\n3\n') == '1\n'
    assert solve('1121\n1000000000000000000\n') == '2\n'
    assert solve('1121\n2\n') == '1\n'
    assert solve('1121\n3\n') == '2\n'
    assert solve('1121\n4\n') == '2\n'
    assert solve('1121\n5\n') == '2\n'
    assert solve('3822434535651488671388118263222567477765652247558781154667867787813244635482224781486555517652377271\n150250350450550650\n') == '3\n'
    assert solve('111111111111111111116436357842221787756172382222733528141237116166658656353162356126412526223\n20\n') == '1\n'
    assert solve('111111111111111111117322118756841484815524346474882856582285635434521523587354424471731255584\n975864753642531420\n') == '7\n'
    print('OK')

if __name__ == '__main__':
    main()
