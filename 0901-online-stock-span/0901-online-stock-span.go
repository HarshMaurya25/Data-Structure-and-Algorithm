type StockSpanner struct {
    stack [][]int
}


func Constructor() StockSpanner {
    return StockSpanner{
        stack : make([][]int , 0),
    }
}


func (this *StockSpanner) Next(price int) int {

    count := 1

    for (len(this.stack) !=  0) && this.stack[len(this.stack) - 1][0] <= price{
        count = count +  this.stack[len(this.stack) - 1][1]
        this.stack = this.stack[:len(this.stack) - 1]
    }
    this.stack = append(this.stack , []int{price , count})

    return count
}


/**
 * Your StockSpanner object will be instantiated and called as such:
 * obj := Constructor();
 * param_1 := obj.Next(price);
 */