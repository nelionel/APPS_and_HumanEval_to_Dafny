import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10\n+ 8\n+ 9\n+ 11\n+ 6\n+ 1\n? 3\n- 8\n? 3\n? 8\n? 11\n') == '11\n10\n14\n13\n'
    assert solve('12\n+ 4\n+ 4\n+ 5\n? 3\n- 4\n? 3\n- 4\n? 3\n? 3\n- 5\n+ 10\n? 1\n') == '7\n7\n6\n6\n11\n'
    assert solve('10\n? 1\n+ 1\n+ 8\n- 1\n+ 2\n+ 7\n+ 4\n+ 7\n+ 3\n? 7\n') == '1\n15\n'
    assert solve('7\n? 1\n+ 941492387\n+ 72235422\n+ 449924898\n+ 783332532\n- 941492387\n- 72235422\n') == '1\n'
    assert solve('3\n? 5\n? 4\n? 3\n') == '5\n4\n3\n'
    assert solve('1\n? 4\n') == '4\n'
    assert solve('14\n+ 4\n+ 4\n+ 4\n+ 4\n? 3\n- 4\n- 4\n- 4\n? 3\n+ 5\n? 3\n- 4\n+ 4\n? 3\n') == '7\n7\n7\n7\n'
    assert solve('12\n? 4\n+ 4\n? 4\n+ 4\n? 3\n- 4\n- 4\n? 3\n+ 4\n? 4\n+ 1\n+ 1\n') == '4\n4\n7\n3\n4\n'
    print('OK')

if __name__ == '__main__':
    main()
