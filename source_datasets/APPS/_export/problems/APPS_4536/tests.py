import importlib

def get_func():
    mod = importlib.import_module('solution')
    fn_name = 'plusOne'
    if hasattr(mod, fn_name):
        return getattr(mod, fn_name)
    if hasattr(mod, 'Solution'):
        obj = mod.Solution()
        if hasattr(obj, fn_name):
            return getattr(obj, fn_name)
    raise AttributeError(f'Function {fn_name} not found in solution module')

def main():
    fn = get_func()
    assert fn([1, 2, 3]) == [1, 2, 4]
    assert fn([4, 3, 2, 1]) == [4, 3, 2, 2]
    assert fn([0]) == [1]
    print('OK')

if __name__ == '__main__':
    main()
