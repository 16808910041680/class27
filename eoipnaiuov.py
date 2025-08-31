class myClass:
    __privateVar = "Hi"
    def __privateMethod(self):
        return "Hello"
    def hello(self):
        print ("Private Variable: ", self.__privateVar)
        var1.__privateVar = "Bye"

var1 = myClass()
var1.hello()