 class Solution {
    public boolean searchMatrix(int[][] matrix, int target) {
        for(int i = 0; i < matrix.length; i++){
            if(matrix[i].length > 1){
            int l = 0;
            int r = matrix[i].length -1;
            int mid = (l+r)/2;
            if(target <= matrix[i][r]){
            while(l <= r){
                    mid = (l+ r)/2;
                    if(target > matrix[i][mid]){
                        l = mid + 1;
                    } else if( target < matrix[i][mid]){
                        r = mid - 1;
                    } else {
                        return true;
                    }
                }
            }
            } else {
                if(matrix[i][0] == target){
                    return true;
                }
            }
        }
         return false;
    }
}
