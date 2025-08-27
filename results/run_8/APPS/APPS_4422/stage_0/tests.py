import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1\nABC\n') == 'aBC\n'
    assert solve('4 3\nCABA\n') == 'CAbA\n'
    assert solve('20 15\nBBBBAAACBCABBCAACAAC\n') == 'BBBBAAACBCABBCaACAAC\n'
    assert solve('40 38\nBCCACCBCACABBBBBCBABCCCABBAACBBBAAABACCA\n') == 'BCCACCBCACABBBBBCBABCCCABBAACBBBAAABAcCA\n'
    assert solve('1 1\nA\n') == 'a\n'
    assert solve('50 27\nACBCABCCCAACACCBBBACCBCBBBCCBAAAABAACACAAACCACCCCA\n') == 'ACBCABCCCAACACCBBBACCBCBBBcCBAAAABAACACAAACCACCCCA\n'
    assert solve('50 50\nCABABCBBCBABCAACBCBBAAAACBCBCBBABBABBBCCBAACCAACAB\n') == 'CABABCBBCBABCAACBCBBAAAACBCBCBBABBABBBCCBAACCAACAb\n'
    print('OK')

if __name__ == '__main__':
    main()
