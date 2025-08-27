import importlib

def get_func():
    mod = importlib.import_module('solution')
    fn_name = 'canThreePartsEqualSum'
    if hasattr(mod, fn_name):
        return getattr(mod, fn_name)
    if hasattr(mod, 'Solution'):
        obj = mod.Solution()
        if hasattr(obj, fn_name):
            return getattr(obj, fn_name)
    raise AttributeError(f'Function {fn_name} not found in solution module')

def main():
    fn = get_func()
    assert fn([0, 2, 3, -3, 3, -4, 5, 6, 8, 8, 9]) == False
    assert fn([0, 2, 1, -6, 6, 7, 9, -1, 2, 0, 1]) == False
    assert fn([0, 2, 1, -6, 6, -7, 9, 1, 2, 0, 1]) == True
    assert fn([3, 3, 6, 5, -2, 2, 5, 1, -9, 4]) == True
    print('OK')

if __name__ == '__main__':
    main()
