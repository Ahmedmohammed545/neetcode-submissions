class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head

        while curr:
            nxt = curr.next     # 1. Save the next node so you don't lose it
            curr.next = prev    # 2. Flip the arrow backwards
            prev = curr         # 3. Move prev one step forward
            curr = nxt          # 4. Move curr one step forward

        return prev             # prev is now the new head