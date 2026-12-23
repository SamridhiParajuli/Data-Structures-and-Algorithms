class TreeNode:
    def __init__(self,data):
        self.data = data
        self.children =[]
        self.parent = None

    def add_child(self,child):
        child.parent = self
        self.children.append(child)

    def get_level(self):
        level =0
        p = self.parent 
        while p:
            level+=1
            p = p.parent
        return level

    def print_tree(self):
        spaces = ' ' * self.get_level() * 3
        prefix = spaces + '|__' if self.parent else ""
        print(prefix+self.data)
        if self.children:
            for child in self.children:
                child.print_tree()
def build_product_tree():
    root = TreeNode('Electronics')

    laptop = TreeNode('Laptop')
    laptop.add_child(TreeNode('Mac'))
    laptop.add_child(TreeNode('Surface'))
    laptop.add_child(TreeNode('ThinkPad'))

    Cellphone = TreeNode('Cellphone')
    Cellphone.add_child(TreeNode('Iphone'))
    Cellphone.add_child(TreeNode('Samsung'))
    Cellphone.add_child(TreeNode('Google'))

    TV = TreeNode('TV')
    TV.add_child(TreeNode('LG'))
    TV.add_child(TreeNode('Roku'))
  

    root.add_child(laptop)
    root.add_child(Cellphone)
    root.add_child(TV)
    return root

if __name__ == '__main__':
   root = build_product_tree()
   
   root.print_tree()