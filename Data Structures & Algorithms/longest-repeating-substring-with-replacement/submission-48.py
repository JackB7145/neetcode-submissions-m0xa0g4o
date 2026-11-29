class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        '''
            The case I'm having the hardest time with is:

            AABABBB,  k = 1

            we maintain our window keeping track of the counts, total (r-l+1), and the largest one we've seen, but when we start removing how do I keep track of the largest we've seen so far and, if while the window is shrinking, that largest changes, how can I find that

        in this case, AABABBB where k = 1

        1. A 1
        2. A 2
        3. A 2, B 1 - okay replace B we good
        4. A 3, B 1 - still good
        5. A 3, B 2 - now not good, move left until we only need to replace 1 character

        how do we know this?

        We calculate the length of the window - the majority element = replacement characters

        is there another way?

        perhaps keeping track of conflicts as we go.- idk how to do this

        maybe when we close, the only contender for the larger is the one we just added this its the bottleneck?

        or perhaps as we move we look? and if we are allowed to consider - I like this stragy


        Close the window, shrink, shrink, skrink, keeping track of the conflicts, and the new majority is either 


        AAAABBBCC, k = 4



        '''
        def getLargest(currentChar):
            largestChar = currentChar
            for c in window:
                if window[c] > window[largestChar]:
                    largestChar = c

            return largestChar

        window = {None: 0}
        l = 0
        high = None
        res = 0
        for r in range(len(s)):
            window[s[r]] = window.get(s[r], 0) + 1
            if window[s[r]] > window[high]:
                high = s[r]

            while (r-l+1)-window[high] > k:
                window[s[l]] -= 1
                high = getLargest(high)
                l += 1

            res = max(res, r-l+1)

        return res


                

            

            


