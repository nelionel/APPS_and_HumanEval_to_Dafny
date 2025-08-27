import importlib

def get_func():
    mod = importlib.import_module('solution')
    fn_name = 'combinationSum3'
    if hasattr(mod, fn_name):
        return getattr(mod, fn_name)
    if hasattr(mod, 'Solution'):
        obj = mod.Solution()
        if hasattr(obj, fn_name):
            return getattr(obj, fn_name)
    raise AttributeError(f'Function {fn_name} not found in solution module')

def main():
    fn = get_func()
    assert fn(3, 7) == [[1, 2, 4]]
    assert fn(3, 9) == [[1, 2, 6], [1, 3, 5], [2, 3, 4]]
    assert fn(9, 45) == [[1, 2, 3, 4, 5, 6, 7, 8, 9]]
    print('OK')

if __name__ == '__main__':
    main()
