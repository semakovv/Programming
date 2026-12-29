import lr_twenty_four as lrtf

class Terminal():
    def __init__(self):
        self.noise_database = lrtf.NoiseDatebase()

    def printDB(self):
        for node in self.noise_database:
            # print(node)
            print(f"id={node.id}, type={node.__class__.__name__}, value={node.set}, number flat={node.flat.number_flat}, owner flat={node.flat.owner_flat}", )
    
    def run(self):
        choice = 0
        choices = {
            1 : lambda : self.printDB(),
            2 : lambda : self.noise_database.add_system(int(input("enter number flat:  ")), input("enter owner flat:  "), int(input("enter decibels:  "))),
            3 : lambda : self.noise_database.delete_system(int(input("enter sensor id:  "))),
            4 : lambda : self.noise_database.change_decibels(int(input("enter sensor id:  ")), int(input("enter decibels:  "))),
            5 : lambda : self.noise_database.get_statistic(int(input("enter hub id:  ")))
            }
        while (choice != 6):
            print()
            print('1. print database')
            print('2. add system')
            print('3. delete system')
            print('4. change decibels')
            print('5. print hours stats')
            print('6. EXIT')
            print('choose:')
            choice = int(input())
            if choice in choices:
                choices[choice]()

if __name__ == '__main__':
    Terminal().run()
