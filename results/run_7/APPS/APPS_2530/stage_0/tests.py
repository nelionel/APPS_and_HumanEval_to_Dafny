import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['1 3', 'Leibniz Germany', 'Leibniz', 'Leibniz', 'Leibniz']) == ['Germany', 'Leibniz']
    assert solve(['4 5', 'Ramanujan India', 'Torricelli Italy', 'Gauss Germany', 'Lagrange Italy', 'Ramanujan', 'Torricelli', 'Torricelli', 'Ramanujan', 'Lagrange']) == ['Italy', 'Ramanujan']
    assert solve(['2 2', 'Newton England', 'Euclid Greece', 'Newton', 'Euclid']) == ['England', 'Euclid']
    print('OK')

if __name__ == '__main__':
    main()
