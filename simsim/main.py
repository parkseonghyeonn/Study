class run:
    def __init__(self):
        self.num=int(input())
        # self.space = self.num-1
        self.space = 0
        self.space2 = self.num-1
        
    def own(self):
        for i in range(self.num, 1, -1):
            if i%2==1:
                print(" "*self.space, end="")
                self.space+=1
                print("*"*i)
        for j in range(0,self.num+1):
            if j%2==1:
                print(" "*self.space, end="")
                self.space-=1
                print("*"*j)

if __name__ == "__main__":
    while True:
        try:
            run().own()
        except KeyboardInterrupt:
            break