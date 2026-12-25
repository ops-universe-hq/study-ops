/**
 * @param {number[]} nums
 * @param {number} target
 * @return {number[]}
 */
var searchRange = function(nums, target) {
    let result = [-1, -1];
    let firstOccurenceIndex = nums.indexOf(nums.find(n => n === target));
    let lastOccurenceIndex  = nums.lastIndexOf(nums.find(n => n === target));
    result = [firstOccurenceIndex, lastOccurenceIndex];
    return result;
};
