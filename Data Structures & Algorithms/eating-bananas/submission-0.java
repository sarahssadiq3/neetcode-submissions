class Solution {
    public int minEatingSpeed(int[] piles, int h) {
        
        int l = 1;
        int r = Arrays.stream(piles).max().getAsInt();
        int mid = (l+r)/2;
        int k = Arrays.stream(piles).max().getAsInt();

        while (l <= r){
            mid = (l+r)/2;
            if(bananaFunc(piles, mid, h) > h){
                l = mid +1;
            } else if(bananaFunc(piles, mid, h) <= h && mid >= k){
               r = mid -1; 
            } else if(bananaFunc(piles, mid, h) <= h && mid < k){
                    k = mid;
                }
            }
        return k;
    }

    public int bananaFunc(int[] arr, int mid, int h){
        int timeTaken= 0;
        for(int i : arr){
            timeTaken += Math.ceil((double)i/mid);
        }
        System.out.println(timeTaken);
        return timeTaken;
    }

}