import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n') == '120'
    assert solve('6\n') == '4320'
    assert solve('7\n') == '52920'
    assert solve('15\n') == '1082161080'
    assert solve('17\n') == '4594961280'
    assert solve('72\n') == '23491596420472320'
    assert solve('83\n') == '101159538130177920'
    assert solve('95\n') == '402852449038723320'
    assert solve('99\n') == '613867215317368320'
    assert solve('100\n') == '680185280130048000'
    print('OK')

if __name__ == '__main__':
    main()
