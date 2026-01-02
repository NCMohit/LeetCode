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

pointer = l1
mult = 1
value = 0
while True:
    value += mult*pointer.val
    mult *= 10
    if(pointer.next == None):
        break
    pointer = pointer.next

pointer = l2
mult = 1
value2 = 0
while True:
    value2 += mult*pointer.val
    mult *= 10
    if(pointer.next == None):
        break
    pointer = pointer.next

output = value + value2

outputvalue = output % 10
output = output // 10
outputlist = ListNode(outputvalue)
pointer = outputlist

if(not output):
    print(outputlist.val)
    ## Single digit output, end here ( return )

while True:
    outputvalue = output % 10
    output = output // 10
    pointer.next = ListNode(outputvalue)
    pointer = pointer.next
    if(not output):
        break

print(outputlist.val)
print(outputlist.next.val)
print(outputlist.next.next.val)