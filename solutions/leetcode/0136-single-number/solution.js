/**
 * @param {number[]} nums
 * @return {number}
 */
var singleNumber = function(nums) {
    let result = 0;
    let temp = {};
    for(let i=0; i < nums.length; i++){
        temp[nums[i]] = (temp.hasOwnProperty(nums[i])) ? (temp[nums[i]] + 1) : 1;
        if(i == (nums.length - 1)){
           result = (Object.keys(temp)).find(t => temp[t] == 1);
        }
    }
    return result;
};
