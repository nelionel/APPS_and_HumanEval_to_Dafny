import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n3 7 9 7 8\n5 2 5 7 5\n') == '6\n'
    assert solve('5\n1 2 3 4 5\n1 1 1 1 1\n') == '0\n'
    assert solve('5\n12 4 19 18 19\n15467 14873 66248 58962 90842\n') == '66248\n'
    assert solve('40\n19 20 8 13 13 17 1 14 15 20 14 17 2 9 9 10 19 16 6 12 9 7 20 5 12 6 4 4 12 5 4 11 8 1 2 8 11 19 18 4\n52258 5648 46847 9200 63940 79328 64407 54479 1788 60107 8234 64215 15419 84411 50307 78075 92548 17867 43456 7970 1390 99373 97297 90662 82950 678 79356 51351 2794 82477 16508 19254 81295 9711 72350 11578 21595 69230 82626 25134\n') == '6113465\n'
    assert solve('1\n204\n74562\n') == '0\n'
    assert solve('1\n1\n72\n') == '0\n'
    assert solve('1\n1\n40825\n') == '0\n'
    assert solve('1\n5\n16\n') == '0\n'
    assert solve('1\n4\n85648\n') == '0\n'
    assert solve('1\n3\n31\n') == '0\n'
    assert solve('1\n23\n29532\n') == '0\n'
    assert solve('1\n743365444\n98\n') == '0\n'
    assert solve('1\n380100964\n63923\n') == '0\n'
    assert solve('1\n1000000000\n100000\n') == '0\n'
    assert solve('2\n5 3\n96 59\n') == '0\n'
    assert solve('2\n3 2\n55839 83916\n') == '0\n'
    assert solve('2\n8 4\n57 28\n') == '0\n'
    assert solve('2\n7 6\n2374 9808\n') == '0\n'
    assert solve('2\n84 18\n96 92\n') == '0\n'
    assert solve('2\n86 67\n77701 9079\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
