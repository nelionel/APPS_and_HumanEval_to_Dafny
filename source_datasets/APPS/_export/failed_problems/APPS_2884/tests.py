import importlib

def get_func():
    mod = importlib.import_module('solution')
    fn_name = 'combinationSum2'
    if hasattr(mod, fn_name):
        return getattr(mod, fn_name)
    if hasattr(mod, 'Solution'):
        obj = mod.Solution()
        if hasattr(obj, fn_name):
            return getattr(obj, fn_name)
    raise AttributeError(f'Function {fn_name} not found in solution module')

def main():
    fn = get_func()
    assert fn([[10, 1, 2, 7, 6, 1, 5]], [8]) == [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]
    assert fn([[2, 5, 2, 1, 2]], [5]) == [[1, 2, 2], [5]]
    print('OK')

if __name__ == '__main__':
    main()
