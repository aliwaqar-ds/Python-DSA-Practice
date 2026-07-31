class HashTable:
    def __init__(self, size = 7):
        self.data_map = [None] * size

    def __hash(self,key):
        my_hash = 0
        for letter in key:
            my_hash = (my_hash + ord(letter) * 23) % len(self.data_map)
        return my_hash

    def print_table(self):
        for i,val in enumerate(self.data_map):
            print(i, ":", val)

    def set_item(self,key,value):
        index = self.__hash(key)
        if self.data_map[index] == None:
            self.data_map[index] = []
        self.data_map[index].append([key,value])

    def get_item(self,key):
        index = self.__hash(key)
        if self.data_map[index] is not None:
            for i in range(len(self.data_map[index])):
                if self.data_map[index][i][0] == key:
                    return self.data_map[index][i][1]
        return None

    def keys(self):
        all_keys = []
        for i in range(len(self.data_map)):
            if self.data_map[i] is not None:
                for j in range(len(self.data_map[i])):
                    all_keys.append(self.data_map[i][j][0])
        return all_keys

# Leet-code Exercises

def item_in_common(list1,list2):
    my_dict = {}
    for i in list1:
        my_dict[i] = True
    for j in list2:
        if j in my_dict:
            return True
    return False

def find_duplicates(nums):
    num_count = {}
    for num in nums:
        num_count[num] = num_count.get(num,0) + 1
    duplicates = [num for num,count in num_count.items() if count > 1]
    return duplicates

def first_non_repeating_char(string):
    char_count = {}
    for char in string:
        char_count[char] = char_count.get(char,0) + 1
    for char in string:
        if char_count[char] == 1:
            return char
    return None

def group_anagrams(strings):
    anagram_groups = {}
    for string in strings:
        canonical = ''.join(sorted(string))
        if canonical in anagram_groups:
            anagram_groups[canonical].append(string)
        else:
            anagram_groups[canonical] = [string]
    return list(anagram_groups.values())

def two_sum(nums,target):
    num_map = {}
    for i,num in enumerate(nums):
        complement = target - num
        if complement in num_map:
            return [num_map[complement],i]
        num_map[num] = i
    return []

def subarray_sum(nums,target):
    sum_index = {0:-1}
    current_sum = 0
    for i,num in enumerate(nums):
        current_sum += num
        if current_sum - target in sum_index:
            return [sum_index[current_sum - target] + 1, i]
        sum_index[current_sum] = i
    return []

# Using Sets

def remove_duplicates(my_list):
    new_list = set(my_list)
    return list(new_list)

def has_unique_chars(string):
    char_set = set()
    for char in string:
        if char in char_set:
            return False
        char_set.add(char)
    return True

def find_pairs(arr1,arr2,target):
    set1 = set(arr1)
    pairs = []
    for num in arr2:
        complement = target - num
        if complement in set1:
            pairs.append((complement,num))
    return pairs

def longest_consecutive_sequence(nums):
    num_set = set(nums)
    longest_sequence = 0
    for num in nums:
        if num - 1 not in num_set:
            current_num = num
            current_sequence = 1
            while num + 1 in num_set:
                current_num += 1
                current_sequence += 1
            longest_sequence = max(longest_sequence,current_sequence)
    return longest_sequence


