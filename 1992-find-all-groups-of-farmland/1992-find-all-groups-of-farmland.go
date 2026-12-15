func findFarmland(land [][]int) [][]int {
	ans := [][]int{}
	rows, cols := len(land), len(land[0])

	for r := 0; r < rows; r++ {
		for c := 0; c < cols; c++ {
			if land[r][c] == 1 {
				endR, endC := r, c

				for endR+1 < rows && land[endR+1][c] == 1 {
					endR++
				}

				for endC+1 < cols && land[r][endC+1] == 1 {
					endC++
				}

				for i := r; i <= endR; i++ {
					for j := c; j <= endC; j++ {
						land[i][j] = -1
					}
				}

				ans = append(ans, []int{r, c, endR, endC})
			}
		}
	}
	return ans
}