class MyClass:
    def. __init__(self):
        self._protected_variable = "This is a protected variable"
    def _protected_method(self):
        print("This is aprivate method")

    my_class = MyClass()
    pritn(my_class._protected_variable)
    my_class.__private_method()
    