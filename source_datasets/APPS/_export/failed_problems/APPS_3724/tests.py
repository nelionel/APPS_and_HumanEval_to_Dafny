import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\nABAAC\n') == '11\n'
    assert solve('50\nAACCCCBBBACCCCABABCCCCABACCACACACCACABABBBABABACCB\n') == '256972022\n'
    assert solve('1\nA\n') == '1\n'
    assert solve('3\nAAA\n') == '1\n'
    assert solve('3\nAAB\n') == '3\n'
    assert solve('3\nAAC\n') == '3\n'
    assert solve('3\nABA\n') == '4\n'
    assert solve('3\nABB\n') == '3\n'
    assert solve('3\nABC\n') == '3\n'
    assert solve('3\nACA\n') == '4\n'
    assert solve('3\nACB\n') == '3\n'
    assert solve('3\nACC\n') == '3\n'
    assert solve('3\nBAA\n') == '3\n'
    assert solve('1\nB\n') == '1\n'
    assert solve('3\nBAB\n') == '4\n'
    assert solve('3\nBAC\n') == '3\n'
    assert solve('3\nBBA\n') == '3\n'
    assert solve('3\nBBB\n') == '1\n'
    assert solve('3\nBBC\n') == '3\n'
    assert solve('3\nBCA\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
