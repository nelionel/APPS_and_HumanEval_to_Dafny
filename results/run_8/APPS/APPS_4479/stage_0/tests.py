import importlib

def get_func():
    mod = importlib.import_module('solution')
    fn_name = 'largestSumAfterKNegations'
    if hasattr(mod, fn_name):
        return getattr(mod, fn_name)
    if hasattr(mod, 'Solution'):
        obj = mod.Solution()
        if hasattr(obj, fn_name):
            return getattr(obj, fn_name)
    raise AttributeError(f'Function {fn_name} not found in solution module')

def main():
    fn = get_func()
    assert fn([-2, 3, 4], 1) == 9
    assert fn([4, 2, 3], 1) == 5
    assert fn([3, -1, 0, 2], 3) == 6
    assert fn([2, -3, -1, 5, -4], 2) == 13
    print('OK')

if __name__ == '__main__':
    main()
