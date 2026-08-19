class Solution {
    public boolean hasDuplicate(int[] nums) {
 
        HashMap<Integer, Integer> hash = new HashMap<>();
        for(int n : nums){
            if(hash.containsKey(n)){
                return true;
            }
            hash.put(n,1);
        }
            return false;
    }

}
