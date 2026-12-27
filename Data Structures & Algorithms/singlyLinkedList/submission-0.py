
class ListNode:
    def __init__(self, value, next_node=None):
        self.data = value
        self.next = next_node

class LinkedList:
    
    def __init__(self):
        self.head = ListNode(-1)
        self.tail = self.head

    """Return the value of the ith node (0-indexed). If the index is out of bounds, return -1."""
    def get(self, index: int) -> int:
        current = self.head.next
        i = 0
        while current:
            if i == index:
                return current.data
            i+=1
            current = current.next
        return -1
        
        
    """Insert a node with val at the head of the list"""
    def insertHead(self, val: int) -> None:
        node = ListNode(value=val, next_node=self.head.next)
        self.head.next = node
        if not node.next:
            self.tail = node
        
    """Insert a node with val at the tail of the list"""
    def insertTail(self, val: int) -> None:
        node = ListNode(value=val)
        self.tail.next = node
        self.tail = node
        
    """Remove the ith node (0-indexed). If the index is out of bounds, return false, otherwise return true."""
    def remove(self, index: int) -> bool:
        curr = self.head
        i = 0

        while i < index and curr:
            i+=1
            curr = curr.next
        
        if curr and curr.next:
            if curr.next == self.tail:
                self.tail = curr
            curr.next = curr.next.next
            return True
        return False
        

        
        
    """Return an array of all the values in the linked list, ordered from head to tail"""
    def getValues(self) -> List[int]:
        curr = self.head.next
        vals = []

        while curr:
            vals.append(curr.data)
            curr = curr.next

        return vals