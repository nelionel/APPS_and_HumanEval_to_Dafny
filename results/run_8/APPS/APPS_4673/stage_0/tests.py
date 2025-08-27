import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\nMike Thomson 20 M\nRobert Bustle 32 M\nAndria Bustle 30 F') == 'Mr. Mike Thomson\nMs. Andria Bustle\nMr. Robert Bustle'
    assert solve('5\nLaura Moser 50 F\nTed Moser 50 M\nYena Dixit 50 F\nDiya Mirza 50 F\nRex Dsouza 51 M') == 'Ms. Laura Moser\nMr. Ted Moser\nMs. Yena Dixit\nMs. Diya Mirza\nMr. Rex Dsouza'
    print('OK')

if __name__ == '__main__':
    main()
