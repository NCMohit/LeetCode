class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

l1 = ListNode(2)
l1.next = ListNode(4)
l1.next.next = ListNode(3)

l2 = ListNode(5)
l2.next = ListNode(6)
l2.next.next = ListNode(4)

outputlist = ListNode()
outputpointer = outputlist
pointerold = outputpointer

p1 = l1
p2 = l2
carry = 0
while True:
    if(p1 is not None):
        if(p2 is not None):
            addval = p1.val + p2.val + carry
        else:
            addval = p1.val + carry
    else:
        if(p2 is not None):
            addval = p2.val + carry
        else:
            addval = carry
    carry = addval // 10
    sumout = addval % 10
    outputpointer.val = sumout
    if(p1 or p2 or carry or addval):
        pointerold = outputpointer
        outputpointer.next = ListNode()
        outputpointer = outputpointer.next
    else:
        pointerold.next = None
        break
    if(p1 is not None):
        p1 = p1.next
    if(p2 is not None):
        p2 = p2.next

print(outputlist.val)
print(outputlist.next.val)
print(outputlist.next.next.val)