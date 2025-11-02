class myclass:
    __privateVar = 39;
    
    def __privateMeth(self):
        print("I'm outside the class.")

    def hello(self):
        print("Private variable value:" , myclass.__privateVar)

foo = myclass()
foo.hello()
foo.__privateMeth()