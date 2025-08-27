import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2 3\n') == '18\n'
    assert solve('1000000000 987654321 123456789\n') == '951633476\n'
    assert solve('192279221 156648747 154396385\n') == '152138957\n'
    assert solve('264704198 120999147 136987925\n') == '24444247\n'
    assert solve('682152024 451794315 2028038\n') == '579633067\n'
    assert solve('693 299 737\n') == '373149185\n'
    assert solve('198 235 277\n') == '518269127\n'
    assert solve('88 395 518\n') == '572699487\n'
    print('OK')

if __name__ == '__main__':
    main()
