"""
3612. Process String with Special Operations I
"""
# You are given a string s consisting of lowercase English letters and the special characters: *, #, and %.

# Build a new string result by processing s according to the following rules from left to right:

#     If the letter is a lowercase English letter append it to result.
#     A '*' removes the last character from result, if it exists.
#     A '#' duplicates the current result and appends it to itself.
#     A '%' reverses the current result.


class Solution:
    def process_str(self,s:str) ->str:
        result = ''
        for i in s:
            if i.isalpha():
                result +=i 
            elif i == "*":
                if result: # pop last form str
                    result = result[:-1]
            elif i == "#": # result += result 
                result += result
            elif i == "%":
                result = result[::-1]
            
        return result

if __name__ == "__main__":
    s = "ssfe#***%"
    print(Solution().process_str(s))


        