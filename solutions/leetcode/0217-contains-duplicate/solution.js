/**
 * @param {number[]} nums
 * @return {boolean}
 */
var containsDuplicate = function(nums) {
    let hasDuplicate = false, hash = {};
    for(const num of nums){
        if(hash.hasOwnProperty(num)){
            hasDuplicate = true;
            break;
        }else{
            hash[num] = true;
        }
    }
    return hasDuplicate;
};
