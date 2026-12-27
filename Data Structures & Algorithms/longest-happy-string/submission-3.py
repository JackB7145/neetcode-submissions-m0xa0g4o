class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        '''
        Return the longest possible happy substring

        with the a, b, c values

        but can it only be considered if it has those values?

        like do I have to use all of them? and then isnt it just simply use the largest?

        isnt this just the previous question but with the condition that we can't have triplets rather than adjacent. 

        Lets say the longest valid is one combination during my iteration, but there is a better combination that ignores the "XX" combo, to become "XYX" combo? right like?

        if 

        like if I have aa, bb, cccc, the best combo is ccaabbcc

        so lets add this to a heap which is of length 3, so constant.

        And do this

        time complexity: O(n) = a + b + c

        space complexity: O(3) = O(1)

        strategy:

        add to a heap, put the most common, until the idx-1 and idx-2 are the same and this new one is the same, and put it in hold, then do it again

        then at the beginning if there is something in hold, then we put it back in or we just do that step in 1 iteration

        we continue all while the heap has content in it. if we invalidate the happy string then we imediately break the loop and retunr the end
        '''

        heap = []
        res = []

        def addChar(cnt, char):
            if len(res) >= 2 and res[-1] == res[-2] == char:
                return False
            res.append(char)
            return True

        def addToHeap(cnt, char):
            if cnt + 1 >= 0:
                return False
            heapq.heappush(heap, (cnt+1, char))

        for cnt, char in [(a+1, 'a'), (b+1, 'b'), (c+1, 'c')]:
            addToHeap(-cnt, char)

        while heap:
            cnt, char = heapq.heappop(heap)
            if addChar(cnt, char):
                addToHeap(cnt, char)

            else:
                if not heap:
                    break

                nxtCnt, nxtChar = heapq.heappop(heap)
                addChar(nxtCnt, nxtChar)

                addToHeap(nxtCnt, nxtChar)
                addToHeap(cnt-1, char)

        return ''.join(res)




