#!/usr/bin/env python3
"""
Test Configuration for Blind 75 Algorithms
Maps algorithm names to their Python files and provides testing utilities
"""

import os
from pathlib import Path

# Algorithm name to file mapping
ALGORITHM_MAPPING = {
    # Array/String Problems
    "TwoSum": "TwoSum.py",
    "ValidParentheses": "ValidParentheses.py",
    "ValidAnagram": "ValidAnagram.py",
    "MaximumSubarray": "MaximumSubarray.py",
    "ValidPalindrome": "ValidPalindrome.py",
    "ThreeSum": "ThreeSum.py",
    "GroupAnagrams": "GroupAnagrams.py",
    "LongestSubstringWithoutRepeatingCharacters": "LongestSubstringWithoutRepeatingCharacters.py",
    "MissingNumber": "MissingNumber.py",
    "ProductOfArrayExceptSelf": "ProductOfArrayExceptSelf.py",
    "TopKFrequentElements": "TopKFrequentElements.py",
    "LongestPalindromicSubstring": "LongestPalindromicSubstring.py",
    "PalindromicSubstrings": "PalindromicSubstrings.py",
    "LongestCommonSubsequence": "LongestCommonSubsequence.py",
    "LongestConsecutiveSequence": "LongestConsecutiveSequence.py",
    "LongestRepeatingCharacterReplacement": "LongestRepeatingCharacterReplacement.py",
    
    # Dynamic Programming
    "ClimbingStairs": "ClimbingStairs.py",
    "CoinChange": "CoinChange.py",
    "HouseRobber": "HouseRobber.py",
    "UniquePaths": "UniquePaths.py",
    "DecodeWays": "DecodeWays.py",
    "WordBreak": "WordBreak.py",
    "LongestIncreasingSubsequence": "LongestIncreasingSubsequence.py",
    "MaximumProductSubarrary": "MaximumProductSubarrary.py",
    
    # Tree Problems
    "InvertBinaryTree": "InvertBinaryTree.py",
    "MaximumDepthofBinaryTree": "MaximumDepthofBinaryTree.py",
    "SameTree": "SameTree.py",
    "ValidateBinarySearchTree": "ValidateBinarySearchTree.py",
    "LowestCommonAncestorOfABinarySearchTree": "LowestCommonAncestorOfABinarySearchTree.py",
    "SubtreeOfAnotherTree": "SubtreeOfAnotherTree.py",
    "BinaryTreeLevelOrderTraversal": "BinaryTreeLevelOrderTraversal.py",
    "LowestCommonAncestorOfABinaryTree": "LowestCommonAncestorOfABinaryTree.py",
    
    # Graph/Grid Problems
    "NumberOfIslands": "NumberOfIslands.py",
    "ContainerWithMostWater": "ContainerWithMostWater.py",
    
    # Linked List
    "ReverseLinkedList": "ReverseLinkedList.py",
    "MergeTwoSortedLists": "MergeTwoSortedLists.py",
    "RemoveNthNodeFromEndofList": "RemoveNthNodeFromEndofList.py",
    "LinkedListCycle": "LinkedListCycle.py",
    
    # Greedy
    "JumpGame": "JumpGame.py",
    
    # Binary Search
    "SearchInRotatedSortedArray": "SearchInRotatedSortedArray.py",
    "FindMinimumInRotatedSortedArray": "FindMinimumInRotatedSortedArray.py",
    
    # Advanced Data Structures
    "ImplementTrie(PrefixTree)": "ImplementTrie(PrefixTree).py",
    "DesignAddAndSearchWordsDataStructure": "DesignAddAndSearchWordsDataStructure.py",
    
    # Intervals
    "MergeIntervals": "MergeIntervals.py",
    "NonOverlappingIntervals": "NonOverlappingIntervals.py",
    "InsertIntervals": "InsertIntervals.py",
    
    # Additional
    "BestTimetoBuyandSellStock": "BestTimetoBuyandSellStock.py",
    "ContainsDuplicate": "ContainsDuplicate.py",
    "HouseRoberII": "HouseRoberII.py",
    "MergeKSortedLists": "MergeKSortedLists.py",
}

def get_algorithm_file(algorithm_name: str) -> str:
    """Get the Python file for an algorithm"""
    return ALGORITHM_MAPPING.get(algorithm_name, None)

def list_all_algorithms() -> list:
    """List all available algorithms"""
    return list(ALGORITHM_MAPPING.keys())

def get_test_cases_dir() -> Path:
    """Get the test cases directory"""
    return Path("test_cases")

def get_algorithms_dir() -> Path:
    """Get the algorithms directory"""
    return Path(".")

def validate_setup() -> dict:
    """Validate the testing setup"""
    test_cases_dir = get_test_cases_dir()
    algorithms_dir = get_algorithms_dir()
    
    validation = {
        "test_cases_dir_exists": test_cases_dir.exists(),
        "algorithms_dir_exists": algorithms_dir.exists(),
        "test_cases_count": 0,
        "algorithms_count": 0,
        "missing_files": [],
        "missing_test_cases": []
    }
    
    if test_cases_dir.exists():
        validation["test_cases_count"] = len(list(test_cases_dir.glob("*.testcases.txt")))
    
    if algorithms_dir.exists():
        validation["algorithms_count"] = len(list(algorithms_dir.glob("*.py")))
    
    # Check for missing algorithm files
    for alg_name, filename in ALGORITHM_MAPPING.items():
        if not os.path.exists(filename):
            validation["missing_files"].append(filename)
    
    # Check for missing test case files
    for alg_name in ALGORITHM_MAPPING.keys():
        test_file = test_cases_dir / f"{alg_name}.testcases.txt"
        if not test_file.exists():
            validation["missing_test_cases"].append(f"{alg_name}.testcases.txt")
    
    return validation

def print_setup_status():
    """Print the current setup status"""
    validation = validate_setup()
    
    print("🔍 Testing Setup Validation")
    print("=" * 40)
    
    print(f"📁 Test Cases Directory: {'✅' if validation['test_cases_dir_exists'] else '❌'}")
    print(f"📁 Algorithms Directory: {'✅' if validation['algorithms_dir_exists'] else '❌'}")
    print(f"🧪 Test Cases Found: {validation['test_cases_count']}")
    print(f"💻 Algorithm Files Found: {validation['algorithms_count']}")
    
    if validation['missing_files']:
        print(f"\n❌ Missing Algorithm Files ({len(validation['missing_files'])}):")
        for file in validation['missing_files'][:5]:  # Show first 5
            print(f"   - {file}")
        if len(validation['missing_files']) > 5:
            print(f"   ... and {len(validation['missing_files']) - 5} more")
    
    if validation['missing_test_cases']:
        print(f"\n❌ Missing Test Case Files ({len(validation['missing_test_cases'])}):")
        for file in validation['missing_test_cases'][:5]:  # Show first 5
            print(f"   - {file}")
        if len(validation['missing_test_cases']) > 5:
            print(f"   ... and {len(validation['missing_test_cases']) - 5} more")
    
    if not validation['missing_files'] and not validation['missing_test_cases']:
        print("\n🎉 All files are present! Ready for testing.")
    
    return validation

if __name__ == "__main__":
    print_setup_status()
