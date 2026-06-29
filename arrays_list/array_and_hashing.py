class Solution:
    # 1. Contains Duplicate
    def containsDuplicate(self, nums):
        for i in range(0, len(nums)):
            for j in range(i+1, len(nums)):
                if nums[i] == nums[j]:
                    return True
        return False

    # 2. Valid Anagram
    def isAnagram(self, s, t):
        if len(s) != len(t) : return False
        # for i in range (0,len(s)):
        #     j = (len(s)-1-i)
            
        #     if s[i] != t[j] :
        #         return False
        # return True  
        
        # if sorted(s) == sorted(t):
        #     return True
        # else :
        #     return False
        countS, countT = {}, {}
        for i in range(len(s)):
            countS[s[i]] = 1 + countS.get(s[i], 0)
            countT[t[i]] = 1 + countT.get(t[i], 0)
        return countS == countT

        




    # 3. Two Sum

    def twoSum(self, nums, target):
        for i in range(0,len(nums)):
            leftover = target - nums[i]
            for j in range(i+1,len(nums)):
                if leftover == nums[j]:
                    return [i,j]
                
        return [0,0]

    # 4. Group Anagrams
    def groupAnagrams(self, strs):
        res = defaultdict(list)
        for s in strs:
            sortedS = ''.join(sorted(s))
            res[sortedS].append(s)
        return list(res.values())

    # 5. Top K Frequent Elements
    def topKFrequent(self, nums, k):
        sortedlist = sorted(nums)
        keys_list = []
        value_list = []
        i = 0
        while i < len(sortedlist):
            count = 1
            j = i + 1
            while j < len(sortedlist) and sortedlist[i] == sortedlist[j]:
                count += 1
                j += 1
            keys_list.append(sortedlist[i])
            value_list.append(count)
            i = j 
        
        dic_of_before = {}
        for i in range ( 0 , len(value_list)):
            dic_of_before.update({keys_list[i]:value_list[i]})
        topp = self.bubble_sorter_dictionary(dic_of_before)

        wkey = list(topp.keys())

        result = []
        for i in range(len(wkey) - 1, len(wkey) - k - 1, -1):
            result.append(wkey[i])
        return result


            
    def bubble_sorter_dictionary(self, dictonary_input):
        this_input_values = list(dictonary_input.values())
        this_input_keys   = list(dictonary_input.keys())
        current_keylist   = []
        current_valuelist = []
        final = {}
        for i in range(0,len(this_input_values)):
            j = 0
            while j < len(current_valuelist) and this_input_values[i] > current_valuelist[j]:
                j = j + 1

            one = this_input_values[i]
            current_valuelist.insert(j,one)
            two = this_input_keys[i]
            current_keylist.insert(j,two)

        for i in range(0,len(current_keylist)):
            final.update({current_keylist[i] : current_valuelist[i]})

        return final



        
        


    # 6. Encode and Decode Strings
    def encode(self, strs):
        return ""  # dummy return

    def decode(self, s):
        return []  # dummy return

    # 7. Product of Array Except Self 
    def productExceptSelf(self, nums):
        return []  # dummy return

    # 8. Longest Consecutive Sequence
    def longestConsecutive(self, nums):
        return 0  # dummy return


def print_result(test_name, expected, actual):
    print(test_name)
    print("Expected:", expected)
    print("Actual:  ", actual)
    print("-" * 40)


def main():
    sol = Solution()











    # # 1. Contains Duplicate
    # contains_duplicate_tests = [
    #     ([1, 2, 3, 1], True),
    #     ([1, 2, 3, 4], False),
    #     ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
    #     ([5], False),
    #     ([0, 0], True),
    #     ([-1, -2, -3, -1], True),
    #     ([10, 20, 30, 40], False),
    #     ([100, 200, 100], True),
    #     ([-5, -4, -3, -2, -1], False),
    #     ([999, 999], True),
    # ]

    # print("CONTAINS DUPLICATE TESTS")
    # for nums, expected in contains_duplicate_tests:
    #     actual = sol.containsDuplicate(nums)
    #     print_result(f"Input: nums={nums}", expected, actual)

    # # 2. Valid Anagram
    # anagram_tests = [
    #     ("racecar", "carrace", True),
    #     ("jar", "jam", False),
    #     ("anagram", "nagaram", True),
    #     ("rat", "car", False),
    #     ("a", "a", True),
    #     ("ab", "ba", True),
    #     ("abc", "abcd", False),
    #     ("listen", "silent", True),
    #     ("hello", "bello", False),
    #     ("zzz", "zzzz", False),
    # ]

    # print("VALID ANAGRAM TESTS")
    # for s, t, expected in anagram_tests:
    #     actual = sol.isAnagram(s, t)
    #     print_result(f"Input: s={s}, t={t}", expected, actual)

    # # 3. Two Sum
    # two_sum_tests = [
    #     ([2, 7, 11, 15], 9, [0, 1]),
    #     ([3, 2, 4], 6, [1, 2]),
    #     ([3, 3], 6, [0, 1]),
    #     ([1, 5, 3, 7], 8, [0, 3]),
    #     ([-1, -2, -3, -4, -5], -8, [2, 4]),
    #     ([0, 4, 3, 0], 0, [0, 3]),
    #     ([10, 20, 30], 50, [1, 2]),
    #     ([5, 75, 25], 100, [1, 2]),
    #     ([1, 2, 3, 4, 5], 9, [3, 4]),
    #     ([-10, 7, 19, 15], 9, [0, 2]),
    # ]

    # print("TWO SUM TESTS")
    # for nums, target, expected in two_sum_tests:
    #     actual = sol.twoSum(nums, target)
    #     print_result(f"Input: nums={nums}, target={target}", expected, actual)

    # # 4. Group Anagrams
    # group_anagram_tests = [
    #     (["eat", "tea", "tan", "ate", "nat", "bat"], [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]),
    #     ([""], [[""]]),
    #     (["a"], [["a"]]),
    #     (["abc", "bca", "cab", "xyz", "zyx"], [["abc", "bca", "cab"], ["xyz", "zyx"]]),
    #     (["", ""], [["", ""]]),
    #     (["rat", "tar", "art", "car"], [["rat", "tar", "art"], ["car"]]),
    #     (["listen", "silent", "enlist", "hello"], [["listen", "silent", "enlist"], ["hello"]]),
    #     (["aaa", "aaa", "aa"], [["aaa", "aaa"], ["aa"]]),
    #     (["ab", "ba", "abc", "cba"], [["ab", "ba"], ["abc", "cba"]]),
    #     (["dog", "god", "cat", "tac", "act"], [["dog", "god"], ["cat", "tac", "act"]]),
    # ]

    # print("GROUP ANAGRAMS TESTS")
    # for strs, expected in group_anagram_tests:
    #     actual = sol.groupAnagrams(strs)
    #     print_result(f"Input: strs={strs}", expected, actual)

    # 5. Top K Frequent Elements
    top_k_tests = [
        ([1, 1, 1, 2, 2, 3], 2, [1, 2]),
        ([1], 1, [1]),
        ([1, 2, 2, 3, 3, 3], 1, [3]),
        ([4, 4, 4, 6, 6, 7], 2, [4, 6]),
        ([5, 5, 6, 6, 7, 7, 7], 2, [7, 5]),
        ([-1, -1, -2, -2, -2, 3], 2, [-2, -1]),
        ([10, 20, 10, 30, 20, 10], 1, [10]),
        ([1, 2, 3, 4, 5], 3, [1, 2, 3]),
        ([9, 9, 8, 8, 7, 7, 7], 1, [7]),
        ([100, 100, 200, 300, 300, 300], 2, [300, 100]),
    ]

    print("TOP K FREQUENT ELEMENTS TESTS")
    for nums, k, expected in top_k_tests:
        actual = sol.topKFrequent(nums, k)
        print_result(f"Input: nums={nums}, k={k}", expected, actual)

    # # 6. Encode and Decode Strings
    # encode_decode_tests = [
    #     ["neet", "code", "love", "you"],
    #     ["we", "say", ":", "yes"],
    #     [""],
    #     ["", ""],
    #     ["hello"],
    #     ["hello", "world"],
    #     ["a#b", "c:d", "e/f"],
    #     ["123", "456", "789"],
    #     ["space here", "another string"],
    #     ["", "abc", "", "def"],
    # ]

    # print("ENCODE AND DECODE STRINGS TESTS")
    # for strs in encode_decode_tests:
    #     encoded = sol.encode(strs)
    #     actual = sol.decode(encoded)
    #     print_result(f"Input: strs={strs}", strs, actual)

    # # 7. Product of Array Except Self
    # product_tests = [
    #     ([1, 2, 3, 4], [24, 12, 8, 6]),
    #     ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0]),
    #     ([2, 3, 4, 5], [60, 40, 30, 24]),
    #     ([1, 1, 1, 1], [1, 1, 1, 1]),
    #     ([0, 1, 2, 3], [6, 0, 0, 0]),
    #     ([0, 0, 2, 3], [0, 0, 0, 0]),
    #     ([-1, -2, -3, -4], [-24, -12, -8, -6]),
    #     ([5], [1]),
    #     ([2, 0, 4], [0, 8, 0]),
    #     ([10, 2, 5], [10, 50, 20]),
    # ]

    # print("PRODUCT OF ARRAY EXCEPT SELF TESTS")
    # for nums, expected in product_tests:
    #     actual = sol.productExceptSelf(nums)
    #     print_result(f"Input: nums={nums}", expected, actual)

    # # 8. Longest Consecutive Sequence
    # longest_tests = [
    #     ([100, 4, 200, 1, 3, 2], 4),
    #     ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
    #     ([1, 2, 3, 4, 5], 5),
    #     ([10, 20, 30], 1),
    #     ([], 0),
    #     ([5], 1),
    #     ([1, 2, 0, 1], 3),
    #     ([-1, -2, -3, 0, 1], 5),
    #     ([9, 1, 4, 7, 3, -1, 0, 5, 8, -1, 6], 7),
    #     ([100, 101, 102, 50, 51], 3),
    # ]

    # print("LONGEST CONSECUTIVE SEQUENCE TESTS")
    # for nums, expected in longest_tests:
    #     actual = sol.longestConsecutive(nums)
    #     print_result(f"Input: nums={nums}", expected, actual)















if __name__ == "__main__":
    main()