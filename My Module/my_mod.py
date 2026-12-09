class Operations:
    def __init__(self, var1, var2):
        self.var1 = var1
        self.var2 = var2

    def add(self):
        print(f'{self.var1} and {self.var2} added is {self.var1+self.var2}')

    def sub(self):
        print(f'{self.var2} and {self.var1} subtracted is {self.var2-self.var1}')

    def mul(self):
        print(f'{self.var1} and {self.var2} multiplied is {self.var1*self.var2}')

    def div(self):
        user_input: str = input("Do you want a whole number? ").lower()

        if user_input == 'yes':
            print(f'{self.var2} and {self.var1} divided is {self.var2 // self.var1}')

        elif user_input == 'no':
            print(f'{self.var2} and {self.var1} divided is {self.var2 / self.var1}')

        else:
            print('Invalid input. Try again')