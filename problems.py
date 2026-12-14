def second_largest(nums):
    sorted_nums = sorted(set(nums))
    if len(sorted_nums) < 2:
        return None
    return sorted_nums[-2]

def is_anagram(word1,word2):
    sorted_word1=sorted(word1.lower())
    sorted_word2=sorted(word2.lower())
    return sorted_word1 == sorted_word2

def group_by_first_letter(words):
    groups={}
    
    for t in words:
        letter =t[0]
        if letter not in groups:
            groups[letter] =[]
        groups[letter].append(t)
    return groups

def group_by_length(words):
    groups={}

    for t in words:
        num= len(t)
        if num not in groups:
            groups[num] = []
        groups[num].append(t)
    return groups

print(group_by_first_letter(["apple", "avocado", "banana", "cherry", "blueberry"]))
print(second_largest([3, 7, 2, 9]))     
print(second_largest([5, 5, 3]))
print(second_largest([4]))
print(second_largest([5, 5]))


      
print(is_anagram("listen","silent"))
print(is_anagram("ate", "aim"))
print(is_anagram("Listen", "Silent"))

