import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n') == '9\n'
    assert solve('5 3\n') == '1\n'
    assert solve('31415 9265\n') == '27\n'
    assert solve('35897 932\n') == '114191\n'
    assert solve('200000 1\n') == '8000000000000000\n'
    assert solve('200000 2\n') == '2000000000000000\n'
    assert solve('200000 3\n') == '296287407496296\n'
    assert solve('190873 5562\n') == '78608\n'
    assert solve('88992 4567\n') == '6859\n'
    assert solve('99999 199997\n') == '0\n'
    assert solve('99999 199998\n') == '1\n'
    assert solve('1 1\n') == '1\n'
    assert solve('1 200000\n') == '0\n'
    assert solve('100004 8\n') == '3906718787501\n'
    assert solve('10003 8\n') == '3906250000\n'
    assert solve('100000 7\n') == '2915014599125\n'
    assert solve('166827 6625\n') == '15625\n'
    assert solve('77777 444\n') == '10718750\n'
    print('OK')

if __name__ == '__main__':
    main()
