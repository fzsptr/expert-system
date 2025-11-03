class Node:
    question = None
    yesNode = None
    noNode = None
    job = None

    def __init__(self, ques=None, yes=None, no=None, job=None):
        self.question = ques
        self.yesNode = yes
        self.noNode = no
        self.job = job

class Tree(Node):
    root = None

    def __init__(self):
        self.build_tree()

    def build_tree(self):
        node15 = Node(job="Programmer")        
        node14 = Node(job="Cinephile")        
        node13 = Node(job="Bibliophile")        
        node12 = Node(job="Penulis")        
        node11 = Node(job="Guru Olahraga")        
        node10 = Node(job="Traveler")        
        node9 = Node(job="Atlet Badminton")        
        node8 = Node(job="Atlet Profesional")        
        node7 = Node(ques="Apakah kamu suka nonton film?", yes=node14, no=node15)        
        node6 = Node(ques="Apakah kamu suka buku nonfiksi?", yes=node12, no=node13)        
        node5 = Node(ques="Apakah kamu suka travell?", yes=node10, no=node11)
        node4 = Node(ques="Apakah kamu suka voli?", yes=node8, no=node9)
        node3 = Node(ques="Apakah kamu suka membaca buku?", yes=node6, no=node7)
        node2 = Node(ques="Apakah kamu suka badminton?", yes=node4, no=node5)
        node1 = Node(ques="Apakah kamu suka olahraga?", yes=node2, no=node3)
        self.root = node1

    def diagnosis(self):
        while (self.root.question):
            answer = input(self.root.question + "(yes/no) : ")
            if answer == "yes":
                self.root = self.root.yesNode
            elif answer == "no":
                self.root = self.root.noNode
            else :
                print("Silahkan jawab dengan (yes / no) !!!")
        print("KESIMPULAN. Profesi yang cocok untukmu adalah -> ", self.root.job)