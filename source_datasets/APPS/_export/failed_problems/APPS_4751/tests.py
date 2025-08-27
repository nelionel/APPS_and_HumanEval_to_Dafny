import importlib

def get_func():
    mod = importlib.import_module('solution')
    fn_name = 'hasCycle'
    if hasattr(mod, fn_name):
        return getattr(mod, fn_name)
    if hasattr(mod, 'Solution'):
        obj = mod.Solution()
        if hasattr(obj, fn_name):
            return getattr(obj, fn_name)
    raise AttributeError(f'Function {fn_name} not found in solution module')

def main():
    fn = get_func()
    assert fn([3, 2, 0, -4], 1) == [True]
    assert fn([1, 2], 0) == [True]
    assert fn([1], -1) == [False]
    print('OK')

if __name__ == '__main__':
    main()
