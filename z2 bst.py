# class BST:
#     def __init__(this):
#         this.root = None
#     def add(this, key):
#         """todo"""
#         #zwracać false, gdy klucz wcześniej występował
#     def contains(this, key):
#         node = this.root
#         while node != None:
#             if key == node['key']:
#                 return True
#             elif(key < node['key']):
#                 node = node['left']
#             else:
#                 node = node['right']
#         return False

"""alternatywnie"""        
class BST:
    def __init__(this):
        this.root = None
    def add(this, key):
        """todo"""
        node = this.root
        prevNode = this.root
        while node is not None:
            if key == node.key:
                return False
            elif(key < node.key):
                prevNode = node
                node = node.left
            else:
                prevNode = node
                node = node.right
        
        newNode = this.Node(key, prevNode)
        if prevNode is None:
            this.root = newNode
        elif key < prevNode.key:
            prevNode.left = newNode
        else:
            prevNode.right = newNode

        return True

        #zwracać false, gdy klucz wcześniej występował
    def contains(this, key):
        node = this.root
        while node != None:
            if key == node.key:
                return True
            elif(key < node.key):
                node = node.left
            else:
                node = node.right
        return False
        
    class Node:
        def __init__(this, key, parent):
            this.key = key
            this.parent = parent
            this.left = None
            this.right = None
