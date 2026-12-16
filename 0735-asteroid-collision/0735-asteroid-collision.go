func asteroidCollision(asteroids []int) []int {
	var stack []int

	for _, a := range asteroids {
		destroyed := false
		for len(stack) > 0 && a < 0 && stack[len(stack)-1] > 0 {
			top := stack[len(stack)-1]

			if top < -a {
				stack = stack[:len(stack)-1]
			} else if top == -a {
				stack = stack[:len(stack)-1]
				destroyed = true
				break
			} else {
				destroyed = true
				break
			}
		}

		if !destroyed {
			stack = append(stack, a)
		}
	}

	return stack
}
